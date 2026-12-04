from ui import *
from diagrams import anim,gallery
from worldmap import worldmap
from contact import form
from cadre import legal_block
from reel import showreel
from media import thumbnail, mission_media
from special_samples import gallery_new

def service_card(s):
    url=mission_url(s['id'])
    return f'<article class="listing-card"><a class="listing-image" href="{url}" aria-label="{e(s["short"])}">{thumbnail(s["field"],sizes="(min-width: 900px) 32vw, 90vw")}</a><div><h2>{link(url,s["short"],"")}</h2><p>{e(s["desc"])}</p>{link(url,s["action"],"quiet")}</div></article>'

def services_page(ss):
    return '<div class="wrap">'+crumbs([(None,'Prestations')])+headings('Prestations','Quelle prestation drone pour votre projet ?','Cubature de stocks, inspection thermique, LiDAR, cartographie multispectrale ou tournage. Choisissez le document que vous souhaitez remettre à votre équipe.')+'<div class="listing-grid" id="toutes-les-prestations">'+''.join(service_card(s) for s in ss)+'</div></div>'

def service_page(s,ss,sectors):
    path=mission_url(s['id'])
    keys={'stock':'cubature','releve':'photo','toiture':'inspection','thermo':'thermo','chantier':'suivi','cinema':'cinema'}
    f=s['field']
    k=keys.get(f,f)
    main_media=showreel(autoplay=True) if f=='cinema' else mission_media(f)
    top_class='mission-top mission-top--cinema' if f=='cinema' else 'mission-top'
    if f in ('vefa','lidar','multispectral'):
        samples=gallery_new(f)
    elif f=='cinema':
        samples=''
    else:
        samples=gallery(k)+examples(k)
    tasks=''.join(f'<li><h3>{e(t["title"])}</h3><p>{e(t["text"])}</p></li>' for t in s['tasks'])
    sectorlinks=''.join(link(sector_url(x),x['short'],'chip') for x in sectors if x['id'] in s['sectors'])
    faqs=''.join(f'<details><summary>{e(x["q"])}</summary><p>{e(x["a"])}</p></details>' for x in s['faq'])
    more=next(x for x in ss if x['id']==s['related'])
    extra=link('/experience-internationale/','Découvrir le parcours de Gérald','quiet') if k=='cinema' else ''
    moving=f'<section class="section wrap" id="demonstration">{kicker("Comprendre la mesure")}<h2>{"Du volume au tonnage." if k=="cubature" else "Des photographies au modèle 3D."}</h2>{anim(k,path)}</section>' if k in ('cubature','photo') else ''
    return f"""
<div class="wrap">{crumbs([('/prestations/','Prestations'),(None,s['short'])])}<div class="{top_class}"><div>{headings('Prestation drone',s['h1'],s['intro'])}<div class="actions">{button(contact_url(path,s['id']),s['action'])}{link('#livrables','Voir les livrables','quiet')}</div></div>
{main_media}</div></div>
<div class="mission-spec"><div class="wrap"><span>{icon('target')}Configuration de référence</span><p><strong>{e(s['model'])}.</strong> {e(s['modelNote'])}</p></div></div>
<section class="section wrap" id="taches">{kicker("Sur le terrain")}<h2>Ce que nous documentons.</h2><ul class="task-grid">{tasks}</ul></section>
<section class="samples" id="livrables"><div class="wrap">{kicker('À la livraison')}<h2>Ce que vous recevez.</h2><ul class="files">{''.join(f'<li>{icon("file")}{e(x)}</li>' for x in s['files'])}</ul>{samples}</div></section>
{moving}
<section class="section wrap" id="deroule">{kicker("Organisation")}<h2>Les étapes de votre mission.</h2>{linear_steps(s['steps'])}</section>
<div class="details-bg"><div class="wrap section details-cols"><section id="devis-parametres"><h2>Pour établir votre devis</h2><ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in s['params'])}</ul></section><section id="questions"><h2>Vos questions</h2>{faqs}</section></div></div>
<section class="section wrap related" id="metiers"><div><h2>Votre secteur</h2><div class="rowlinks">{sectorlinks}</div></div><div><h2>À découvrir aussi</h2>{link(mission_url(more['id']),more['short'],'quiet')}{extra}</div></section>
{band(s['action']+'.','Précisez le lieu, votre échéance et l’usage prévu des fichiers.',path,s['id'])}"""
def sectors_page(sectors,ss):
    refs=''.join(link('#'+s['id'],s['short'],'chip') for s in sectors)
    articles=''
    for s in sectors:
        field='environnement' if s['id']=='agriculture-environnement' else s['field']
        assoc=[next(x for x in ss if x['id']==j) for j in s['services']]
        links=''.join(link(mission_url(x['id']),x['short'],'quiet') for x in assoc)
        articles+=f'<article class="sector-row" id="{e(s["id"])}"><div class="sector-visual">{thumbnail(field)}</div><div><h2>{e(s["short"])}</h2><p>{e(s["need"])}</p><p><strong>Livrable.</strong> {e(s["delivery"])}</p><div class="rowlinks">{links}</div><div class="actions">{(link(sector_url(s),"Lire la fiche métier","textlink") if s["dedicated"] else "")}{link(contact_url("/secteurs/",assoc[0]["id"]),"Décrire mon besoin","textlink")}</div></div></article>'
    return '<div class="wrap">'+crumbs([(None,'Secteurs')])+headings('Votre secteur','Quel est votre métier ?','Retrouvez les décisions à préparer, les documents à transmettre et les prestations adaptées à votre activité.')+f'<div class="index-chips">{refs}</div><div class="sector-list">{articles}</div></div>'
