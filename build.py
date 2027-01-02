#!/usr/bin/env python3
"""Build the current academic website with Python's standard library."""
from news_format import render_news_text
from institutions import link_institutions
from slideshow import render_slideshow
from person_cards import render_people, render_profile
from project_portfolio import project_cards, project_detail
import hashlib
import json
import html
import re
import shutil
from pathlib import Path
from datetime import datetime
from publication_format import publication_label
from design import token_css, validate_design

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True, exist_ok=True)
# The owner's full-size photos in assets/images/originals/ are never published.
shutil.copytree(ROOT / 'assets', OUT / 'assets', dirs_exist_ok=True, ignore=shutil.ignore_patterns('originals', '.DS_Store', 'README.md'))
def load(name): return json.loads((ROOT / 'content' / (name+'.json')).read_text())
def e(value): return html.escape(str(value), quote=True)
profile=load('profile'); news=sorted(load('news'),key=lambda x:x['date'],reverse=True)
settings=load('site')
show_projects=settings.get('show_projects',True)
design_settings=load('design')
design_errors=validate_design(design_settings)
if design_errors: raise ValueError('\n'.join(design_errors))
(OUT/'assets'/'css'/'design-tokens.css').write_text('/* Generated from content/design.json. */\n'+token_css(design_settings))
# One palette feeds both layouts, and browser chrome.
palette=design_settings['light']
dark_palette=design_settings['dark']
tokens=lambda colors: ''.join(f'--{key}:{value};' for key,value in colors.items())
(OUT/'assets'/'css'/'colors.css').write_text('/* Generated from content/design.json. */\n:root{color-scheme:light;'+tokens(palette)+'}\n@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;'+tokens(dark_palette)+'}}\nhtml[data-theme="dark"]{color-scheme:dark;'+tokens(dark_palette)+'}\n')
papers=sorted(load('publications'),key=lambda x:x['year'],reverse=True)
projects=load('projects'); teaching=load('teaching'); lab=load('lab')
people=[person for person in load('people') if person.get('approved') is True]
name_heading=e(profile['name'])+(f' <span class="chinese-name" lang="zh-Hans">{e(profile["name_chinese"])}</span>' if profile.get('name_chinese') else '')


def link(label,url,cls=''):
    return f'<a class="{e(cls)}" href="{e(url)}">{e(label)}</a>'

def head(title,desc,design,asset):
    return f'''<!doctype html><html lang="en" data-portrait="{e(design_settings['layout']['portrait_position'])}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="theme-color" content="{e(palette['paper'])}"><title>{e(title)}</title><link rel="icon" href="{asset}images/logos/hpdi-favicon.svg" type="image/svg+xml"><script src="{asset}js/theme.js"></script><link rel="stylesheet" href="{asset}css/colors.css"><link rel="stylesheet" href="{asset}css/style.css"><link rel="stylesheet" href="{asset}css/typography.css"><link rel="stylesheet" href="{asset}css/theme.css"><link rel="stylesheet" href="{asset}css/sponsors.css"><link rel="stylesheet" href="{asset}css/design-tokens.css"><link rel="stylesheet" href="{asset}css/design.css"><script src="{asset}js/site.js" defer></script></head><body data-design="{design}"><a class="skip-link" href="#main">Skip to content</a>'''

def versioned(match):
    # A content hash makes browsers fetch a changed stylesheet or script at once instead of a cached copy.
    digest=hashlib.sha256((OUT/'assets'/match[2]).read_bytes()).hexdigest()[:8]
    return f'{match[1]}="assets/{match[2]}?v={digest}"'

