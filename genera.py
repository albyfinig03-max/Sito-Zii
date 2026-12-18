#!/usr/bin/env python3
"""
Genera le pagine del sito di La Cousinera.

Le parti comuni (testa, intestazione, menu, piè di pagina) stanno in _sorgente/parti/,
il contenuto di ogni pagina in _sorgente/pagine/. Questo script le unisce e scrive
le pagine finali che GitHub Pages pubblica (index.html e una cartella per pagina).

Uso:  python3 genera.py

Nelle pagine sorgente si possono usare tre scorciatoie:
  @/percorso          -> percorso dalla radice del sito (es. @/assets/foto/bancone.jpg)
  href="@chi-siamo"   -> collegamento a un'altra pagina (href="@home" per la home)
  <foto nome="bancone" alt="..." didascalia="..." sizes="..." class="..." zoom parallax eager></foto>
                      -> figura con WebP responsive, JPG di riserva, dimensioni e lazy loading
Serve Pillow (pip install pillow) per leggere le foto e creare i WebP.
"""
import hashlib
import html
import json
import re
from pathlib import Path

from PIL import Image

RADICE = Path(__file__).parent
SORGENTE = RADICE / "_sorgente"
FOTO = RADICE / "assets" / "foto"
WEBP = FOTO / "webp"
URL_SITO = "https://cousinera.it/"
LARGHEZZE = (640, 1100)

# Ordine del menu e del percorso tra le pagine
PAGINE = [
    {"slug": "home", "voce": "Home", "num": "",
     "titolo": "La Cousinera · Dispensario Gastronomico ad Antignano (AT)",
     "descrizione": "La Cousinera, il Dispensario Gastronomico di Alice e Davide ad Antignano (AT): pasta fresca, gastronomia da asporto, formaggi selezionati, croissant al burro e prodotti tipici piemontesi.",
     "og": "vetrina-chiesa"},
    {"slug": "chi-siamo", "voce": "Chi siamo", "num": "I",
     "titolo": "Chi siamo · Piacere, sono Alice! · La Cousinera, Antignano",
     "descrizione": "La storia della Cousinera raccontata da Alice e Davide: un sogno condiviso diventato una bottega gastronomica nel cuore di Antignano, in provincia di Asti.",
     "og": "alice-al-banco"},
    {"slug": "gastronomia", "voce": "La gastronomia", "num": "II",
     "titolo": "La gastronomia · Pasta fresca, piatti pronti e formaggi · La Cousinera, Antignano",
     "descrizione": "Pasta fresca, piatti di gastronomia da asporto, formaggi selezionati, prodotti tipici del territorio e preparazioni dolci: il bancone della Cousinera ad Antignano (AT).",
     "og": "piatti-dallalto"},
    {"slug": "meraviglie-di-gusto", "voce": "Meraviglie di gusto", "num": "III",
     "titolo": "Meraviglie di gusto · L'ingrediente segreto è la meraviglia · La Cousinera",
     "descrizione": "Il diario gastronomico della Cousinera: la lavorazione dei nostri croissant al burro, il Burro 1889 delle Fattorie Fiandino e la torta di nocciole con lo Zabà di Alberto Marchetti.",
     "og": "croissant-2-forma"},
    {"slug": "festivita", "voce": "Festività", "num": "IV",
     "titolo": "Festività · Ogni festa ha il suo sapore · Cesti natalizi ad Antignano · La Cousinera",
     "descrizione": "Le feste alla Cousinera di Antignano: per Natale cesti, pacchi e scatole regalo con prodotti tipici e specialità gastronomiche, su prenotazione.",
     "og": "scaffale-natale"},
    {"slug": "parlano-di-noi", "voce": "Parlano di noi", "num": "V",
     "titolo": "Parlano di noi · «Dispensario gastronomico ad Antignano» di Renato Dutto · La Cousinera",
     "descrizione": "L'articolo di Renato Dutto dedicato all'inaugurazione della Cousinera, il dispensario gastronomico di Alice Dal Col e Davide Cannella ad Antignano.",
     "og": "articolo-renato-dutto"},
    {"slug": "vieni-a-trovarci", "voce": "Vieni a trovarci", "num": "VI",
     "titolo": "Vieni a trovarci · Piazza IV Novembre 1, Antignano (AT) · La Cousinera",
     "descrizione": "Dove siamo: La Cousinera, Dispensario Gastronomico in Piazza IV Novembre 1 ad Antignano (Asti). Contatti, orari, mappa e indicazioni.",
     "og": "vetrina-verticale"},
    # fuori dal menu: si raggiunge dal piè di pagina e dal banner dei cookie
    {"slug": "privacy-e-cookie", "voce": "Privacy e cookie", "num": "", "menu": False,
     "titolo": "Privacy e cookie · La Cousinera, Antignano",
     "descrizione": "Come il sito della Cousinera tratta i dati di chi lo visita: niente statistiche né pubblicità, solo la mappa di Google, caricata con il vostro consenso.",
     "og": "bancone"},
]