def sector_page(s,ss):
    path=sector_url(s)
    cards=''.join(service_card(next(x for x in ss if x['id']==j)) for j in s['services'])
    return f'<div class="wrap">{crumbs([("/secteurs/","Secteurs"),(None,s["short"])])}<div class="mission-top"><div>{headings("Votre secteur",s["h1"],s["intro"])}{button(contact_url(path,s["services"][0]),"Décrire mon projet")}</div>{mission_media(s["field"])}</div><section class="section"><h2>De la demande au dossier.</h2><div class="triad"><div><h3>Votre décision</h3><p>{e(s["need"])}</p></div><div><h3>Le fichier à partager</h3><p>{e(s["delivery"])}</p></div><div><h3>Au passage suivant</h3><p>{e(s["repeat"])}</p></div></div><div class="sample-note">{icon("file")}<div><strong>Exemple de restitution</strong><p>{e(s["example"])}</p></div></div></section><section class="section no-top"><h2>Les prestations pour votre équipe.</h2><div class="listing-grid">{cards}</div></section></div>'+band('Préparons votre demande.','Indiquez le site et le document dont votre équipe a besoin.',path,s['services'][0])

def main_page(path,c):
    meta={
    '/methode/':('Méthode','Du premier échange aux fichiers remis.','Nous partons du document dont votre équipe a besoin. Le cadrage fixe les prises de vue, les contrôles et les conditions du prochain passage.'),
    '/programmes-multisites/':('Programmes multi-sites','Comparer vos sites dans la durée.','Un chantier par trimestre ou plusieurs carrières chaque mois. Une trame commune permet de suivre chaque site et de rapprocher les résultats.'),
    '/experience-internationale/':('Parcours','Un regard de documentaire, depuis 2015.','Gérald Ladoul est télépilote et opérateur de prise de vue aérienne. Basé à Saint-Ouen-sur-Seine, il accompagne les équipes image du repérage à la livraison des plans.'),
    '/contact/':('Contact','Parlons de votre projet.','Dites-nous ce que vous souhaitez mesurer, inspecter, suivre ou montrer.'),
    '/mentions-legales/':('Informations du site','Mentions légales','Informations relatives à l’édition de ce site.'),
    '/confidentialite/':('Données personnelles','Confidentialité','Les informations que vous choisissez de transmettre servent à traiter votre demande.')}
    label,title,intro=meta[path]
    head=crumbs([(None,label)])+headings(label,title,intro)
    if path=='/contact/':
        return f'<div class="wrap contact-page">{head}{form("demo")}</div>'
    if path=='/methode/':
        steps=[{'title':'Définir la décision','text':'Vous précisez qui utilisera les fichiers, sur quel logiciel et pour quelle décision. Nous convenons de l’emprise, des formats et du calendrier.'},{'title':'Préparer le terrain','text':'Nous examinons le site, ses accès, les contraintes de vol et les conditions de lumière ou de météo. Le devis précise les conditions d’intervention.'},{'title':'Acquérir et contrôler','text':'Le capteur et le protocole suivent l’usage retenu. Les contrôles et les références sont définis avec votre équipe avant le passage.'},{'title':'Remettre les fichiers','text':'Vous recevez les images, plans ou modèles convenus avec leur date, leurs repères et leurs limites d’usage. Nous préparons le passage suivant si nécessaire.'}]
        return f'<div class="wrap">{head}{linear_steps(steps)}{legal_block()}<section class="section"><h2>Comment obtient-on un modèle exploitable ?</h2>{anim("photo",path)}</section></div>'+band('Quel fichier vous faut-il ?','Indiquez l’usage prévu. Nous préciserons ensemble le type de relevé.',path)
    if path=='/programmes-multisites/':
        steps=[{'title':'Passage initial','text':'Définir l’emprise, la nomenclature des sites et le dossier de référence.'},{'title':'Points de vue','text':'Consigner les axes, cadrages, points de contrôle et repères reproductibles.'},{'title':'Passages réguliers','text':'Fixer une cadence mensuelle ou trimestrielle avec les responsables de site.'},{'title':'Comparaison','text':'Mettre côte à côte les vues, les zones et les quantités de chaque campagne.'},{'title':'Synthèse commune','text':'Fournir le tableau par site, les évolutions et un index des documents datés.'}]
        return f'<div class="wrap">{head}<div class="wide-figure">{picture("chantier",True,"100vw")}</div><section class="section" id="calendrier"><h2>Le déroulé d’un suivi.</h2>{linear_steps(steps)}</section><section class="dock-example" id="station"><div>{kicker("Passages récurrents")}<h2>Une station sur site ?</h2><p>Pour des passages fréquents, nous étudions avec vous l’implantation d’une station DJI Dock 3 et le choix d’un Matrice 4D ou 4TD. Emplacement, liaison, maintenance et autorisations d’opération à distance sont examinés au devis.</p></div>{picture("station")}</section></div>'+band('Organiser vos prochains passages.','Indiquez le nombre de sites, les communes et la fréquence souhaitée.',path,'programme-recurrent')
    if path=='/experience-internationale/':
        return f'<div class="wrap">{head}<div class="story">{showreel()}<div><h2>Choisir l’axe qui révèle un lieu.</h2><p>Un mouvement latéral peut dévoiler une vallée derrière une crête. En repérage, Gérald cherche ce premier plan, observe le sens de la lumière et échange avec la réalisation sur le moment où le paysage doit entrer dans le cadre.</p><p>La cadence, le profil image et l’organisation des rushes se décident avec l’équipe caméra pour préparer le montage.</p>{link("/prestations/prise-de-vue-aerienne-cinema-documentaire/","Préparer la prise de vue","quiet")}</div></div><section class="section" id="pays">{kicker("Prises de vue aériennes")}<h2>Les terrains de tournage.</h2><p class="section-intro">Gérald a pratiqué la prise de vue aérienne dans les pays ci-dessous. Il intervient dans toute la France et à l’international. Les autorisations de tournage et de vol sont étudiées pays par pays avec la production.</p>{worldmap()}</section></div>'+band('Préparer votre tournage.','Parlez-nous du lieu, de la séquence et de vos dates de production.',path,'prise-de-vue-aerienne-cinema-documentaire','Demander un devis tournage')
    if path=='/mentions-legales/':
        content='<h2>Édition</h2><p>'+e(c['identite_editeur'] or 'Altigram est le projet d’activité drone de Gérald Ladoul, à Saint-Ouen-sur-Seine. Cette première édition est un aperçu privé.')+'</p>'
        for key,label_ in [('adresse_editeur','Adresse professionnelle'),('immatriculation','Immatriculation'),('email_public','Contact'),('telephone','Téléphone'),('hebergeur_coordonnees','Hébergement')]:
            if c[key]:content+=f'<h2>{label_}</h2><p>{e(c[key])}</p>'
        if not c['identite_editeur']:content+='<p>Les coordonnées légales de l’éditeur et de l’hébergeur seront complétées pour l’ouverture publique.</p>'
        content+='<h2>Images et exemples</h2><p>Gérald Ladoul présente son showreel dans la rubrique prise de vue. Les vues techniques illustrent les types de restitution proposés. Les valeurs des démonstrations sont des exemples pédagogiques. Les marques de matériel identifient les configurations de référence étudiées selon le projet.</p>'
    else:
        content='<h2>Vos demandes</h2><p>Le formulaire distingue les demandes de renseignement et de devis. Le nom, l’adresse e-mail et le message permettent de répondre. Pour un devis, la prestation et la commune précisent le périmètre de la mission. Les autres renseignements sont facultatifs.</p>'
        content+='<h2>Transmission</h2><p>En mode démonstration, la validation se fait sur votre appareil et le contenu du formulaire reste dans votre navigateur. Lorsque la messagerie est activée, le formulaire transmet les champs au service de messagerie configuré pour que Gérald Ladoul puisse vous répondre. Vous pouvez vérifier le mode affiché avant l’envoi.</p>'
        content+='<h2>Conservation et exercice des droits</h2><p>'+e(c['bases_et_conservation'] or 'Pour cette version privée en démonstration, Altigram ne conserve aucune demande. Les bases juridiques, durées de conservation et coordonnées d’exercice des droits seront précisées avant l’activation publique du formulaire.')+'</p>'
        if c['contact_donnees']:content+='<p>'+e(c['contact_donnees'])+'</p>'
        content+='<h2>Mesure d’audience</h2><p>Le site Altigram ne dépose aucun cookie de mesure d’audience. Sur la page Prise de vue aérienne, le lecteur YouTube en mode de confidentialité avancé se charge dès l’ouverture pour une lecture automatique muette. Sur les autres pages, il se charge au clic sur « Lire le showreel ». Le chargement du lecteur transmet notamment votre adresse IP au fournisseur vidéo. L’accès à l’aperçu privé relève de l’authentification de la plateforme Sites.</p>'
    return f'<div class="wrap">{head}<article class="prose">{content}</article></div>'