def page(filename,title,body,design='classic',description=None,lab_page=False,unlinked=''):
    d=OUT
    asset='assets/'
    nav=''
    for item in settings['navigation']:
        target=item['target']
        if target=='projects.html' and not show_projects: continue
        current=' aria-current="page"' if filename==target else ' aria-current="true"' if target=='projects.html' and filename.startswith('project-') else ''
        nav+=f'<a href="{e(target)}"{current}>{e(item["label"])}</a>'
    document_title = profile['lab'] if filename == 'lab.html' else (f"{profile['name']} | {profile['role'].capitalize()}, {profile['university']}" if filename == 'index.html' else f"{title} · {profile['lab'] if lab_page else profile['name']}")
    s=head(document_title,description or 'Academic website of Jinzhen Wang at UNC Charlotte. Research, publications, news, and teaching.',design,asset)
    if 'class="slide-controls"' in body: s=s.replace('</head>', '<script src="assets/js/slideshow.js" defer></script></head>')
    if filename!='teaching.html': body=link_institutions(body,load('institutions'))
    body+=unlinked
    shell='page-shell lab-shell' if lab_page else 'page-shell single-column'
    if lab_page:
        body=body.replace('src="__SPONSOR_ASSET__', 'src="'+asset+'images/').replace('src="__PERSON_ASSET__', 'src="'+asset+'images/')
    s+=f'''<header class="site-header"><div class="header-inner"><div class="institution-logos"><a class="hpdi-header-logo" href="lab.html" aria-label="HPDi Lab home"><img class="hpdi-logo-light" src="{asset}images/logos/hpdi-header-black.png" alt="HPDi Lab"><img class="hpdi-logo-dark" src="{asset}images/logos/hpdi-header-white.png" alt="HPDi Lab"></a></div><button class="menu-toggle" type="button" aria-controls="site-nav" aria-expanded="false">Menu</button><nav id="site-nav" aria-label="Main navigation">{nav}</nav><button class="theme-toggle" type="button" aria-label="Switch to dark mode" aria-pressed="false" hidden><svg class="theme-icon theme-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8Z"/></svg><svg class="theme-icon theme-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42m0-14.14-1.42 1.42M6.35 17.65l-1.42 1.42"/></svg></button></div></header><div class="{shell}"><main id="main">{body}</main></div><footer class="site-footer"><span>© {e(profile["updated"].split()[-1])} {e(profile["name"])}</span><span class="last-update">Last update: {e(profile["updated"])}</span><a href="#main">Back to top ↑</a></footer></body></html>'''
    s=re.sub(r'(href|src)="assets/([\w/-]+\.(?:css|js|svg))"',versioned,s)
    (d/filename).write_text(s)

def section(title,content,url=None,label=None,cls='',anchor=None):
    attr=f' id="{e(anchor)}"' if anchor else ''
    return f'<section class="section {cls}"{attr}><div class="section-heading"><h2>{e(title)}</h2>{link(label or "View all →",url) if url else ""}</div>{content}</section>'

def highlight(text,words,cls='key'):
    # Color the listed words in already escaped text, longest first so one never splits another.
    words=sorted({e(w) for w in words},key=len,reverse=True)
    return re.sub('|'.join(map(re.escape,words)),lambda m:f'<span class="{cls}">{m[0]}</span>',text) if words else text

team=[profile['name']]+[person['name'] for person in people]

def newslist(items):
    rows=[]
    for n in items:
        date=datetime.strptime(n['date'],'%Y-%m').strftime('%b %Y')
        text=highlight(render_news_text(n['text']),n.get('keywords',[]))
        if n.get('url'): text=f'<a href="{e(n["url"])}">{text}</a>'
        rows.append(f'<li class="news-item"><time datetime="{n["date"]}">{date}</time><div><span class="news-kind">{e(n["kind"])}</span><p>{text}</p></div></li>')
    return '<ul class="news-list">'+''.join(rows)+'</ul>'

from bibliography import citation as bib

def paperlist(items):
    rows=[]
    for p in items:
        author_parts=[]
        for name in p['authors'].split(', '):
            text=e(name)
            if name in team: text=f'<span class="key">{text}</span>'
            author_parts.append(text)
        authors=', '.join(author_parts)
        links=''.join(link(x['label'],x['url']) for x in p.get('links',[]))
        citation=f'<details class="citation"><summary>BibTeX</summary><pre>{e(bib(p))}</pre>{'<p>Publisher metadata not verified; citation uses the local record.</p>' if not p.get('bibtex') and not p.get('citation') else ''}<button type="button" class="copy-citation">Copy citation</button></details>'
        rows.append(f'''<article class="paper" data-year="{p['year']}"><div class="paper-venue">{e(publication_label(p))}</div><div class="paper-body"><h3>{e(p['title'])}</h3><p class="authors">{authors}</p><p class="venue-full">{e(p['venue'])}, {p['year']}</p><div class="paper-links">{links}{citation}</div>{f'<p class="paper-note">{e(p["note"])}</p>' if p.get('note') else ''}</div></article>''')
    return '<div class="paper-list">'+''.join(rows)+'</div>'

def intro(title,desc=''): return f'<div class="page-intro"><h1>{e(title)}</h1>'+(f'<p class="intro-description">{e(desc)}</p>' if desc else '')+'</div>'

bio=''.join('<p>'+e(p)+'</p>' for p in profile['bio'])
bio=bio.replace('High-Performance Data-Intensive (HPDi) Lab','<a class="bio-lab-link" href="lab.html">High-Performance Data-Intensive (HPDi) Lab</a>')
main_intro=f'''<section class="home-intro" id="about">{render_profile(profile,name_heading,'assets/images/')}<div class="home-text"><div class="bio">{bio}</div></div></section>'''

