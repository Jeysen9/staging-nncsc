"""Shared year navigation, timeline panels and image galleries."""
from html import escape

def image_path(year, photo):
    return f'/assets/images/gallery/{year}/{escape(photo["file"], quote=True)}'

def year_links(editions, selected=None):
    links=[]
    for ed in editions:
        year=ed['year']
        current=' aria-current="page"' if year==selected else ''
        links.append(f'<a href="/gallery/{year}/"{current}>{year}</a>')
    return '<nav class="years" aria-label="Competition galleries">'+''.join(links)+'</nav>'

def timeline(editions):
    tabs=[]
    panels=[]
    for ed in editions:
        year=ed['year']
        theme=escape(ed['theme'])
        image=''
        if ed['photos']:
            photo=ed['photos'][0]
            image=f'<img loading="lazy" src="{image_path(year,photo)}" alt="{escape(photo["alt"])}">'
        tabs.append(f'<a id="tab-{year}" href="#edition-{year}">{year}</a>')
        panels.append(f'''<article id="edition-{year}" class="edition" aria-labelledby="tab-{year}">
<div class="edition-art">{image}<strong aria-hidden="true">{year}</strong></div>
<div class="edition-copy"><small>{year}</small><h3>{theme}</h3>
<a class="action" href="/gallery/{year}/" aria-label="Gallery, {year}">Gallery<i aria-hidden="true"></i></a></div></article>''')
    return '''<section id="timeline" class="spread timeline"><div class="wrap"><small>Past Events</small>
<h2>NNCSC Theme Timeline</h2><p>There remains further ground to cover as we strive for excellence</p>
<div class="years" data-tabs aria-label="Competition years">'''+''.join(tabs)+'</div>'+''.join(panels)+'</div></section>'

def gallery(ed,editions):
    year=ed['year']
    figures=[]
    for photo in ed['photos']:
        url=image_path(year,photo)
        alt=escape(photo['alt'])
        figures.append(f'''<figure><a data-photo href="{url}"><img src="{url}" alt="{alt}" loading="lazy"></a>
<figcaption>{alt}<a href="{escape(photo["source"])}">{escape(photo["credit"])}</a></figcaption></figure>''')
    photos=''.join(figures) or '<p>Verified competition photographs for this year are still being sourced.</p>'
    return f'''<section class="cover interior"><div class="wrap"><a href="/#edition-{year}">NNCSC Theme Timeline</a>
<h1>{year} <em>Gallery</em></h1><p>{escape(ed["theme"])}</p></div></section>
<section class="spread"><div class="wrap">{year_links(editions,year)}<div class="photo-grid">{photos}</div></div></section>
<dialog class="viewer" aria-label="Competition photograph"><button type="button" data-close>Close</button><img alt="">
<p aria-live="polite"></p><button type="button" data-step="-1">Previous</button><button type="button" data-step="1">Next</button></dialog>'''
