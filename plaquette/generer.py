#!/usr/bin/env python3
"""Génère la plaquette AVIAMEI (capability statement) en FR et EN.

Sortie : plaquette/capability-statement-fr.html et -en.html.
PDF A4 : python3 plaquette/generer.py --pdf  (nécessite Playwright + Chromium).
Les PDF sont exclus de Git (.gitignore). Le HTML est la source.

Contact : remplacer les valeurs de CONTACT ci-dessous avant diffusion.
"""
import sys
from html import escape
from pathlib import Path

ICI = Path(__file__).resolve().parent

CONTACT = {
    "nom": "[Prénom Nom], fondateur",
    "email": "[email professionnel]",
    "tel": "[+33 …]",
    "web": "[site / LinkedIn]",
}

TEXTES = {
    "fr": {
        "lang": "fr",
        "titre": "Plaquette AVIAMEI",
        "accroche": "Inspection tierce partie et expediting — Oil & Gas",
        "intro": "Nous témoignons, mesurons et rapportons — sans complaisance et sans délai. "
                 "Ingénieur mécatronicien et pilote de ligne, le fondateur applique à chaque "
                 "inspection la discipline du cockpit : préparation, check-lists, débriefing.",
        "chiffres": [("10+", "ans d'expérience terrain"), ("40+", "fabricants inspectés"),
                     ("20+", "projets internationaux"), ("2019", "création d'AVIAMEI")],
        "t_services": "Services",
        "services": [
            "Inspection fournisseur et surveillance de fabrication",
            "Témoignage FAT / SAT, épreuves hydrauliques, essais de performance",
            "Contrôles dimensionnels, visuels, peinture, revue documentaire (MDR)",
            "Électrique et ATEX",
            "Expediting : suivi d'avancement, colisage, release (IRN)",
        ],
        "t_specialites": "Spécialités et référentiels",
        "specialites": [
            ("Machines tournantes", "API 676 · API 682"),
            ("Équipements sous pression", "ASME VIII · CODAP · DESP"),
            ("Électrique & ATEX", "IEC 60079 · 2014/34/UE · qualifié INERIS"),
            ("CND & matériaux", "Revue CND, certificats EN 10204"),
        ],
        "t_engagements": "Nos engagements",
        "engagements": [
            ("Rapport flash le jour même", "rapport complet sous 24 h ouvrées"),
            ("Verdict lisible en 30 secondes", "preuves chiffrées et photos en annexe"),
            ("Impartialité", "système qualité aligné sur ISO/IEC 17020, organisme de type A"),
            ("Confidentialité", "données client cloisonnées, jamais publiées"),
        ],
        "t_references": "Références",
        "l_clients": "Clients finaux & EPC",
        "l_projets": "Projets",
        "l_pour": "Missions pour le compte de",
        "t_zone": "Zone d'intervention",
        "zone": "Basé près d'Angers — France, Europe, Moyen-Orient, international",
        "t_langues": "Langues",
        "langues": "Français · Arabe · Anglais · Espagnol",
        "t_contact": "Contact",
    },
    "en": {
        "lang": "en",
        "titre": "AVIAMEI Capability Statement",
        "accroche": "Third-party inspection & expediting — Oil & Gas",
        "intro": "We witness, measure and report — impartially and on time. "
                 "A mechatronics engineer and airline pilot, the founder brings cockpit "
                 "discipline to every inspection: preparation, checklists, debriefing.",
        "chiffres": [("10+", "years of field experience"), ("40+", "manufacturers inspected"),
                     ("20+", "international projects"), ("2019", "AVIAMEI founded")],
        "t_services": "Services",
        "services": [
            "Vendor inspection and manufacturing surveillance",
            "FAT / SAT witnessing, hydrostatic and performance tests",
            "Dimensional, visual and coating inspection, MDR review",
            "Electrical and ATEX",
            "Expediting: progress follow-up, packing, release (IRN)",
        ],
        "t_specialites": "Specialties & codes",
        "specialites": [
            ("Rotating equipment", "API 676 · API 682"),
            ("Pressure equipment", "ASME VIII · CODAP · PED"),
            ("Electrical & ATEX", "IEC 60079 · 2014/34/EU · INERIS-qualified"),
            ("NDE & materials", "NDE review, EN 10204 certificates"),
        ],
        "t_engagements": "Our commitments",
        "engagements": [
            ("Flash report same day", "full report within 24 working hours"),
            ("Verdict readable in 30 seconds", "measured evidence and photos attached"),
            ("Impartiality", "quality system aligned with ISO/IEC 17020, type A body"),
            ("Confidentiality", "client data segregated, never published"),
        ],
        "t_references": "References",
        "l_clients": "End clients & EPCs",
        "l_projets": "Projects",
        "l_pour": "On behalf of",
        "t_zone": "Coverage",
        "zone": "Based near Angers, France — Europe, Middle East, worldwide",
        "t_langues": "Languages",
        "langues": "French · Arabic · English · Spanish",
        "t_contact": "Contact",
    },
}

