"""Lecteur du film de Gérald, automatique ou activé au clic selon la page."""
from ui import picture
WATCH='https://www.youtube.com/watch?v=oaD2Al9sEr0'
EMBED='https://www.youtube-nocookie.com/embed/oaD2Al9sEr0'
TITLE='Showreel drone de Gérald Ladoul'
def showreel(priority=True, autoplay=False):
    if autoplay:
        player = (f'<iframe src="{EMBED}?autoplay=1&amp;mute=1&amp;playsinline=1&amp;rel=0" '
                  f'title="{TITLE}" width="960" height="540" loading="eager" '
                  'allow="autoplay; encrypted-media; picture-in-picture; fullscreen" '
                  'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>')
        caption = 'Activez le son dans le lecteur.'
    else:
        player = (f'<a class="reel-start" href="{WATCH}" data-reel-src="{EMBED}" '
                  f'aria-label="Lire le {TITLE} sur YouTube">{picture("showreel",priority)}'
                  '<span class="reel-play"><svg viewBox="0 0 24 24" aria-hidden="true">'
                  '<path fill="currentColor" d="m8 4 12 8-12 8z"/></svg>Lire le showreel</span></a>')
        caption = 'Gérald Ladoul · Bande démo drone'
    return (f'<figure class="reel" id="showreel"><div class="reel-stage">{player}</div>'
            f'<figcaption><span>{caption}</span><a href="{WATCH}" target="_blank" '
            'rel="noopener noreferrer">Voir sur YouTube</a></figcaption></figure>')
