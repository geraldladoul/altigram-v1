"""Formulaire partagé par Sites et l'export statique. Le serveur annonce le transport."""
from html import escape

MISSIONS = {
    "cubature-stock-drone": "Cubature de stocks",
    "photogrammetrie-drone": "Photogrammétrie et modèle 3D",
    "inspection-toiture-drone": "Inspection de toiture et façade",
    "thermographie-drone": "Thermographie aérienne",
    "suivi-chantier-drone": "Suivi de chantier",
    "prise-de-vue-aerienne-cinema-documentaire": "Prise de vue cinéma et documentaire",
    "programme-recurrent": "Programme récurrent",
    "general": "Projet à préciser",
}


def field(name, label, limit, required=False, input_type="text", autocomplete="off", example=""):
    mandate = " required" if required else ""
    hint = f' placeholder="{escape(example)}"' if example else ""
    return f'''<label class="cf-field" for="cf-{name}"><span>{escape(label)}</span>
    <input id="cf-{name}" name="{name}" type="{input_type}" maxlength="{limit}" autocomplete="{autocomplete}"{mandate}{hint} aria-describedby="cf-{name}-error">
    <small id="cf-{name}-error" class="cf-error" hidden></small></label>'''


def form(mode="demo"):
    opt = "".join(f'<option value="{key}">{escape(value)}</option>' for key, value in MISSIONS.items())
    nom = field("nom", "Votre nom", 100, True, autocomplete="name")
    email = field("email", "Votre e-mail", 254, True, "email", "email")
    commune = field("commune", "Commune du projet", 140, True, autocomplete="address-level2", example="Ex. Saint-Ouen-sur-Seine")
    entreprise = field("entreprise", "Entreprise", 160, autocomplete="organization")
    tel = field("telephone", "Téléphone", 40, input_type="tel", autocomplete="tel")
    echeance = field("echeance", "Échéance souhaitée", 100, example="Ex. semaine du 15 mars")
    frequency = field("frequence", "Fréquence envisagée", 100, example="Ex. une fois par trimestre")
    livrable = field("livrable", "Livrable attendu", 220, example="Ex. un plan comparatif pour la réunion de chantier")
    return f'''<section id="demande" class="cf-shell" aria-label="Décrire votre demande">
    <form id="contact-form" method="post" action="/contact.php" class="cf-form" data-mode="{'live' if mode=='live' else 'demo'}">
    <fieldset class="cf-choice"><legend>Que souhaitez-vous faire ?</legend><div class="cf-switch">
    <label><input type="radio" name="intent" value="devis" checked><span>Demander un devis</span></label>
    <label><input type="radio" name="intent" value="question"><span>Poser une question</span></label></div></fieldset>
    <input type="hidden" name="origine" value="/contact/">
    <label class="cf-trap" aria-hidden="true">Laisser ce champ vide<input name="adresse_site" type="text" tabindex="-1" autocomplete="off" maxlength="160"></label>
    <div class="cf-grid">
    <div id="cf-topic" class="cf-wide" hidden><span id="cf-topic-text"></span> <button type="button" id="cf-edit-topic" aria-controls="cf-mission" aria-expanded="false">Préciser le sujet</button></div><label class="cf-field cf-wide" for="cf-mission"><span id="cf-mission-label">Prestation</span>
      <select id="cf-mission" name="mission" required aria-describedby="cf-mission-error"><option value="">Choisir une prestation</option>{opt}</select>
      <small id="cf-mission-error" class="cf-error" hidden></small></label>
    <div class="cf-location" data-devis>{commune}</div>
    {nom}
    {email}
    <label class="cf-field cf-wide" for="cf-message"><span id="cf-message-label">Votre projet</span>
    <textarea id="cf-message" name="message" rows="5" maxlength="4000" required aria-describedby="cf-message-error" placeholder="Décrivez le terrain, votre besoin et la décision à prendre."></textarea>
    <small id="cf-message-error" class="cf-error" hidden></small></label></div>
    <details class="cf-optional" data-devis><summary>Préciser mon projet <span>(facultatif)</span></summary>
    <div class="cf-grid">{entreprise}{tel}{echeance}{frequency}<div class="cf-wide">{livrable}</div></div></details>
    <p class="cf-privacy">Les informations saisies permettent à Gérald Ladoul de répondre à votre demande. <a href="/confidentialite/">Confidentialité</a></p>
    <div class="cf-send"><button id="cf-submit" type="submit" disabled>Vérifier ma demande</button>
    <p id="cf-transport" role="status">Mode démonstration · aucun message envoyé.</p></div>
    <p class="cf-status" id="cf-status" tabindex="-1" role="status" hidden></p>
    <noscript><p>Activez JavaScript pour sélectionner votre prestation et utiliser le formulaire.</p></noscript>
    </form></section>'''
