from pathlib import Path
from html import escape as e
from urllib.parse import quote
import re
from lessons import lessons, answers
from discovery import metadata, write_editions
root=Path(__file__).resolve().parents[1]
github='https://github.com/FreddieSparrow/Tlessons'
tskill='https://tskill.co.uk/'
ds='t-levels/digital-software-development/'
support='t-levels/digital-support-and-security/'
paths={'business':support+'business-context','issues':support+'emerging-issues','support':support+'introduction-to-digital-support','programming':ds+'introduction-to-programming','solve':ds+'problem-solving','exam':ds+'security','guide':'guides/how-to-revise-for-the-t-level-core-exam'}
topics=['Careers','Placements','Workplace skills','Digital','Study skills']
careers='https://nationalcareers.service.gov.uk/careers-advice/'
sources={
 'interview':('National Careers Service – Interview tips',careers+'interview-advice'),
 'star':('National Careers Service – The STAR method',careers+'interview-advice/the-star-method'),
 'cv':('National Careers Service – Writing a CV',careers+'cv-sections'),
 'placement':('Department for Education – Guidance on placements','https://www.gov.uk/government/publications/t-level-industry-placements-guidance-for-providers'),
 'skills':('National Careers Service – Developing your skills',careers+'identifying-skills-and-upskilling'),
 'writing':('W3C – Writing clearly for the web','https://www.w3.org/WAI/tips/writing/'),
 'access':('W3C – Writing for web accessibility','https://www.w3.org/WAI/tips/writing/'),
 'test':('Python – Unit testing reference','https://docs.python.org/3/library/unittest.html'),
 'story':('GOV.UK – Writing user stories','https://www.gov.uk/service-manual/agile-delivery/writing-user-stories'),
 'learn':('The Learning Scientists – Study techniques','https://www.learningscientists.org/downloadable-materials')
}
icons={
 'arrow':'M4 12h16m-6-6 6 6-6 6',
 'external':'M5 19 19 5M6 5h13v13',
 'back':'M20 12H4m6-6-6 6 6 6',
 'clock':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 7v5l3 2',
 'cap':'M2 9l10-5 10 5-10 5zM6 11v5q6 5 12 0v-5m4-2v7',
 'print':'M6 8V3h12v5M6 17H3V8h18v9h-3M6 14h12v7H6zm11-3h1',
 'page':'M5 3h10l4 4v14H5zM14 3v5h5M9 12h6M9 16h5',
 'chat':'M14 15H8l-5 3v-5a7 7 0 0 1 5-11h3a7 7 0 0 1 3 13ZM18 9a6 6 0 0 1 3 9v4l-4-2h-3a6 6 0 0 1-6-5M7 8h.2m3 0h.2m3 0h.2',
 'case':'M4 7h16q2 0 2 2v10q0 2-2 2H4q-2 0-2-2V9q0-2 2-2ZM8 7V5q0-2 2-2h4q2 0 2 2v2M2 11q10 5 20 0M12 13v3',
 'mail':'M4 4h16q2 0 2 2v12q0 2-2 2H4q-2 0-2-2V6q0-2 2-2Zm-1 2 9 7 9-7',
 'board':'M3 3h18v18H3zM8 7v8m4-8v4m4-4v6',
 'target':'M20 12a8 8 0 1 1-8-8M16 12a4 4 0 1 1-4-4M12 12l6-6m-1 1V4l4-3v3h2l-3 3z',
 'star':'m12 2 3 6.5 7 1-5 5 1 7-6-3.4-6 3.4 1-7-5-5 7-1Z',
 'code':'m7 7-5 5 5 5m10-10 5 5-5 5M14 3l-4 18',
 'screen':'M2 4h20v13H2ZM12 17v4m-4 0h8M6 8h5m-5 4h10',
 'search':'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0Zm-2 5 6 6',
 'book':'M2 4q5-2 10 1 5-3 10-1v15q-5-2-10 1-5-3-10-1ZM12 5v15'}
def icon(name):
 return f'<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[name]}"/></svg>'
def ext(url,label):
 return f'<a rel="noopener noreferrer" href="{e(url)}">{e(label)} {icon("external")}</a>'
