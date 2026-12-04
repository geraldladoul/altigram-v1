"""Choix de la vue du terrain pour les cartes et les scènes de mission."""
from ui import picture
from terrain import scene

TRANSITIONS = {'stock', 'releve', 'toiture', 'thermo', 'environnement', 'multispectral', 'toiture-thermique'}

def thumbnail(field, priority=False, sizes='(max-width: 700px) 100vw, 55vw'):
    if field in {'stock', 'releve', 'toiture', 'thermo', 'chantier', 'cinema', 'environnement'}:
        return picture('carte-' + field, priority, sizes)
    if field in TRANSITIONS:
        return scene(field, compact=True, priority=priority)
    return picture(field, priority, sizes)

def mission_media(field, priority=True):
    photos = {'stock': 'carte-stock', 'releve': 'mission-releve', 'toiture': 'mission-toiture'}
    if field in photos:
        return f'<figure class="mission-figure mission-photo">{picture(photos[field], priority)}</figure>'
    if field in TRANSITIONS:
        return scene(field, priority=priority)
    return f'<figure class="mission-figure">{picture(field, priority)}</figure>'