REFERENCES = {
    "clients": ["ADNOC", "Saipem", "Technip Energies", "BP", "PDO", "Petrobras", "TÜPRAŞ"],
    "projets": ["Hail & Ghasha", "FPSO Kaminho", "FPSO P-78", "Dalma Gas",
                "West-to-East Pipeline", "BP GH Lingen"],
    "pour": ["DNV", "Intertek", "Fulkrum", "Intersica"],
}

CSS = """
@page { size: A4; margin: 0; }
:root { --navy:#0f2a44; --ink:#1d2733; --mute:#5b6876; --line:#d9dee4; --accent:#c8862a; --bg:#ffffff; --soft:#f3f5f7; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { background:var(--bg); }
body { font-family:Inter, "Helvetica Neue", Arial, sans-serif; color:var(--ink); font-size:9.6pt; line-height:1.45;
       -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { width:210mm; height:297mm; overflow:hidden; margin:0 auto; display:flex; flex-direction:column; }
header { background:var(--navy); color:#fff; padding:15mm 16mm 10mm; }
.brand { display:flex; align-items:baseline; gap:10px; }
.brand h1 { font-size:28pt; letter-spacing:.14em; font-weight:800; }
.brand span { font-size:11pt; font-weight:500; opacity:.85; letter-spacing:.04em; }
.rule { width:42px; height:3px; background:var(--accent); margin:9px 0 8px; }
.accroche { font-size:12pt; font-weight:600; }
.intro { margin-top:6px; max-width:150mm; opacity:.85; font-size:9.6pt; }
.chiffres { display:grid; grid-template-columns:repeat(4,1fr); border-bottom:1px solid var(--line); }
.chiffre { padding:6mm 0 5mm; text-align:center; }
.chiffre + .chiffre { border-left:1px solid var(--line); }
.chiffre b { display:block; font-size:20pt; font-weight:700; color:var(--navy); line-height:1.1; }
.chiffre small { color:var(--mute); font-size:8.4pt; }
main { padding:7mm 16mm 0; display:grid; grid-template-columns:1fr 1fr; gap:6mm 10mm; flex:1; align-content:start; }
h2 { font-size:8.4pt; text-transform:uppercase; letter-spacing:.14em; color:var(--navy); font-weight:700;
     padding-bottom:4px; border-bottom:2px solid var(--accent); display:inline-block; margin-bottom:9px; }
ul.points { list-style:none; }
ul.points li { padding:4px 0 4px 14px; position:relative; border-bottom:1px solid var(--soft); }
ul.points li::before { content:""; position:absolute; left:0; top:10px; width:5px; height:5px; background:var(--accent); }
dl.spec div { display:flex; justify-content:space-between; gap:8px; padding:5px 0; border-bottom:1px solid var(--soft); }
dl.spec dt { font-weight:600; }
dl.spec dd { color:var(--mute); text-align:right; }
.eng div { padding:5px 0; border-bottom:1px solid var(--soft); }
.eng b { color:var(--navy); }
.eng span { color:var(--mute); }
.refs { grid-column:1 / -1; }
.refs .ligne { display:grid; grid-template-columns:44mm 1fr; padding:5px 0; border-bottom:1px solid var(--soft); }
.refs .ligne em { font-style:normal; color:var(--mute); font-size:8.6pt; padding-top:1px; }
.refs .ligne p { font-weight:500; }
footer { margin-top:6mm; background:var(--soft); padding:7mm 16mm; display:grid; grid-template-columns:1.3fr 1fr 1fr; gap:8mm; }
footer h3 { font-size:7.8pt; text-transform:uppercase; letter-spacing:.12em; color:var(--mute); font-weight:600; margin-bottom:3px; }
footer p { font-size:9pt; }
footer .contact p { line-height:1.55; }
@media screen { body { background:#e7eaee; } .page { box-shadow:0 2px 18px rgba(15,42,68,.15); margin:16px auto; background:#fff; } }
@media screen and (max-width:820px) {
  .page { width:auto; height:auto; margin:0; }
  header, main, footer { padding-left:16px; padding-right:16px; }
  main, footer { grid-template-columns:1fr; }
  .chiffres { grid-template-columns:repeat(2,1fr); }
  .refs .ligne { grid-template-columns:1fr; }
}
"""


