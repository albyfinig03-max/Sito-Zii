# La Cousinera · Dispensario Gastronomico

Sito di La Cousinera, il Dispensario Gastronomico di Alice Dal Col e Davide Cannella
in Piazza IV Novembre 1 ad Antignano (AT).

È un sito statico (HTML + CSS, senza build), pubblicato gratis con GitHub Pages dal branch `main`:
https://albyfinig03-max.github.io/Sito-Zii/

## Struttura

- `index.html`: tutta la pagina, con queste sezioni in ordine:
  1. apertura: "La felicità ha il profumo delle cose buone"
  2. Alice: "Le cose belle nascono dalla passione", con la sua foto al banco
  3. la filosofia: "La qualità non è un dettaglio. È una scelta quotidiana."
  4. la cucina: pasta fresca e gastronomia, formaggi, croissant al burro e il riquadro "La fisica della bontà"
  5. la frase sulla parete: «Ti amo e ti adoro come la salsa al pomodoro»
  6. gli abbinamenti "Le cose buone si incontrano": la torta di nocciole con lo Zabà di Alberto e i burri Fiandino
  7. il territorio, tra Monferrato, Langhe e Roero
  8. le occasioni speciali, cioè la sezione stagionale di Natale
  9. la rassegna stampa, con l'articolo di Renato Dutto
  10. "Dal nostro bancone": piccole storie di gusto, con il link a Facebook
  11. "Lasciati guidare dal profumo": contatti, orari e mappa
- `style.css`: lo stile (avorio e crema, verde oliva e salvia, marrone caldo, dettagli bordeaux)
- `assets/foto/`: le foto (JPG di al massimo 1400 px di lato; l'articolo è a risoluzione piena)
- `robots.txt` e `sitemap.xml`: servono ai motori di ricerca
- `.impeccable/config.json`: le eccezioni approvate del controllo di design automatico, ognuna con il suo motivo

## Sezione di Natale: accenderla e spegnerla

In `index.html` la sezione `<section id="occasioni" ...>` ha tre attributi:

- `data-dal="11-01"` e `data-al="01-06"`: il periodo in cui è visibile (mese-giorno, anche a cavallo d'anno)
- `data-attivo="si"`: scrivi `"no"` per nasconderla sempre

Fuori dal periodo spariscono da sole sia la sezione sia la voce "Natale" del menu.
Per un'altra stagione, per esempio Pasqua, basta cambiare testi, foto e date nella stessa sezione.

## Aggiungere una novità

Nella sezione `id="novita"` ("Dal nostro bancone") copia un blocco `<article class="post">` e cambia foto, titolo e testo.
Le novità di ogni giorno restano su Facebook. Nel sito non c'è il widget di Facebook, per non rallentare la pagina.

## Segnaposto ancora aperti

I dati non ancora confermati sono marcati con **[DA COMPLETARE]** ed evidenziati in giallo sul sito:
telefono, email, orari, ragione sociale e P. IVA.
Per trovarli tutti: `grep -n "DA COMPLETARE\|\[orario\]" index.html`

Regole del sito:
- non inventare menu, prezzi, orari, recapiti, servizi, ingredienti o provenienze dei prodotti;
- non attribuire certificazioni (DOP, IGP) senza conferma;
- non promettere disponibilità continue, perché la selezione cambia nel tempo;
- l'articolo di Renato Dutto si cita solo nella sezione "Parlano di noi".

## Come si lavora

Ogni modifica passa da una pull request: niente push diretti su `main`.
Quando la PR viene unita su `main`, GitHub Pages ripubblica il sito in un paio di minuti.

## Vedere il sito in locale

Basta aprire `index.html` nel browser, oppure lanciare `python3 -m http.server` e andare su http://localhost:8000
