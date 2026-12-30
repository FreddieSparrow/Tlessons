"""Generate metadata and text editions alongside the static HTML."""
import json
from pathlib import Path
from html import escape
from urllib.parse import quote
from lessons import lessons, answers

BASE = 'https://tlessons.co.uk/'
ROOT = Path(__file__).resolve().parents[1]
SITE = BASE + '#website'
publisher = {'@type': 'Person', '@id': BASE+'#founder', 'name': 'Freddie Sparrow', 'url': BASE+'#about'}
by_slug = {lesson['slug']: lesson for lesson in lessons}
assert len(by_slug) == len(lessons) and set(by_slug) == set(answers)
urls = []

def address(slug):
    return BASE + ('' if slug == 'index' else slug+'.html')

def metadata(slug, title, desc, topics, sources):
    if slug == '404':
        return '<meta name="robots" content="noindex">'
    url = address(slug)
    urls.append(url)
    site = {'@type':'WebSite','@id':SITE,'name':'T-Lessons','url':BASE,
            'inLanguage':'en-GB','publisher':publisher}
    entry = {'@type':'WebPage','@id':url+'#page','url':url,'name':title,
             'description':desc,'inLanguage':'en-GB','isPartOf':{'@id':SITE}}
    if slug=='index':
        entry['about'] = ['T Level workplace skills','Industry placement preparation','Interview preparation']
    if slug=='contact':
        entry['@type']='ContactPage'
    if slug=='lessons':
        entry['@type']='CollectionPage'
        entry['mainEntity']={'@type':'ItemList','numberOfItems':len(lessons),
            'itemListElement':[{'@type':'ListItem','position':n,'url':address(d['slug']),'name':d['title']}
                               for n,d in enumerate(lessons,1)]}
    if slug in by_slug:
        d=by_slug[slug]
        entry['mainEntity']={'@type':'LearningResource','@id':url+'#lesson',
            'url':url,'name':d['title'],'description':desc,'inLanguage':'en-GB',
            'learningResourceType':'Lesson','educationalLevel':'T Level',
            'isAccessibleForFree':True,'timeRequired':f'PT{d["minutes"]}M',
            'audience':{'@type':'EducationalAudience','educationalRole':'student'},
            'about':topics[d['topic']],'teaches':d['summary'],'publisher':publisher,
            'citation':sources[d['source']][1],'isPartOf':{'@id':address('lessons')+'#page'}}
    graph={'@context':'https://schema.org','@graph':[site,entry]}
    tags=[f'<link rel="canonical" href="{url}">',
          '<link rel="describedby" href="llms.txt" type="text/plain">',
          '<meta name="robots" content="max-image-preview:large">',
          '<meta property="og:site_name" content="T-Lessons">',
          '<meta property="og:locale" content="en_GB">',
          '<meta property="og:image:alt" content="T-Lessons">',
          '<meta name="twitter:card" content="summary">']
    if slug in by_slug or slug in ('index','lessons'):
        tags.append(f'<link rel="alternate" type="text/markdown" href="{slug}.md">')
    data=json.dumps(graph,ensure_ascii=False,indent=2).replace('<',r'\u003c')
    tags.append('<script type="application/ld+json">\n'+data+'\n  </script>')
    return '\n  '.join(tags)

def write(name,content):
    (ROOT/name).write_text(content.strip()+'\n',encoding='utf-8')

def write_editions(topics, sources, paths, tskill):
    scope = ('T-Lessons is a free, independent collection of practical lessons for T Level students in England. '
             'Freddie Sparrow runs the project personally. No account is needed.')
    intro = ('# T-Lessons\n\n> '+scope+'\n\n'
             'These supplementary resources do not replace college or awarding organisation instructions. '
             'T-Lessons does not arrange placements or handle applications. '
             'T-SkiLL is an optional, independent revision service.\n')
    index = intro+'\n## Start here\n\n- [About T-Lessons]('+BASE+'index.md)\n- [Lesson library]('+BASE+'lessons.md)\n- [CV builder]('+address('cv-builder')+')\n'
    catalogue = '# T Level lesson library\n\n'+scope+'\n\n[Browse the HTML lessons]('+address('lessons')+')\n'
    full=[intro]
    for i,topic in enumerate(topics):
        section='\n## '+topic+'\n\n'
        index+=section
        catalogue+=section
        for d in lessons:
            if d['topic']!=i:
                continue
            slug=d['slug']
            q,a=answers[slug]
            index+=f'- [{d["title"]}]({BASE}{slug}.md)\n'
            catalogue+=f'- [{d["title"]}]({address(slug)}) ({d["minutes"]} min) — {d["summary"]}\n'
            key,name,hint=d['ts']
            resource=tskill+paths[key]+'#:~:text='+quote(name,safe='').replace('-','%2D')
            label,link=sources[d['source']]
            chunks=['# '+d['title'],f'[T-Lessons]({address(slug)}) · {topic} · {d["minutes"]} min',d['summary'],
                    '**Independent guidance:** This lesson provides optional, general educational guidance only. The suggested activities, methods and examples are not mandatory instructions or official assessment requirements. Before relying on this guidance, carry out your own independent research and verify relevant information using reliable sources. Follow the applicable requirements of your college, employer and awarding organisation. T-Lessons does not replace official educational or professional guidance. [Educational disclaimer](https://tlessons.co.uk/disclaimer.html).',
                    '## '+q,a,'## '+d['headline']]
            for n,(head,body) in enumerate(d['steps'],1):
                chunks.extend([f'### {n}. {head}',body])
            chunks.extend(['## Worked example',d['example'].replace('\n','  \n'),
                           '## Your turn',d['task'],'### Sample answer',d['model'].replace('\n','  \n'),
                           '## Quick self-check'])
            for question,answer in d['check']:
                chunks.extend(['### '+question,answer])
            chunks.extend(['## Further reading']+(['[Make your CV with the T-Lessons CV builder]('+address('cv-builder')+')'] if slug=='writing-a-cv' else [])+[f'[{label}]({link})',
                           f'Optional revision on T-SkiLL — [{name}]({resource}). {hint}',
                           'Check reliable sources and applicable requirements before relying on this guidance.'])
            md='\n\n'.join(chunks)
            write(slug+'.md',md)
            full.append(md)
    index+='\n## Optional\n\n- [All lessons in one file]('+BASE+'llms-full.txt)\n- [Educational disclaimer]('+address('disclaimer')+')\n- [Contact]('+address('contact')+')\n'
    write('index.md',intro+'\n[Home]('+BASE+') · [Lesson library]('+BASE+'lessons.md) · [Contact]('+address('contact')+')')
    write('lessons.md',catalogue)
    write('llms.txt',index)
    write('llms-full.txt','\n\n---\n\n'.join(full))
    write('robots.txt','User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml')
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
          ''.join('  <url><loc>'+escape(url)+'</loc></url>\n' for url in urls)+'</urlset>')
