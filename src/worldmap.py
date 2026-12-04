"""Légendes géographiques et sélection au clavier de la carte du parcours."""
import json
from html import escape
from pathlib import Path


def marker(country):
    x, y = country["x"], country["y"]
    tx, ty, anchor = country["label"]
    direction = 1 if anchor == "start" else -1
    end = tx - direction * 3
    bend = end - direction * 4
    name = escape(country.get("map_name", country["name"]))
    return f'''<g class="worldmap-marker" data-mark="{country['code']}">
      <title>{escape(country['name'])}</title>
      <path d="M{x} {y} L{bend} {ty} H{end}"/>
      <circle class="worldmap-hit" cx="{x}" cy="{y}" r="8"/>
      <circle class="worldmap-dot" cx="{x}" cy="{y}" r="2.7"/>
      <text x="{tx}" y="{ty}" text-anchor="{anchor}" dy=".34em">{name}</text>
    </g>'''


def chart(box, countries):
    return f'''<svg class="worldmap-chart" viewBox="{box}" aria-hidden="true" focusable="false">
      <image href="/assets/carte-internationale.svg" width="900" height="365"/>
      {''.join(marker(country) for country in countries)}
    </svg>'''


def worldmap():
    source = Path(__file__).resolve().parents[1] / "content" / "pays.json"
    countries = json.loads(source.read_text(encoding="utf-8"))
    regions = [
        ("Amériques", "109 112 282 232", lambda c: c["region"].startswith("Amérique")),
        ("Europe, Caucase et Afrique", "338 52 306 199", lambda c: c["region"] in ("Caucase","Europe","Afrique")),
        ("Asie de l’Est", "688 78 196 80", lambda c: c["code"] == "KOR"),
    ]
    panels = []
    for name, box, belongs in regions:
        panels.append(f'<div class="worldmap-panel"><h3>{name}</h3>' +
                      chart(box, [c for c in countries if belongs(c)]) + '</div>')
    choices = []
    for index, country in enumerate(countries):
        field_id = "parcours-" + country["code"].lower()
        name = escape(country.get("display_name", country["name"]))
        region = escape(country["region"], quote=True)
        choices.append(
            f'<li><input type="radio" name="pays-parcours" id="{field_id}" '
            f'value="{name}" data-region="{region}" data-code="{country["code"]}"'
            + (" checked" if index == 0 else "") +
            f'><label for="{field_id}">{name}</label></li>'
        )
    return f'''<div class="worldmap" id="carte-des-tournages">
      <figure class="worldmap-figure" aria-label="Carte et liste des pays de prise de vue aérienne">
        <div class="worldmap-plot worldmap-global">{chart("0 0 900 365", countries)}</div>
        <div class="worldmap-regions">{''.join(panels)}</div>
        <figcaption class="worldmap-caption">
          <span class="worldmap-place" aria-live="polite" aria-atomic="true">France · Europe</span>
          <span>Prises de vue aériennes depuis 2015</span>
        </figcaption>
        <fieldset class="worldmap-choices"><legend>Sélectionnez un pays</legend><ul>{''.join(choices)}</ul></fieldset>
      </figure>
    </div>'''
