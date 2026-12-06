# La Cousinera · Dispensario Gastronomico

Sito di La Cousinera, il Dispensario Gastronomico di Alice Dal Col e Davide Cannella
in Piazza IV Novembre 1 ad Antignano (AT).

È un sito statico (HTML, CSS e un po' di JavaScript, senza framework), pubblicato gratis
con GitHub Pages dal branch `main`: https://albyfinig03-max.github.io/Sito-Zii/

## Le pagine

| Indirizzo | Pagina | Cosa contiene |
|---|---|---|
| `/` | Home | la copertina "La felicità ha il profumo delle cose buone", l'indice del sito, il bancone, un assaggio del diario |
| `/chi-siamo/` | Chi siamo | la lettera "Piacere, sono Alice!", il passaggio dedicato a Davide, la frase sulla parete |
| `/gastronomia/` | La gastronomia | pasta fresca, piatti di gastronomia, formaggi, prodotti del territorio, dolci, specialità artigianali |
| `/meraviglie-di-gusto/` | Meraviglie di gusto | il diario: 01 i croissant (con la sequenza e "La fisica della bontà"), 02 il Burro 1889 Fiandino, 03 torta di nocciole e Zabà di Alberto Marchetti |
| `/festivita/` | Festività | "Ogni festa ha il suo sapore" e le proposte della festa attiva (ora Natale) |
| `/parlano-di-noi/` | Parlano di noi | l'articolo di Renato Dutto |
| `/vieni-a-trovarci/` | Vieni a trovarci | indirizzo, contatti, orari, mappa, le colline intorno ad Antignano, l'invito finale |

Ogni pagina finisce con un "percorso": un invito, con foto, verso un altro capitolo.

## Come sono fatte (importante)

Le pagine pubblicate (`index.html` e le cartelle `chi-siamo/`, `gastronomia/`, …) **sono generate**:
non vanno modificate a mano. Si modificano i sorgenti e poi si lancia il generatore.

- `_sorgente/parti/`: le parti comuni a tutte le pagine
  - `testa.html`: metadati, caratteri, stile e script
  - `testata.html`: le illustrazioni a tratto (rametto, salvia, spiga, nocciola, mattarello, abete), l'intestazione con il menu e l'indice per il telefono
  - `piede.html`: il piè di pagina e il visualizzatore delle foto
  - `dati-strutturati.json`: i dati per Google (nome, indirizzo, fondatori…)
- `_sorgente/pagine/`: il contenuto di ogni pagina
- `genera.py`: unisce tutto, crea le versioni WebP delle foto e aggiorna `sitemap.xml`.
  Titoli e descrizioni di ogni pagina (per Google e per le anteprime) sono all'inizio di questo file.

Dopo ogni modifica:

```
python3 genera.py
```

(serve Python 3 con Pillow: `pip3 install pillow`).
La cartella `_sorgente/` è raggiungibile online (il file `.nojekyll` fa pubblicare tutto così com'è),
ma nessuna pagina la collega e il repository è comunque pubblico: non metterci nulla di riservato.

Nei sorgenti si possono usare tre scorciatoie:

- `@/assets/...`: un file del sito, qualunque sia la pagina
- `href="@gastronomia"` (o `href="@meraviglie-di-gusto#incontri"`): il collegamento a un'altra pagina
- `<foto nome="bancone" alt="..." didascalia="..." zoom></foto>`: una foto con WebP, dimensioni e caricamento lento.
  Opzioni: `zoom` (si ingrandisce al tocco), `parallax` (si muove appena allo scorrimento),
  `anim="svela"`, `"lato"`, `"cornice"` o `"sfuma"` (come compare), `class="passe"` (cornice bianca),
  `full="altra-foto"` (la foto da mostrare ingrandita), `eager` (per la foto principale in alto).

## Le feste: accenderle e spegnerle

Tutto si decide in **`assets/js/stagioni.js`**:

```js
window.STAGIONI = {
  natale: { attiva: true, dal: "11-01", al: "01-06", tema: "natale" },
  // pasqua: { attiva: false, dal: "03-20", al: "04-06", tema: "pasqua" },
};
```

- `attiva: false` nasconde la festa anche nel suo periodo; `dal` e `al` sono mese-giorno, anche a cavallo d'anno.
- Ogni blocco con `data-festa="natale"` compare solo quando Natale è attivo:
  la sezione nella pagina Festività e l'avviso verde in home.
- Quando nessuna festa è attiva, la pagina Festività mostra un messaggio d'attesa con il link a Facebook.
- I colori della festa sono nella sezione 6 "Stagioni" di `style.css` (per Natale: verde abete, bordeaux, riflessi caldi).
- Per aggiungere Pasqua: togli il commento in `stagioni.js` (con le date dell'anno), copia il modello
  che trovi in `_sorgente/pagine/festivita.html` e scrivi solo proposte confermate.

## Aggiungere una pagina al diario "Meraviglie di gusto"

In `_sorgente/pagine/meraviglie-di-gusto.html` c'è un modello commentato: copialo prima del commento
"fine del diario", cambia numero, rubrica, titolo, testo e foto, poi lancia `python3 genera.py`.

## Immagini

- Le foto originali sono in `assets/foto/` (JPG, al massimo 1400 px di lato; l'articolo è a risoluzione piena).
- Le versioni WebP in `assets/foto/webp/` le crea `genera.py` (640 e 1100 px), e toglie quelle non più usate.
- Per una foto nuova: mettila in `assets/foto/` come JPG e usala con `<foto nome="...">`.
- Usare solo foto vere della bottega, dei prodotti e delle persone. Le illustrazioni sono disegni a tratto, riconoscibili come tali.

## Animazioni

Sono in `style.css` (sezione 4) e in `assets/js/sito.js`: comparse delle foto con maschere, disegni che si tracciano,
la spiga che ondeggia, la linea della sequenza del croissant, una parallasse leggerissima,
la transizione tra le pagine (View Transition API, dove il browser la supporta).
Chi ha attivato "riduci movimento" nel telefono o nel computer vede tutto subito, senza animazioni.
Senza JavaScript i contenuti restano tutti visibili.

## Segnaposto ancora aperti

Non ci sono più segnaposto aperti. Se in futuro manca un dato, si scrive **[DA COMPLETARE]**
con la classe `placeholder` o `placeholder-small`: sul sito compare evidenziato in giallo.
Il negozio non ha un numero di telefono: i contatti sono l'email e Facebook.
Orari, email e indirizzo (con CAP 14010) sono in `_sorgente/pagine/vieni-a-trovarci.html`;
per Google vanno aggiornati anche in `_sorgente/parti/dati-strutturati.json`.
Per trovarli: `grep -rn "DA COMPLETARE" _sorgente`

Regole del sito:
- il sito parla in prima persona, come se scrivessero Alice e Davide ("Ci piace raccontarvi", "Scegliamo con cura");
- non inventare menu, prezzi, orari, recapiti, servizi, ingredienti o provenienze dei prodotti;
- non attribuire certificazioni (DOP, IGP) senza conferma;
- non promettere disponibilità continue, perché la selezione cambia nel tempo;
- l'articolo di Renato Dutto si cita solo nella pagina "Parlano di noi".

## Quando arriverà il dominio

Il sito oggi è su `https://albyfinig03-max.github.io/Sito-Zii/`. Con un dominio proprio (per esempio `lacousinera.it`):

1. Su GitHub: **Settings → Pages → Custom domain**, scrivi il dominio e salva (GitHub crea il file `CNAME`).
2. Dal fornitore del dominio, nei DNS:
   - per il dominio senza www: quattro record **A** verso `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`;
   - per `www`: un record **CNAME** verso `albyfinig03-max.github.io`.
3. Quando GitHub conferma il dominio, spunta **Enforce HTTPS**.
4. Aggiorna l'indirizzo del sito in tre posti e lancia `python3 genera.py`:
   `URL_SITO` in `genera.py`, gli indirizzi in `_sorgente/parti/dati-strutturati.json` e la riga `Sitemap` in `robots.txt`.

I collegamenti interni sono relativi: le pagine funzionano senza altre modifiche.

## Registro delle modifiche

L'elenco di tutte le modifiche, con le PR, è in `CHANGELOG.md`.

## Come si lavora

Ogni modifica passa da una pull request: niente push diretti su `main`.
Quando la PR viene unita su `main`, GitHub Pages ripubblica il sito in un paio di minuti.

## Vedere il sito in locale

Lancia `python3 -m http.server` nella cartella del progetto e vai su http://localhost:8000
(aprendo direttamente i file dal disco i collegamenti tra le pagine portano alle cartelle, non alle pagine).
