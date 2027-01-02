"""Shared, static lab portrait cards with accessible profile details."""
import html
import re
from pathlib import Path

from publication_format import publication_label


ROOT = Path(__file__).parent


def profile_lines(profile):
    """Contact lines shared by the homepage and the Team page."""
    esc = lambda value: html.escape(str(value), quote=True)
    email = esc(profile['email'])
    lines = [esc(profile['headline']), f'Email: <a href="mailto:{email}">{email}</a>']
    if profile.get('phone'):
        phone = esc(profile['phone'])
        lines.append(f'Phone: <a href="tel:+1-{phone}">{phone}</a>')
    return lines + [f'Office: {esc(profile["office"])}']


def render_profile(profile, name_html, asset):
    """Homepage block: portrait beside the name and contact lines."""
    esc = lambda value: html.escape(str(value), quote=True)
    lines = profile_lines(profile)
    if profile.get('show_scholar', True):
        lines.append(f'<a href="{esc(profile["scholar"])}">Google Scholar</a>')
    return (f'<div class="home-side"><img class="portrait" src="{esc(asset)}jinzhen-wang.jpg" alt="{esc(profile["name"])}" width="520" height="440">'
            f'<div class="profile-card"><h1 class="profile-name">{name_html}</h1><address>' + ''.join(f'<p>{line}</p>' for line in lines) + '</address></div></div>')


def render_pi(profile, asset):
    """Team page entry in the same format as the students; the portrait opens the homepage."""
    esc = lambda value: html.escape(str(value), quote=True)
    name = esc(profile['name'])
    lines = ''.join(f'<p class="person-line">{line}</p>' for line in profile_lines(profile))
    return (f'<div class="people-grid"><article class="person person-card person-wide"><a class="person-portrait person-open" href="index.html" aria-label="Homepage of {name}">'
            f'<img class="person-photo" src="{esc(asset)}jinzhen-wang.jpg" alt="{name}" width="180" height="180"><span class="person-view">View homepage</span></a>'
            f'<div class="person-text"><h3>{name}</h3>{lines}</div></article></div>')


def render_people(profile, people, papers, asset, show_topics=True):
    esc = lambda value: html.escape(str(value), quote=True)
    papers = {paper['id']: paper for paper in papers}
    # The favicon artwork without its own color rule, so the mark follows the site theme.
    mark = re.sub(r'<style>.*?</style>', '', (ROOT / 'assets/hpdi-favicon.svg').read_text())
    current = [person for person in people if person.get('group') != 'Alumni']
    alumni = [person for person in people if person.get('group') == 'Alumni']

    def card(person, number):
        name = person['name']
        photo = person.get('photo', '')
        if photo and re.fullmatch(r'(?:people/)?[a-zA-Z0-9_-]+\.(?:jpg|jpeg|png|webp)', photo) and (ROOT / 'assets' / photo).is_file():
            portrait = f'<img class="person-photo" src="{esc(asset + photo)}" alt="{esc(name)}" width="180" height="180" loading="lazy">'
        else:
            portrait = f'<div class="person-photo-placeholder" role="img" aria-label="Photo not yet available for {esc(name)}"><span class="lab-mark" aria-hidden="true">{mark}</span></div>'
        student = person.get('group') != 'Alumni'
        works = ' '.join(f'<a href="{esc(papers[key]["links"][0]["url"])}" title="{esc(papers[key]["title"])}">{esc(publication_label(papers[key]))}</a>' for key in person.get('representative', []))
        facts = [person.get('topic', '') if show_topics else '']
        facts += [f'{degree} {person[key]}' for degree, key in (('M.S.', 'ms_education'), ('B.S.', 'bs_education')) if person.get(key)]
        details = f'<p><strong>{esc(name)}</strong></p><p>{esc(person["role"])}</p>'
        details += ''.join(f'<p>{esc(fact)}</p>' for fact in [person.get('bio', '')] + facts if fact)
        if person.get('joined'):
            details += f'<p>Joined {esc(person["joined"])}</p>'
        name_html = f'<a href="{esc(person["url"])}">{esc(name)}</a>' if person.get('url') else esc(name)
        # Term joined, representative work, topic, M.S., B.S. Empty fields are left out.
        # Alumni also open with their role in the lab and may keep a short bio line.
        joined = f'Joined {esc(person["joined"])}' if person.get('joined') else ''
        lines = ['' if student else esc(person['role']), joined, works, esc(person.get('bio', ''))] + [esc(fact) for fact in facts]
        line_html = ''.join(f'<p class="person-line">{line}</p>' for line in lines if line)
        keywords = person.get('keywords', [])
        tags = ''.join(f'<li>{esc(word)}</li>' for word in keywords)
        keyword_html = f'<ul class="person-keywords" aria-label="Research keywords">{tags}</ul>' if tags else ''
        return f'<article class="person person-card"><button class="person-portrait person-open" type="button" aria-label="View biography of {esc(name)}" aria-haspopup="dialog" data-person-dialog="person-dialog-{number}">{portrait}<span class="person-view">View profile</span></button><div class="person-text"><h3>{name_html}</h3>{line_html}{keyword_html}<details class="person-touch-details"><summary>Biography</summary>{details}</details></div><dialog class="person-dialog" id="person-dialog-{number}" aria-labelledby="person-title-{number}"><button class="person-close" type="button" aria-label="Close biography">×</button><div class="person-dialog-photo">{portrait}</div><div class="person-dialog-copy"><h3 id="person-title-{number}">{esc(name)}</h3>{details}</div></dialog></article>'


    grid = lambda group, start: '<div class="people-grid">' + ''.join(card(person, start + i) for i, person in enumerate(group)) + '</div>'
    section = lambda label, content: f'<section class="section"><div class="section-heading"><h2>{label}</h2></div>{content}</section>'
    result = section('Principal Investigator', render_pi(profile, asset))
    number = 1
    for label, group in (('PhD Students', current), ('Alumni', alumni)):
        if group:
            result += section(label, grid(group, number))
            number += len(group)
    return f'<div id="people">{result}</div>'