def base_di(slug):
    return "./" if slug == "home" else "../"


def url_pagina(slug, base):
    return base if slug == "home" else f"{base}{slug}/"


def versione(f):
    return hashlib.sha1((RADICE / f).read_bytes()).hexdigest()[:8]


def leggi(percorso):
    return (SORGENTE / percorso).read_text(encoding="utf-8")


def crea_webp(nome):
    """Crea le versioni WebP di una foto, se mancano o sono più vecchie del JPG."""
    jpg = FOTO / f"{nome}.jpg"
    with Image.open(jpg) as im:
        larghezza, altezza = im.size
        misure = sorted({min(l, larghezza) for l in LARGHEZZE})
        WEBP.mkdir(exist_ok=True)
        for l in misure:
            dest = WEBP / f"{nome}-{l}.webp"
            GENERATI.add(dest.name)
            if not dest.exists() or dest.stat().st_mtime < jpg.stat().st_mtime:
                h = round(altezza * l / larghezza)
                im.convert("RGB").resize((l, h), Image.LANCZOS).save(dest, "WEBP", quality=80, method=6)
    return larghezza, altezza, misure


USATE = set()
GENERATI = set()


def figura(attr, base):
    nome = attr["nome"]
    USATE.add(nome)
    larghezza, altezza, misure = crea_webp(nome)
    srcset = ", ".join(f"{base}assets/foto/webp/{nome}-{l}.webp {l}w" for l in misure)
    sizes = attr.get("sizes", "(max-width: 760px) 92vw, 50vw")
    alt = html.escape(attr["alt"], quote=True)
    carica = 'fetchpriority="high"' if "eager" in attr else 'loading="lazy"'
    classi = " ".join(c for c in ["foto", attr.get("class", "")] if c)
    paral = " data-parallax" if "parallax" in attr else ""
    immagine = (f'<span class="cornice"{paral}><picture>'
                f'<source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
                f'<img src="{base}assets/foto/{nome}.jpg" alt="{alt}" width="{larghezza}" height="{altezza}" {carica} decoding="async">'
                f'</picture></span>')
    if "zoom" in attr:
        pieno = attr.get("full", nome)
        immagine = (f'<button type="button" class="g-btn" data-full="{base}assets/foto/{pieno}.jpg" '
                    f'{"data-doc " if "doc" in attr else ""}aria-label="Ingrandisci: {html.escape(attr.get("didascalia", attr["alt"]), quote=True)}">{immagine}</button>')
    did = attr.get("didascalia")
    cap = f"<figcaption>{did}</figcaption>" if did else ""
    anim = attr.get("anim", "svela")
    stile = f' style="{attr["style"]}"' if "style" in attr else ""
    return f'<figure class="{classi}" data-anim="{anim}"{stile}>{immagine}{cap}</figure>'


