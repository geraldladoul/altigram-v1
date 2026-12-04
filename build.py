"""Construit les pages et les métadonnées. Python 3.9+ ; aucune dépendance externe."""
from pathlib import Path
import sys, argparse, csv, json, re, shutil
from html import unescape
from urllib.parse import urlparse
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'src'))
from ui import nav,footer,e,mission_url,sector_url,field_asset
from contact import MISSIONS
from home import home
from pages import services_page,sectors_page,service_page,sector_page,main_page

def data(name):
    return json.loads((ROOT/'content'/f'{name}.json').read_text(encoding='utf-8'))
def build(public=False):
    c=data('site'); ss=data('services'); sectors=data('sectors')
    origin=c['production_origin' if public else 'preview_origin'].rstrip('/')
    parsed=urlparse(origin)
    if parsed.scheme!='https' or not parsed.netloc or parsed.path or parsed.query or parsed.fragment:
        raise ValueError('Renseigner une origine HTTPS sans chemin dans content/site.json.')
    if public and any(not c[k] for k in ('identite_editeur','adresse_editeur','immatriculation','hebergeur_coordonnees','contact_donnees','bases_et_conservation','email_public')):
        raise ValueError('Compléter les coordonnées et mentions de production dans content/site.json.')
    (ROOT/'private/missions.json').write_text(json.dumps(MISSIONS,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    out=ROOT/'dist'; out.mkdir(exist_ok=True)
    shutil.copytree(ROOT/'assets',out/'assets',dirs_exist_ok=True,ignore=shutil.ignore_patterns('.DS_Store'))
    pages=[]
    def add(path,title,description,body,intent,action,field='hero',ms='general',parent=None):
        pages.append((path,title,description,body,intent,action,field,ms,parent))
    add('/','Relevés, inspections et prises de vue par drone en Île-de-France | Altigram','Choisissez votre mission drone en Île-de-France avec Gérald Ladoul à Saint-Ouen-sur-Seine. Cubature, relevé, inspection, suivi de chantier et prise de vue.',home(ss,sectors,c),'Identifier sa prestation','Décrire mon projet')
    add('/prestations/','Prestataire drone BTP, assurance et énergie en Île-de-France | Altigram','Services drone en Île-de-France pour chantiers, assurances, énergie, géomètres et bureaux d’études. Exemples de livrables, contrôle et demandes de devis.',services_page(ss),'Comparer les prestations','Choisir une mission')
    add('/secteurs/','Drone institutionnel et technique par secteur en Île-de-France | Altigram','Collectivités, entreprises du bâtiment, cabinets d’expertise, exploitants photovoltaïques et bureaux d’études : choisissez les relevés utiles à vos équipes.',sectors_page(sectors,ss),'Trouver sa prestation par métier','Ouvrir une fiche métier')
    for s in ss:
        add(mission_url(s['id']),s['title'],s['desc'],service_page(s,ss,sectors),s['intro'],s['action'],s['field'],s['id'],('/prestations/','Prestations'))
    for s in sectors:
        if s['dedicated']: add(sector_url(s),s['title'],s['desc'],sector_page(s,ss),s['need'],'Décrire mon projet',s['field'],s['services'][0],('/secteurs/','Secteurs'))
    base=[
      ('methode','Méthode de relevé et de prise de vue','Comprendre le cadrage, les conditions d’acquisition, les contrôles et les restitutions pour préparer votre mission drone.','Comprendre la méthode','Décrire le besoin','releve','general'),
      ('programmes-multisites','Suivi récurrent de chantiers et stocks multi-sites','Organisez des passages mensuels ou trimestriels et recevez un plan comparatif et une synthèse commune à vos sites.','Planifier des passages','Programme récurrent','chantier','programme-recurrent'),
      ('experience-internationale','Gérald Ladoul, télépilote documentaire depuis 2015','Découvrez le parcours international de Gérald Ladoul, son approche du repérage et de la prise de vue aérienne pour le documentaire et la production.','Trouver son opérateur','Devis tournage','cinema','prise-de-vue-aerienne-cinema-documentaire'),
      ('contact','Contact et devis pour une mission drone','Demandez un devis ou posez une question à Gérald Ladoul pour une mission par drone en Île-de-France ou un tournage sur étude.','Contacter Altigram','Valider la demande','hero','general'),
      ('mentions-legales','Mentions légales','Consultez les informations relatives à l’éditeur Altigram, aux illustrations pédagogiques et à l’hébergement du site.','Identifier l’éditeur','Consulter le contact','hero','general'),
      ('confidentialite','Confidentialité et données des demandes','Consultez la notice sur les renseignements demandés, leur transmission et les conditions du formulaire Altigram.','Comprendre le traitement des demandes','Consulter la notice','hero','general')]
    for slug,t,d,i,act,f,ms in base:
        p='/'+slug+'/';add(p,t+' | Altigram',d,main_page(p,c),i,act,f,ms)
    rows=[]
    field_assets=set()
    for path,title,desc,body,intent,action,field,ms,parent in pages:
        raw=re.search(r'<h1[^>]*>(.*?)</h1>',body,re.S)[1]
        h1=' '.join(unescape(re.sub('<[^>]+>',' ',raw)).split())
        rows.append((path,intent,title,h1,action))
        addr=origin+path
        org={'@type':'Organization','@id':origin+'/#entreprise','name':'Altigram','alternateName':'ALTIGRAM','url':origin+'/','logo':origin+'/assets/brand/logo-clair.svg','address':{'@type':'PostalAddress','addressLocality':c['city'],'addressRegion':c['region'],'addressCountry':'FR'},'areaServed':[c['region'],'France'],'founder':{'@type':'Person','name':c['person']}}
        if c['email_public']:org['email']=c['email_public']
        if c['telephone']:org['telephone']=c['telephone']
        trail=[(origin+'/','Accueil')]
        if parent:trail.append((origin+parent[0],parent[1]))
        if path!='/':trail.append((addr,h1))
        graph=[org,{'@type':'WebPage','name':h1,'url':addr,'description':desc,'inLanguage':'fr-FR'}]
        if 'id="showreel"' in body:
            graph.append({'@type':'VideoObject','name':'Showreel drone de Gérald Ladoul','description':'Bande démo de prise de vue aérienne pour le documentaire, la publicité et le cinéma.','thumbnailUrl':origin+'/assets/field/showreel-lg.webp','uploadDate':'2026-07-21T07:49:55-07:00','duration':'PT2M46S','embedUrl':'https://www.youtube-nocookie.com/embed/oaD2Al9sEr0','inLanguage':'fr'})
        if len(trail)>1:graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':v,'item':u} for i,(u,v) in enumerate(trail)]})
        if path.startswith('/prestations/') and ms!='general':graph.append({'@type':'Service','name':h1,'url':addr,'provider':{'@id':origin+'/#entreprise'},'areaServed':c['region']})
        css=['tokens','site']; js=['site']
        if 'ag-anim' in body or 'ag-plates' in body:css+=['anim'];js+=['anim']
        if path=='/experience-internationale/':css+=['map'];js+=['map']
        if 'data-terrain-scene' in body:
            css+=['terrain'];js+=['terrain']
        if path=='/contact/':css+=['contact'];js+=['contact']
        head=''.join(f'<link rel="stylesheet" href="/assets/{x}.css">' for x in css)+''.join(f'<script defer src="/assets/{x}.js"></script>' for x in js)
        seo=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')
        html=f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#061B20"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{'index,follow' if public else 'noindex,nofollow'}"><link rel="canonical" href="{e(addr)}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Altigram"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(addr)}"><meta property="og:image" content="{e(origin)}/assets/field/{field_asset(field)}-lg.webp"><link rel="icon" href="/assets/brand/favicon.svg"><link rel="preload" href="/assets/font/inter.woff2" as="font" type="font/woff2" crossorigin>{head}<script type="application/ld+json">{seo}</script></head><body>{nav(path,ms)}<main id="contenu" tabindex="-1">{body}</main>{footer(c)}</body></html>"""
        field_assets.update(re.findall(r'/assets/field/([a-z0-9-]+[.]webp)',html))
        dest=out/path.strip('/');dest.mkdir(parents=True,exist_ok=True);(dest/'index.html').write_text(html,encoding='utf-8')
    for media in (out/'assets/field').glob('*.webp'):
        if media.name not in field_assets:
            media.unlink()
    sitemap=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for row in rows:ET.SubElement(ET.SubElement(sitemap,'url'),'loc').text=origin+row[0]
    ET.ElementTree(sitemap).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
    (out/'robots.txt').write_text('User-agent: *\n'+('Allow: /\nSitemap: '+origin+'/sitemap.xml\n' if public else 'Disallow: /\n'))
    with (ROOT/'docs/seo.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['Page','Intention','Title','H1','Conversion']);w.writerows(rows)
    print(f'{len(rows)} pages HTML construites dans {out} · '+('production' if public else 'aperçu privé'))

if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--production',action='store_true');build(args.parse_args().production)