brand='<a class="brand" href="index.html"><img src="favicon.svg" alt="" width="38" height="38">T-Lessons</a>'
def page(slug,title,desc,main,cls='',assets=''):
 url='https://tlessons.co.uk/'+('' if slug=='index' else slug+'.html')
 head=metadata(slug,title,desc,topics,sources)
 title=e(title)+' | T-Lessons'
 def link(name,target):
  active=' aria-current="page"' if target==slug+'.html' else ''
  return f'<a href="{target}"{active}>{name}</a>'
 pages=[('Home','index.html'),('Lessons','lessons.html'),('Resources','index.html#resources'),('About','index.html#about')]
 nav='\n      '.join(link(*p) for p in pages)
 legal='\n      '.join(link(p.capitalize(),p+'.html') for p in ['privacy','cookies','terms','disclaimer','safeguarding','accessibility'])
 html=f'''<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="no-referrer">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
  <title>{title}</title>
  <meta name="description" content="{e(desc)}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://tlessons.co.uk/logo.png">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta name="theme-color" content="#103e36">
  {head}
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="style.css">
  <script src="lessons.js" defer></script>{assets}
</head>
<body>
<a href="#main" class="skip">Skip to content</a>
<header>
  <div class="wrap bar">
    {brand}
    <nav aria-label="Main navigation">
      {nav}
    </nav>
    <a class="contact" href="contact.html">Contact {icon('mail')}</a>
  </div>
</header>
<main id="main" class="{cls}">
{main}
</main>
<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>{brand}<p>Free, independent learning resources for T Level students in England.</p></div>
      <nav aria-label="Explore">
        <h2>Explore</h2>
        {link('All lessons','lessons.html')}
        {link('CV builder','cv-builder.html')}
        {link('About the founder','index.html#about')}
        {link('Contact','contact.html')}
        {ext(github,'GitHub')}
      </nav>
      <nav aria-label="External resources">
        <h2>External resources</h2>
        {ext(tskill,'T-SkiLL')}
        {ext('https://studentcvmaker.co.uk/','Student CV Maker')}
        {ext('https://www.tlevels.gov.uk/students','Official T Levels site')}
      </nav>
      <nav aria-label="Legal and policies">
        <h2>Legal and policies</h2>
        {legal}
      </nav>
    </div>
    <div class="notices">
      <p>© 2026 Freddie Sparrow. T-Lessons is a personal, non-commercial project operated by Freddie Sparrow independently of Freddie Sparrow Limited. It is not affiliated with or endorsed by the Department for Education or any T Level awarding organisation.</p>
      <p>External services are optional and have their own terms and privacy policies. A link does not imply a partnership or endorsement. Student CV Maker is operated by Freddie Sparrow Limited, of which Freddie Sparrow is a director.</p>
    </div>
  </div>
</footer>
</body>
</html>
'''
 if slug=='404':
  html=re.sub(r'((?:href|src)=")(?!https:|#)',r'\1/',html)
 (root/(slug+'.html')).write_text(html,encoding='utf-8')

def meta(d):
 return f'<span class="topic">{topics[d["topic"]]}</span><span class="duration">{icon("clock")} {d["minutes"]} min</span>'
def card(d,level=2):
 return f'''    <article class="card c{d['topic']}" data-topic="{d['topic']}" data-keywords="{e(d['keywords'])}">
      <div class="top"><span class="tile">{icon(d['icon'])}</span>{meta(d)}</div>
      <h{level}><a href="{d['slug']}.html">{d['title']}</a></h{level}>
      <p>{d['summary']}</p>
      <span class="read" aria-hidden="true">Start lesson {icon('arrow')}</span>
    </article>'''
