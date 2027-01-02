"""Rotating pictures at the top of the lab home page."""
from html import escape as e


def render_slideshow(slides, prefix='assets/images/slides/'):
    """Return the slideshow, or nothing when content/slides.json is empty. The first picture shows without JavaScript."""
    if not slides:
        return ''
    pictures = ''
    for i, slide in enumerate(slides):
        state = ' is-current"' if i == 0 else '" loading="lazy" aria-hidden="true"'
        pictures += f'<img class="slide{state} src="{e(prefix + slide["image"])}" alt="{e(slide["alt"])}" width="2000" height="1000">'
    controls = ''
    if len(slides) > 1:
        dots = ''
        for i in range(1, len(slides) + 1):
            state = ' aria-current="true"' if i == 1 else ''
            dots += f'<button class="slide-dot" type="button" aria-label="Show picture {i} of {len(slides)}"{state}></button>'
        controls = ('<div class="slide-controls" hidden><button class="slide-toggle" type="button" aria-label="Pause the slideshow">'
                    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path class="icon-pause" d="M7 5h3v14H7zM14 5h3v14h-3z"/><path class="icon-play" d="M8 5l11 7-11 7z"/></svg></button>'
                    f'{dots}</div>')
    return f'<section class="slideshow" aria-roledescription="carousel" aria-label="Lab pictures"><div class="slide-frame">{pictures}</div>{controls}</section>'
