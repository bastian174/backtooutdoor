/* OPTIMIST PREIN – Ablauf: orange Linie zeichnet sich beim Scrollen von Schritt 01 bis 04. */
(function () {
  'use strict';
  var sec = document.getElementById('ablauf'), steps = sec && sec.querySelector('.steps');
  if (!steps) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { steps.style.setProperty('--p', 1); return; }
  var ticking = false;
  function upd() {
    ticking = false;
    var r = steps.getBoundingClientRect(), vh = window.innerHeight;
    var p = (vh * 0.85 - r.top) / (vh * 0.55);
    steps.style.setProperty('--p', Math.max(0, Math.min(1, p)).toFixed(3));
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(upd); } }, { passive: true });
  window.addEventListener('resize', upd);
  upd();
})();
