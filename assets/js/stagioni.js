/* =====================================================================
   Feste e stagioni di La Cousinera: TUTTO SI CAMBIA DA QUI.

   Ogni festa ha:
     attiva : true per mostrarla, false per nasconderla anche nel suo periodo
     dal, al: periodo in cui compare, nel formato "mese-giorno" (anche a cavallo d'anno)
     tema   : nome del tema grafico (colori in style.css, sezione 6 "Stagioni")

   Nelle pagine, un blocco con data-festa="natale" compare solo quando Natale è attivo.
   Il blocco con data-festa-nessuna compare quando nessuna festa è attiva.
   Per aggiungere Pasqua: togli il commento qui sotto, aggiorna le date dell'anno,
   e copia il modello di blocco che trovi in _sorgente/pagine/festivita.html.
   ===================================================================== */
window.STAGIONI = {
  natale: { attiva: true, dal: "11-01", al: "01-06", tema: "natale" },
  // pasqua: { attiva: false, dal: "03-20", al: "04-06", tema: "pasqua" },
};

(function () {
  var oggi = new Date();
  var adesso = (oggi.getMonth() + 1) * 100 + oggi.getDate();
  function numero(s) { var p = s.split("-"); return +p[0] * 100 + +p[1]; }

  var attive = [], spente = [];
  Object.keys(window.STAGIONI).forEach(function (nome) {
    var f = window.STAGIONI[nome], a = numero(f.dal), b = numero(f.al);
    var nelPeriodo = a <= b ? (adesso >= a && adesso <= b) : (adesso >= a || adesso <= b);
    (f.attiva && nelPeriodo ? attive : spente).push(nome);
  });
  window.FESTE_ATTIVE = attive;

  var html = document.documentElement;
  if (attive.length) html.setAttribute("data-stagione", window.STAGIONI[attive[0]].tema);

  // Nasconde subito (prima che la pagina compaia) i blocchi delle feste non attive
  var regole = spente.map(function (n) { return '[data-festa~="' + n + '"]'; });
  if (attive.length) regole.push("[data-festa-nessuna]");
  if (regole.length) {
    var stile = document.createElement("style");
    stile.textContent = regole.join(",") + "{display:none!important}";
    document.head.appendChild(stile);
  }
})();
