"""Composants communs. Les liens internes pointent vers des pages HTML pré-rendues."""
from html import escape
from urllib.parse import urlencode

def e(val):
    return escape(str(val), quote=True)

ICONS = {
    'target':'<circle cx="12" cy="12" r="7"/><path d="M12 2v5m0 10v5M2 12h5m10 0h5"/><circle cx="12" cy="12" r="1.5"/>',
    'map':'<path d="m3 5 6-2 6 3 6-2v15l-6 2-6-3-6 2zM9 3v15m6-12v15"/>',
    'ruler':'<path d="m3 16 13-13 5 5L8 21zM8 11l2 2m1-5 2 2m1-5 2 2"/>',
    'layers':'<path d="m2 8 10-5 10 5-10 5zM2 12l10 5 10-5M2 16l10 5 10-5"/>',
    'camera':'<path d="M3 7h4l2-3h6l2 3h4v13H3z"/><circle cx="12" cy="13" r="3.5"/>',
    'pin':'<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.4"/>',
    'aperture':'<circle cx="12" cy="12" r="9"/><path d="m8 4 5 8M18 5l-4 8m7 1-9-1m4 7-5-8M6 19l4-8M3 10l9 1"/>',
    'repeat':'<path d="M3 9a9 9 0 0 1 15-4l2 2M20 3v4h-4M21 15a9 9 0 0 1-15 4l-2-2m0 4v-4h4"/>',
    'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>',
    'down':'<path d="m6 9 6 6 6-6"/>',
    'check':'<path d="m5 12 4 4L19 6"/>',
    'file':'<path d="M5 2h10l4 4v16H5zM14 2v6h5M8 12h8m-8 4h6"/>',
    'globe':'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
}
def icon(key):
    return f'<svg class="ui-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[key]}</svg>'

def mission_url(id):
    return '/prestations/'+id+'/'
def sector_url(s):
    return '/secteurs/'+s['id']+'/' if s['dedicated'] else '/secteurs/#'+s['id']
def contact_url(origin, mission='general', intent='devis'):
    return '/contact/?'+urlencode({'intent':intent,'mission':mission,'origine':origin})
def link(href,label,cls='textlink'):
    return f'<a class="{e(cls)}" href="{e(href)}">{e(label)}</a>'
def button(href,label,secondary=False):
    return link(href,label,'button secondary' if secondary else 'button')
def kicker(label):
    return f'<p class="kicker"><span aria-hidden="true"></span>{e(label)}</p>'
def pill(text):
    return f'<span class="pill">{e(text)}</span>'
def brand():
    return '<span class="brand"><img src="/assets/brand/symbole.svg" width="46" height="28" alt=""><span>ALTIGRAM</span></span>'

ALT={
'hero':'Illustration de principe d’un drone de cartographie au premier plan d’une carrière de granulats.',
'stock':'Drone de cartographie devant les stocks de granulats d’une carrière, illustration de principe.',
'releve':'Drone de relevé devant un ouvrage à restituer en trois dimensions, illustration de principe.',
'toiture':'Drone d’inspection devant une couverture à documenter, illustration de principe.',
'thermo':'Drone de catégorie thermique devant des panneaux photovoltaïques, illustration de principe.',
'chantier':'Drone de cartographie devant un chantier en cours, illustration de principe.',
'cinema':'Drone de prise de vue au repérage d’un paysage, illustration de principe.'}
from pathlib import Path
import json
IMAGES=json.loads((Path(__file__).resolve().parents[1]/'content/images.json').read_text(encoding='utf-8'))
def picture(field,priority=False,sizes='(max-width: 700px) 100vw, 55vw'):
    path='/assets/field/'+field
    info=IMAGES[field]
    sw,sh=info['mobile'];w,h=info['large']
    loading='fetchpriority="high" loading="eager"' if priority else 'loading="lazy" decoding="async"'
    alt=info['alt'] or ALT[field]
    return f'<picture><source media="(max-width: 620px)" srcset="{path}-sm.webp" width="{sw}" height="{sh}"><img src="{path}-lg.webp" srcset="{path}-sm.webp {sw}w, {path}-lg.webp {w}w" sizes="{e(sizes)}" width="{w}" height="{h}" alt="{e(alt)}" {loading}></picture>'
def examples(kind):
    names={'cinema':['cadre-paysage','cadre-suivi','cadre-revelation'],'inspection':['detail-toiture'],'suivi':['panorama-chantier','station'],'thermo':['toiture-thermique','visible-pv']}.get(kind,[])
    if not names:return ''
    return '<div class="ag-plates">' + ''.join(f'<figure class="ag-plate"><a href="/assets/field/{n}-lg.webp" aria-label="Agrandir : {e(IMAGES[n]["alt"])}">{picture(n)}</a><figcaption>{e(IMAGES[n]["alt"])} · Illustration de principe</figcaption></figure>' for n in names)+'</div>'
def band(title,body,origin,mission='general',action='Demander un devis'):
    return f'<section class="contact-band" id="demande"><div class="wrap band-content"><div>{kicker("Votre projet")}<h2>{e(title)}</h2><p>{e(body)}</p></div><div class="actions">{button(contact_url(origin,mission),action)}{link(contact_url(origin,mission,"question"),"Poser une question","quiet light")}</div></div></section>'
def nav(path,mission="general"):
    items=[('/prestations/','Prestations'),('/secteurs/','Secteurs'),('/methode/','Méthode'),('/experience-internationale/','Parcours')]
    links=''.join(f'<a href="{u}"'+(' aria-current="page"' if path==u else '')+f'>{t}</a>' for u,t in items)
    return f"""<a href="#contenu" class="skip">Aller au contenu</a><header class="mast"><div class="wrap mast-inner"><a href="/" class="home-brand" aria-label="Altigram, accueil">{brand()}</a><nav aria-label="Navigation principale" id="main-nav">{links}<a class="mobile-only" href="/programmes-multisites/">Programmes multi-sites</a></nav><div class="mast-tools">{link(contact_url(path,mission),'Demander un devis','nav-cta')}<button class="menu-button" aria-expanded="false" aria-controls="main-nav" aria-label="Ouvrir le menu">{icon('menu')}</button></div></div></header>"""
def footer(config):
    return f"""<footer><div class="wrap foot-main"><div><a href="/" class="home-brand" aria-label="Altigram, accueil">{brand()}</a><p>{e(config['descriptor'])}</p></div><div><strong>{e(config['signature'])}</strong><p>Saint-Ouen-sur-Seine · Île-de-France</p></div><nav aria-label="Pied de page"><a href="/prestations/">Prestations</a><a href="/secteurs/">Secteurs</a><a href="/programmes-multisites/">Programmes multi-sites</a><a href="/contact/">Contact</a></nav></div><div class="wrap foot-bottom"><span>© Altigram · Gérald Ladoul</span><div><a href="/mentions-legales/">Mentions légales</a><a href="/confidentialite/">Confidentialité</a></div></div></footer>"""
def crumbs(items):
    return '<nav class="crumbs" aria-label="Fil d’Ariane"><ol><li><a href="/">Accueil</a></li>'+''.join('<li>'+ (link(u,t,'') if u else f'<span aria-current="page">{e(t)}</span>')+'</li>' for u,t in items)+'</ol></nav>'
def headings(label,title,intro):
    return f'<div class="page-heading">{kicker(label)}<h1>{e(title)}</h1><p class="lead">{e(intro)}</p></div>'
def linear_steps(items):
    return '<ol class="timeline">'+''.join(f'<li><h3>{e(r["title"])}</h3><p>{e(r["text"])}</p></li>' for r in items)+'</ol>'
