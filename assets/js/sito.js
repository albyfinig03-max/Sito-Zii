/* =====================================================================
   La Cousinera · comportamenti condivisi da tutte le pagine
   - menu del telefono (indice)
   - comparsa di foto, testi e disegni durante lo scorrimento
   - parallasse leggerissima sulle foto grandi
   - linea della sequenza del croissant
   - foto a schermo intero
   - banner dei cookie e mappa di Google (solo con il consenso)
   ===================================================================== */
(function () {
  "use strict";
  var fermo = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Anno nel piè di pagina ---------- */
  document.querySelectorAll(".anno").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Menu del telefono ---------- */
  var apri = document.querySelector(".menu-apri");
  var indice = document.getElementById("indice");
  if (apri && indice) {
    var chiudi = indice.querySelector(".indice-chiudi");
    var aperto = false;

    function mostra() {
      aperto = true;
      indice.hidden = false;
      document.body.classList.add("menu-aperto");
      apri.setAttribute("aria-expanded", "true");
      requestAnimationFrame(function () { requestAnimationFrame(function () { indice.classList.add("aperto"); }); });
      // il fuoco va sul foglio dell'indice: con la tastiera si prosegue con Tab
      setTimeout(function () { indice.querySelector(".indice-carta").focus(); }, 60);
    }
    function nascondi(rimettiFuoco) {
      if (!aperto) return;
      aperto = false;
      indice.classList.remove("aperto");
      document.body.classList.remove("menu-aperto");
      apri.setAttribute("aria-expanded", "false");
      setTimeout(function () { if (!aperto) indice.hidden = true; }, fermo ? 0 : 400);
      if (rimettiFuoco) apri.focus();
    }
    apri.addEventListener("click", mostra);
    chiudi.addEventListener("click", function () { nascondi(true); });
    indice.addEventListener("click", function (e) { if (e.target === indice) nascondi(true); });
    document.addEventListener("keydown", function (e) {
      if (!aperto) return;
      if (e.key === "Escape") { nascondi(true); return; }
      if (e.key === "Tab") {
        var focus = indice.querySelectorAll("a, button");
        var primo = focus[0], ultimo = focus[focus.length - 1];
        if (document.activeElement === indice.querySelector(".indice-carta")) { e.preventDefault(); (e.shiftKey ? ultimo : primo).focus(); }
        else if (e.shiftKey && document.activeElement === primo) { e.preventDefault(); ultimo.focus(); }
        else if (!e.shiftKey && document.activeElement === ultimo) { e.preventDefault(); primo.focus(); }
      }
    });
    // se lo schermo si allarga, il menu completo torna nella testata
    var largo = window.matchMedia("(min-width: 1081px)");
    var cambia = function (m) { if (m.matches) nascondi(false); };
    if (largo.addEventListener) largo.addEventListener("change", cambia); else if (largo.addListener) largo.addListener(cambia);
  }

  /* ---------- Comparse durante lo scorrimento ---------- */
  var daOsservare = document.querySelectorAll("[data-anim], .disegna, .passo, .fisica");
  if (!("IntersectionObserver" in window)) {
    daOsservare.forEach(function (el) { el.classList.add("visto"); });
  } else {
    var io = new IntersectionObserver(function (voci) {
      voci.forEach(function (v) {
        if (v.isIntersecting) { v.target.classList.add("visto"); io.unobserve(v.target); }
      });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.12 });
    daOsservare.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Parallasse e linea della sequenza ---------- */
  var parallasse = Array.prototype.slice.call(document.querySelectorAll("[data-parallax]"));
  var sequenze = Array.prototype.slice.call(document.querySelectorAll(".sequenza"));
  if (fermo) parallasse = [];   // con il movimento ridotto niente parallasse, ma la linea del croissant sì
  if (parallasse.length || sequenze.length) {
    var inAttesa = false;
    function aggiorna() {
      inAttesa = false;
      var h = window.innerHeight;
      parallasse.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > h + 100) return;
        var centro = (r.top + r.height / 2 - h / 2) / h;        // da -1 a 1 circa
        el.style.setProperty("--py", (centro * -28).toFixed(1) + "px");
      });
      sequenze.forEach(function (el) {
        var r = el.getBoundingClientRect();
        var p = (h * 0.62 - r.top) / r.height;
        el.style.setProperty("--progresso", Math.max(0, Math.min(1, p)).toFixed(3));
      });
    }
    function richiedi() { if (!inAttesa) { inAttesa = true; requestAnimationFrame(aggiorna); } }
    window.addEventListener("scroll", richiedi, { passive: true });
    window.addEventListener("resize", richiedi);
    aggiorna();
  }

  /* ---------- Cookie: la mappa di Google si carica solo con il consenso ----------
     La scelta resta salvata nel browser (localStorage, nessun cookie).
     Un "no" vale sei mesi, poi il banner ricompare. */
  var CHIAVE = "cousinera-cookie";
  var SEI_MESI = 182 * 24 * 3600 * 1000;
  var banner = document.getElementById("cookie");
  function leggiScelta() {
    try {
      var s = JSON.parse(localStorage.getItem(CHIAVE));
      if (s && (s.v === "si" || (s.v === "no" && Date.now() - s.t < SEI_MESI))) return s.v;
    } catch (e) {}
    return null;
  }
  function aggiornaMappe(scelta) {
    document.querySelectorAll(".mappa-riquadro").forEach(function (box) {
      var fr = box.querySelector("iframe[data-src]");
      if (!fr) return;
      if (scelta === "si") {
        if (fr.getAttribute("src") !== fr.dataset.src) fr.setAttribute("src", fr.dataset.src);
        box.classList.remove("in-attesa");
      } else {
        fr.removeAttribute("src");
        box.classList.add("in-attesa");
      }
    });
  }
  function scegli(v) {
    try { localStorage.setItem(CHIAVE, JSON.stringify({ v: v, t: Date.now() })); } catch (e) {}
    if (banner) banner.hidden = true;
    aggiornaMappe(v);
  }
  var scelta = leggiScelta();
  aggiornaMappe(scelta);
  if (banner && !scelta) banner.hidden = false;
  document.querySelectorAll("[data-cookie]").forEach(function (b) {
    b.addEventListener("click", function () { scegli(b.dataset.cookie); });
  });
  document.querySelectorAll("[data-cookie-scelta]").forEach(function (b) {
    b.addEventListener("click", function () {
      if (!banner) return;
      banner.hidden = false;
      banner.querySelector(".btn-pieno").focus();
    });
  });

  /* ---------- Foto a schermo intero ---------- */
  var lb = document.querySelector(".lightbox");
  if (lb && typeof lb.showModal === "function") {
    var lbImg = document.createElement("img");
    var lbCap = lb.querySelector(".lb-caption");
    lbCap.before(lbImg);
    document.querySelectorAll(".g-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var img = btn.querySelector("img");
        var box = btn.closest("figure");
        lbImg.src = btn.dataset.full || img.currentSrc || img.src;
        lbImg.alt = img.alt;
        var cap = box && box.querySelector("figcaption");
        lbCap.textContent = cap ? cap.textContent : "";
        lb.classList.toggle("lb-doc", btn.hasAttribute("data-doc"));
        lb.showModal();
      });
    });
    lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
  }
})();