def cv_rows(items):
    # Same row pattern as News: years (or the kind of service) on the left, text on the right.
    rows=''
    for x in items:
        label,main,detail=(x['year'],e(x['title']),e(x['detail'])) if x.get('year') else (x['title'],re.sub(r' (?=20\d\d)','&nbsp;',e(x['detail'])),'')
        # A grant's funder is key information; the role after it is not.
        if items is profile.get('grants'): detail='<span class="key">'+detail.replace(' · ','</span> · ',1) if ' · ' in detail else f'<span class="key">{detail}</span>'
        rows+=f'<li><span class="cv-label">{e(label)}</span><div><p>{main}</p>{f"<p>{detail}</p>" if detail else ""}</div></li>'
    return f'<ul class="cv-list">{rows}</ul>'
cv_sections=''.join(section(title,cv_rows(profile[key]),anchor=key) for title,key in [('Experience','experience'),('Education','education'),('Grants','grants'),('Service','service')] if profile.get(key))

author_legend=f'<p class="author-legend"><span class="key">Highlighted</span> names are HPDi Lab members.</p>'
pubbody=intro('Publications')+f'<div class="page-note">{author_legend}{link("Google Scholar →",profile["scholar"])}</div>'
for y in sorted({p['year'] for p in papers},reverse=True): pubbody+=section(y,paperlist([p for p in papers if p['year']==y]))
projbody=intro('Projects')+project_cards(projects)
course_content=''
for t in teaching:
    course_content+=f'''<article class="course"><h2>{link(t['title'],t['url']) if t.get('url') else e(t['title'])}</h2><p class="course-code">{e(t['code'])} · {e(t['institution'])} · {e(t['terms'])}</p>{f'<p>{e(t["description"])}</p>' if t.get('description') and settings.get('show_course_descriptions',True) else ''}</article>'''
teachbody=intro('Teaching')+course_content
newsbody=intro('News')
for y in sorted({n['date'][:4] for n in news},reverse=True): newsbody+=section(y,newslist([n for n in news if n['date'].startswith(y)]))
news_section=section('News',newslist(news[:settings.get('home_news',5)]),'news.html','All news →',anchor='news')
lab_about=e(lab['mission'])
for words,target in lab.get('mission_links',{}).items():
    lab_about=re.sub(r'\b'+re.escape(e(words))+r'\b',lambda m:link(m[0],target),lab_about,count=1)
recruiting=f'''<p class="recruiting-inline"><strong>Prospective students</strong> · {e(lab['recruiting'].strip())} Contact {link(profile['name'],'mailto:'+profile['email'])}.</p>''' if lab.get('recruiting') else ''
labbody=render_slideshow(load('slides') if (ROOT/'content'/'slides.json').exists() else [])+f'''<section class="lab-hero" id="lab-overview"><h1 class="visually-hidden">{e(profile['lab'])}</h1><div class="lab-intro"><p class="lab-mission">{lab_about}</p></div>{recruiting}</section>'''
selected=[p for p in papers if p.get('selected')]
labbody+=news_section+section('Selected Publications',author_legend+paperlist(selected),'publications.html','All publications →',anchor='selected-publications')
peoplebody='<h1 class="visually-hidden">Team</h1>'+render_people(profile,people,papers,'__PERSON_ASSET__',settings.get('show_student_topics',True))
def sponsor_logo(sponsor,asset=None):
    if not sponsor.get('logo'):return ''
    prefix=asset or '__SPONSOR_ASSET__'
    return f'<a class="sponsor-logo-panel" href="{e(sponsor["url"])}"><img src="{prefix}{e(sponsor["logo"])}" alt="{e(sponsor["name"])} logo" width="240" height="96" loading="lazy"></a>'
sponsor_cards=''.join(sponsor_logo(sponsor,asset=None) for sponsor in lab.get('sponsors',[]))
labbody+=section('Sponsors','<p class="sponsor-thanks">'+e(lab['sponsor_thanks'])+'</p><div class="sponsor-grid">'+sponsor_cards+'</div>',anchor='sponsors')
page('index.html','Home',main_intro,unlinked=cv_sections)
page('news.html','News',newsbody)
page('publications.html','Publications',pubbody)
if show_projects:
    page('projects.html','Projects',projbody,lab_page=True)
    for project in projects:
        page('project-'+project['id']+'.html',project['name'],project_detail(project, papers),lab_page=True)
page('lab.html',profile['lab'],labbody,lab_page=True)
page('people.html','Team',peoplebody,lab_page=True)
page('teaching.html','Teaching',teachbody)
page('404.html','Page not found',intro('Page not found','This page may have moved.')+link('Return home →','index.html'))
(OUT/'.nojekyll').touch()
(OUT/'assets'/'publications.bib').write_text('\n\n'.join(bib(p) for p in papers)+'\n')
print(f'Built {len(list(OUT.rglob("*.html")))} pages, {len(papers)} papers and {len(news)} news items.')