def espandi(testo, base):
    def sostituisci_foto(m):
        attr = {}
        for a in re.finditer(r'([\w-]+)(?:="([^"]*)")?', m.group(1)):
            attr[a.group(1)] = a.group(2) if a.group(2) is not None else True
        return figura(attr, base)

    def parte(t):
        t = re.sub(r"<foto\s+(.*?)>\s*</foto>", sostituisci_foto, t, flags=re.S)
        t = re.sub(r'href="@([\w-]+)(#[\w-]+)?"', lambda m: f'href="{url_pagina(m.group(1), base)}{m.group(2) or ""}"', t)
        return t.replace("@/", base)

    # i commenti HTML (per esempio i modelli da copiare) restano come sono
    pezzi = re.split(r"(<!--.*?-->)", testo, flags=re.S)
    return "".join(p if p.startswith("<!--") else parte(p) for p in pezzi)


def menu(slug_attivo, base, classe):
    voci = []
    for p in PAGINE:
        if p.get("menu") is False:
            continue
        corrente = ' aria-current="page"' if p["slug"] == slug_attivo else ""
        if classe == "indice":
            num = f'<span class="indice-num">{p["num"] or "·"}</span>'
            voci.append(f'<li><a href="{url_pagina(p["slug"], base)}"{corrente}>{num}<span class="indice-voce">{p["voce"]}</span></a></li>')
        else:
            voci.append(f'<a href="{url_pagina(p["slug"], base)}"{corrente}>{p["voce"]}</a>')
    return "\n".join(voci)


def genera():
    testa, testata, piede = leggi("parti/testa.html"), leggi("parti/testata.html"), leggi("parti/piede.html")
    dati = leggi("parti/dati-strutturati.json")
    json.loads(dati)  # si ferma se il JSON non è valido
    for p in PAGINE:
        slug, base = p["slug"], base_di(p["slug"])
        canonico = URL_SITO if slug == "home" else f"{URL_SITO}{slug}/"
        corpo = espandi(leggi(f"pagine/{slug}.html"), base)
        sostituzioni = {
            "{{titolo}}": html.escape(p["titolo"]),
            "{{descrizione}}": html.escape(p["descrizione"], quote=True),
            "{{canonico}}": canonico,
            "{{og_immagine}}": f"{URL_SITO}assets/foto/{p['og']}.jpg",
            "{{base}}": base,
            "{{pagina}}": slug,
            "{{menu}}": menu(slug, base, "nav"),
            "{{indice}}": menu(slug, base, "indice"),
            "{{dati_strutturati}}": f'<script type="application/ld+json">\n{dati}</script>' if slug in ("home", "vieni-a-trovarci") else "",
        }
        pagina = testa + testata + corpo + piede
        # versione dei file condivisi: quando cambiano, i telefoni scaricano subito quelli nuovi
        for f in ("assets/fonts.css", "style.css", "assets/js/sito.js", "assets/js/stagioni.js"):
            pagina = pagina.replace(f'@/{f}"', f'@/{f}?v={versione(f)}"')
        for k, v in sostituzioni.items():
            pagina = pagina.replace(k, v)
        pagina = espandi(pagina, base)
        dest = RADICE / ("index.html" if slug == "home" else f"{slug}/index.html")
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(pagina, encoding="utf-8")
        print("scritta", dest.relative_to(RADICE))

    # sitemap per i motori di ricerca
    righe = [f"  <url><loc>{URL_SITO if p['slug'] == 'home' else URL_SITO + p['slug'] + '/'}</loc></url>" for p in PAGINE]
    (RADICE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(righe) + "\n</urlset>\n", encoding="utf-8")

    # WebP non più usati
    for f in WEBP.glob("*.webp"):
        if f.name not in GENERATI:
            f.unlink()
            print("tolto", f.relative_to(RADICE))


if __name__ == "__main__":
    genera()
