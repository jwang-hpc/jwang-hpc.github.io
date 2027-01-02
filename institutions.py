"""Link the departments and schools named in page text to their official sites."""
import html
import re

# Text inside these elements is never linked: existing links, headings (paper and grant titles), citations.
SKIP = ('a', 'h1', 'h2', 'h3', 'pre', 'button', 'summary', 'script', 'style', 'em')
TAG = re.compile(r'(<[^>]+>)')


def link_institutions(body, institutions):
    """Return body with each name in institutions wrapped in a link, longest name first."""
    names = sorted(institutions, key=len, reverse=True)
    if not names:
        return body
    pattern = re.compile(r'\b(?:' + '|'.join(re.escape(html.escape(name)) for name in names) + r')\b')
    targets = {html.escape(name): html.escape(url, quote=True) for name, url in institutions.items()}
    depth = 0
    output = []
    for part in TAG.split(body):
        if part.startswith('<'):
            name = re.match(r'</?([a-zA-Z0-9]+)', part)
            if name and name[1].lower() in SKIP and not part.endswith('/>'):
                depth += -1 if part.startswith('</') else 1
        elif depth == 0:
            part = pattern.sub(lambda m: f'<a class="school" href="{targets[m[0]]}">{m[0]}</a>', part)
        output.append(part)
    return ''.join(output)
