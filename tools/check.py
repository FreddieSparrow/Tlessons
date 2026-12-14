"""Offline consistency checks. Run after build.py."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import json
import re
from discovery import BASE, address
from lessons import lessons, answers

root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.canonical = []
        self.source = path.read_text(encoding='utf-8')
        self.feed(self.source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, (self.path, a['id'])
            self.ids.add(a['id'])
        if tag == 'img':
            assert 'alt' in a
        if a.get('rel') == 'canonical':
            self.canonical.append(a['href'])
        for k in ('href', 'src'):
            if k in a:
                self.links.append(a[k])

pages = {file.name: Page(file) for file in root.glob('*.html')}
titles, descriptions, canonical = set(), set(), set()
for name,p in pages.items():
    for link in p.links:
        u = urlsplit(link)
        if u.scheme and not link.startswith(BASE):
            assert u.scheme in ('https','mailto'), link
            continue
        target = u.path.lstrip('/') or ('index.html' if u.scheme else name)
        assert (root / target).is_file(), (name,link)
        if u.fragment:
            assert u.fragment in pages[target].ids, (name,link)
    assert p.source.count('<h1>')==1, name
    title = re.search(r'<title>(.*?)</title>',p.source)[1]
    desc = re.search(r'<meta name="description" content="([^"]+)"',p.source)[1]
    assert title not in titles and desc not in descriptions, name
    titles.add(title)
    descriptions.add(desc)
    if name=='404.html':
        assert 'noindex' in p.source and not p.canonical
        continue
    assert p.canonical == [address(p.path.stem)]
    canonical.update(p.canonical)
    data = json.loads(p.source.split('type="application/ld+json">')[1].split('</script>')[0])
    entity = data['@graph'][1]
    assert entity['url']==p.canonical[0]
    if name=='lessons.html':
        items=entity['mainEntity']['itemListElement']
        assert [i['url'] for i in items]==[address(d['slug']) for d in lessons]
    if p.path.stem in answers:
        assert entity['mainEntity']['@type']=='LearningResource'
        assert p.source.count('<details>')==4
        assert len([u for u in p.links if u.startswith('https://tskill.co.uk/') and '#:~:text=' in u])==1
        assert {'quick-answer','example','practice','self-check'} <= p.ids
sitemap = ElementTree.parse(root/'sitemap.xml')
locations = [node.text for node in sitemap.findall('.//{*}loc')]
assert set(locations)==canonical and len(locations)==len(canonical)
assert BASE+'sitemap.xml' in (root/'robots.txt').read_text()
llms = (root/'llms.txt').read_text(encoding='utf-8')
full = (root/'llms-full.txt').read_text(encoding='utf-8')
for path in re.findall(r'\('+re.escape(BASE)+r'([^)]+)\)',llms):
    assert (root/path).is_file(), path
for d in lessons:
    slug=d['slug']
    md = (root/(slug+'.md')).read_text(encoding='utf-8')
    assert md.strip() in full and answers[slug][1] in md
    assert 'Before relying on this guidance, carry out your own independent research' in md
    assert 'Before relying on this guidance, carry out your own independent research' in pages[slug+'.html'].source
    assert pages[slug+'.html'].source.index('Independent guidance:') < pages[slug+'.html'].source.index('id="quick-answer"')
    assert BASE+slug+'.md' in llms and slug+'.html' in pages['lessons.html'].links
    assert any(d['ts'][1] in unquote(link) for link in pages[slug+'.html'].links)
print(f'Checked {len(pages)} HTML files, {len(locations)} sitemap entries, {len(lessons)} lessons and all internal page links.')
