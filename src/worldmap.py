"""Editable, network-independent map of Gérald Ladoul's aerial filming experience."""

import json
from html import escape
from pathlib import Path


def worldmap():
    countries = json.loads(
        (Path(__file__).resolve().parents[1] / "content" / "pays.json").read_text(
            encoding="utf-8"
        )
    )
    points = []
    choices = []
    for index, country in enumerate(countries):
        country_id = f"parcours-pays-{index + 1}"
        name = escape(country["name"])
        region = escape(country["region"], quote=True)
        code = country.get("code", "")
        checked = " checked" if index == 0 else ""
        if code:
            left = country["x"] / 900 * 100
            top = country["y"] / 365 * 100
            active = " is-active" if index == 0 else ""
            points.append(
                f'<label for="{country_id}" class="worldmap-pin{active}" '
                f'data-mark="{code}" title="{name}" aria-hidden="true" '
                f'style="left:{left:.3f}%;top:{top:.3f}%"></label>'
            )
        choices.append(
            f'<li><input type="radio" name="pays-parcours" id="{country_id}" '
            f'aria-label="{name}" value="{name}" data-region="{region}" '
            f'data-code="{code}"{checked}><label for="{country_id}">{name}</label></li>'
        )
    return f"""
    <section class="worldmap" id="carte-des-tournages" aria-labelledby="titre-carte">
      <h2 id="titre-carte">Les pays du parcours</h2>
      <figure class="worldmap-figure">
        <div class="worldmap-plot">
          <img width="900" height="365" loading="lazy" decoding="async" src="/assets/carte-internationale.svg" alt="Carte des pays de prise de vue aérienne. La liste complète suit la carte.">
          {''.join(points)}
        </div>
        <figcaption class="worldmap-caption">
          <span class="worldmap-place" aria-live="polite" aria-atomic="true">France · Europe</span>
          <span>Pays de prise de vue aérienne depuis 2015</span>
        </figcaption>
      </figure>
      <fieldset class="worldmap-choices">
        <legend>Sélectionnez un pays sur la carte ou dans la liste.</legend>
        <ul>{''.join(choices)}</ul>
      </fieldset>
      <p class="worldmap-note">Les repères situent les pays à l’échelle du monde. La Corée et le Congo figurent dans la liste en attendant de préciser leur localisation.</p>
    </section>
    """