def cards(data,level=2):return '\n'.join(card(d,level) for d in data)
page('index','Free T Level lessons and workplace skills','Practise interview questions, plan your placement and build workplace and study skills with free T Level lessons.',f'''
  <div class="hero">
    <div class="wrap split">
      <div>
        <p class="eyebrow">{icon('cap')} Created by a T Level student</p>
        <h1>Get ready for<br><span>the workplace<svg aria-hidden="true" viewBox="0 0 400 16" preserveAspectRatio="none"><path d="M4 14Q143-10 398 8 280 5 16 16Z" fill="#f6c453"/></svg></span>.</h1>
        <p class="lead">Free, practical lessons for T Level students. Prepare for interviews, build confidence and make the most of your industry placement.</p>
        <div class="actions"><a class="btn" href="lessons.html">Browse lessons {icon('arrow')}</a><span>No sign-up needed</span></div>
      </div>
      <img class="study" src="assets/study.svg" alt="" width="560" height="410">
    </div>
  </div>
  <section class="wrap featured">
    <div class="between"><h2>Featured lessons</h2><a href="lessons.html">View all {len(lessons)} lessons {icon('arrow')}</a></div>
    <div class="grid">
{cards([lessons[i] for i in (0,3,6)],3)}
    </div>
  </section>
  <section class="resources" id="resources">
    <div class="wrap split">
      <div><h2>More resources</h2><p>Explore these optional external services. Each has its own terms and privacy information. Inclusion is not an endorsement. Check its policies before sharing personal information.</p>
      <p>T-Lessons helps you prepare for a placement. It does not list vacancies, process applications or match students with employers.</p></div>
      <div>
        {ext(tskill+'t-level-revision','T-SkiLL')}<p>Independent T Level revision guides and practice questions.</p>
        {ext('https://studentcvmaker.co.uk/','Student CV Maker')}<p>A free CV builder operated by Freddie Sparrow Limited, of which the founder of T-Lessons is a director.</p>
        {ext('https://www.tlevels.gov.uk/students/subjects','Official T Level subjects')}<p>Check current subjects and find course information.</p>
      </div>
    </div>
  </section>
  <section class="wrap common">
    <h2>Questions about T-Lessons</h2>
    <details><summary>Are the lessons free?</summary><p>Yes. Read every lesson, try the activities and check your answers without signing up. You can also print a lesson for use away from a screen.</p></details>
    <details><summary>Which lesson should I start with?</summary><p>For an upcoming interview, try <a href="interview-preparation.html">interview preparation</a>. If you have a start date, use the <a href="placement-preparation.html">first-day guide</a>. For revision, <a href="revision-plan.html">plan your week</a>.</p></details>
    <details><summary>Can T-Lessons find me an industry placement?</summary><p>No. T-Lessons helps you prepare for work. Speak to your college placement team about opportunities and approval.</p></details>
    <details><summary>Are these official T Level materials?</summary><p>These are independent practice lessons. Check your college instructions and your awarding organisation’s specification for assessment requirements.</p></details>
  </section>
  <section class="wrap about" id="about">
    <h2>About the founder</h2>
    <p>Freddie Sparrow started T-Lessons as a T Level student to help other students feel more confident about work. It’s an independent, non-commercial project. All the lessons are free and open source. External listings are optional and editorially independent.</p>
    <p>Spotted something we could improve? <a href="contact.html">Send feedback</a> or {ext(github,'contribute on GitHub')}.</p>
  </section>''','home')

filters='\n      '.join(f'<button type="button" data-topic="{i-1 if i else ""}" aria-pressed="{str(i==0).lower()}">{t}</button>' for i,t in enumerate(['All lessons']+topics))
page('lessons','Free T Level lessons for work, study and digital skills','Choose free T Level lessons by topic or search for a skill. Each includes a worked example, a practice task and self-checks.',f'''
  <div class="library-head">
    <div class="wrap">
      <h1>Lesson library</h1>
      <p class="lead">Choose a skill to practise. Every lesson includes an example, an activity and a quick self-check.</p>
      <div id="filters" hidden>
        <label class="search">{icon('search')}<input type="search" autocomplete="off" aria-label="Search lessons" placeholder="Search lessons, e.g. interviews"></label>
        <div class="topics" role="group" aria-label="Filter by topic">
          {filters}
        </div>
      </div>
    </div>
  </div>
  <div class="wrap catalogue">
    <p id="result-count" role="status">{len(lessons)} lessons</p>
    <div id="empty" hidden><h2>No matching lessons</h2><p>Try a shorter search or another topic.</p><button class="btn" type="button">Clear filters</button></div>
    <div class="grid">
{cards(lessons)}
    </div>
    <p class="small">Looking for a specific qualification? {ext("https://www.tlevels.gov.uk/students/subjects","Check the official T Level subject list")}.</p>
  </div>''','library')