def li(items):
    return "".join(f"<li>{escape(i)}</li>" for i in items)


def page(t):
    chiffres = "".join(f'<div class="chiffre"><b>{escape(v)}</b><small>{escape(l)}</small></div>'
                       for v, l in t["chiffres"])
    spec = "".join(f"<div><dt>{escape(a)}</dt><dd>{escape(b)}</dd></div>" for a, b in t["specialites"])
    eng = "".join(f"<div><b>{escape(a)}</b> — <span>{escape(b)}</span></div>" for a, b in t["engagements"])
    refs = "".join(f'<div class="ligne"><em>{escape(t[k])}</em><p>{escape(" · ".join(REFERENCES[r]))}</p></div>'
                   for k, r in (("l_clients", "clients"), ("l_projets", "projets"), ("l_pour", "pour")))
    c = CONTACT
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t['titre'])}</title><style>{CSS}</style></head>
<body><div class="page">
<header>
  <div class="brand"><h1>AVIAMEI</h1><span>Inspection &amp; Expediting</span></div>
  <div class="rule"></div>
  <p class="accroche">{escape(t['accroche'])}</p>
  <p class="intro">{escape(t['intro'])}</p>
</header>
<section class="chiffres">{chiffres}</section>
<main>
  <section><h2>{escape(t['t_services'])}</h2><ul class="points">{li(t['services'])}</ul></section>
  <section><h2>{escape(t['t_specialites'])}</h2><dl class="spec">{spec}</dl></section>
  <section class="refs"><h2>{escape(t['t_references'])}</h2>{refs}</section>
  <section class="eng" style="grid-column:1 / -1"><h2>{escape(t['t_engagements'])}</h2>{eng}</section>
</main>
<footer>
  <div class="contact"><h3>{escape(t['t_contact'])}</h3>
    <p><b>{escape(c['nom'])}</b><br>{escape(c['email'])}<br>{escape(c['tel'])}<br>{escape(c['web'])}</p></div>
  <div><h3>{escape(t['t_zone'])}</h3><p>{escape(t['zone'])}</p></div>
  <div><h3>{escape(t['t_langues'])}</h3><p>{escape(t['langues'])}</p></div>
</footer>
</div></body></html>
"""


def main():
    fichiers = []
    for code, t in TEXTES.items():
        f = ICI / f"capability-statement-{code}.html"
        f.write_text(page(t), encoding="utf-8")
        fichiers.append(f)
        print("HTML :", f)
    if "--pdf" in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            nav = p.chromium.launch()
            pg = nav.new_page()
            for f in fichiers:
                pg.goto(f.as_uri())
                pdf = f.with_suffix(".pdf")
                pg.pdf(path=str(pdf), format="A4", print_background=True, prefer_css_page_size=True)
                print("PDF  :", pdf)
            nav.close()


if __name__ == "__main__":
    main()
