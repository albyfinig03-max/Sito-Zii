# Sito della gastronomia di zia Alice

Sito statico (HTML + CSS, nessun build) della gastronomia di Alice ad Antignano (AT).
Pubblicato gratis con GitHub Pages dal branch `main`.

## Struttura

- `index.html`: tutte le sezioni (home, chi siamo, specialità, orari, contatti)
- `style.css`: stile
- `assets/`: favicon
- `assets/foto/`: le foto del negozio (JPG ridimensionati a 1400px)

## Segnaposto

I dati non ancora confermati sono marcati con **[DA COMPLETARE]** ed evidenziati in giallo sul sito.
Per trovarli tutti: `grep -n "DA COMPLETARE\|\[orario\]\|\[CAP\]" index.html`

## Come si lavora

Ogni modifica passa da una pull request numerata: niente push diretti su `main`.
Ogni PR viene unita su `main` e GitHub Pages ripubblica il sito in un paio di minuti.

## Vedere il sito in locale

Basta aprire `index.html` nel browser, oppure `python3 -m http.server` e andare su http://localhost:8000