def para(s):return e(s).replace('\n','<br>')
for idx,d in enumerate(lessons):
 slug=d['slug']
 k,topic,tip=d['ts']
 url=tskill+paths[k]+'#:~:text='+quote(topic,safe='').replace('-','%2D')
 subject='Revision guide' if k=='guide' else ('Digital Software Development' if paths[k].startswith(ds) else 'Digital Support and Security')
 steps='\n'.join(f'        <h3>{i+1}. {e(h)}</h3>\n        <p>{e(p)}</p>' for i,(h,p) in enumerate(d['steps']))
 checks='\n'.join(f'        <details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in d['check'])
 src,href=sources[d['source']]
 related=ext(href,src)
 if d['source']=='placement':related+=' '+ext('https://www.tlevels.gov.uk/students','Official T Level student information')
 nextlink=(f'<a href="{lessons[idx+1]["slug"]}.html">{lessons[idx+1]["title"]} {icon("arrow")}</a>' if idx+1<len(lessons) else '<a href="lessons.html">Explore all lessons</a>')
 if slug=='writing-a-cv':related='<a href="cv-builder.html">Make your CV with the T-Lessons CV builder</a>'+related
 question,answer=answers[slug]
 peers=[l for l in lessons if l['topic']==d['topic'] and l!=d]
 other=''.join(f'<li><a href="{l["slug"]}.html">{l["title"]}</a></li>' for l in peers if l["slug"]+'.html' not in nextlink)
 title={
  'placement-preparation':'Preparing for a T Level industry placement',
  'interview-preparation':'T Level placement interview preparation',
  'writing-a-cv':'How to write your first CV as a T Level student',
  'star-method':'STAR interview answers for T Level students',
  'testing-software':'Boundary value testing with worked examples',
  'prioritising-work':'How to manage competing deadlines at work',
  'learning-goals':'How to set a T Level placement goal',
  'exam-questions':'How to read a T Level exam question',
  'placement-reflection':'How to write a T Level placement reflection',
  'revision-plan':'How to plan a T Level revision week',
 }.get(slug,d['title']+' – T Level lesson')
 page(slug,title,d['summary'],f'''
  <div class="wrap">
    <div class="between tools">
      <a href="lessons.html">{icon("back")} All lessons</a>
      <button type="button" class="print" hidden>{icon("print")} Print lesson</button>
    </div>
    <div class="lesson-layout" id="lesson">
      <div class="intro">
        <div class="top"><span class="tile">{icon(d['icon'])}</span>{meta(d)}</div>
        <h1>{d['title']}</h1>
        <p class="lead">{d['summary']}</p>
        <p class="small"><strong>Independent guidance:</strong> This lesson provides optional, general educational guidance only. The suggested activities, methods and examples are not mandatory instructions or official assessment requirements. Before relying on this guidance, carry out your own independent research and verify relevant information using reliable sources. Follow the applicable requirements of your college, employer and awarding organisation. T-Lessons does not replace official educational or professional guidance. <a href="disclaimer.html">Educational disclaimer</a>.</p>
      </div>
      <aside aria-label="Related revision">
        <div class="revision">
          <h2>{icon('book')} Revise with T-SkiLL</h2>
          <p class="small">{subject}</p>
          <a href="{url}" rel="noopener noreferrer">{e(topic)} {icon("external")}</a>
          <p>{e(tip)}</p>
          <small>Optional external resource. Look for this title on the linked page.</small>
        </div>
      </aside>
      <article class="reading">
        <section id="quick-answer">
          <h2>{e(question)}</h2>
          <p>{e(answer)}</p>
        </section>
        <h2>{e(d['headline'])}</h2>
{steps}
        <div class="example" id="example">
          <h2>Worked example</h2>
          <p>{para(d['example'])}</p>
        </div>
        <section class="task" id="practice">
          <h2>Your turn</h2>
          <p>{para(d['task'])}</p>
          <details><summary>Compare with a sample answer</summary><p>{para(d['model'])}</p></details>
        </section>
        <section class="check" id="self-check">
          <h2>Quick self-check</h2>
          <p>Try each question, then open it to check your answer.</p>
{checks}
        </section>
        <section class="further">
          <h2>Further reading</h2>
          {related}
          <p class="small">Check reliable sources and applicable requirements before relying on this guidance.</p>
        </section>
        <section class="related"><h2>More in {topics[d['topic']].lower()}</h2><ul>{other}</ul></section>
        <div class="next"><small>{'Next lesson' if idx+1<len(lessons) else 'Back to the library'}</small>{nextlink}</div>
      </article>
    </div>
  </div>''',f'lesson c{d["topic"]}')

for file in sorted((root/'tools'/'pages').glob('*.inc')):
 main=file.read_text(encoding='utf-8').strip()
 title=main.split('</h1>')[0][4:]
 page(file.stem,title,title+' for T-Lessons, an independent educational project for T Level students.',main,'wrap prose')
page('404','Page not found','Find your way back to T-Lessons.','<h1>Page not found</h1><p>This link may be out of date. <a href="lessons.html">Browse all lessons</a> or <a href="index.html">return home</a>.</p>','wrap prose')

page('cv-builder','Free CV builder for T Level students','Make a CV in your browser and save it as a PDF, with a live preview and no sign-up. For T Level students applying for placements and jobs.',(root/'tools'/'cv-builder.inc').read_text(encoding='utf-8').strip(),'wrap cv','''
  <link rel="stylesheet" href="cv.css">
  <script src="cv.js" defer></script>''')

write_editions(topics,sources,paths,tskill)
