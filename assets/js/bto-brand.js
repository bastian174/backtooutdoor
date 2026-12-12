/* Back to Outdoor – Markenelement Höhenlinien + Scroll-Momente (GSAP 3.12.5, lokal).
   Bei „Bewegung reduzieren“: Punkt steht, keine Scroll-Effekte. */
(function () {
  'use strict';
  var rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Punkt wandert auf der obersten Höhenlinie (wie im Reel-Stil „Höhenlinien“)
  [].forEach.call(document.querySelectorAll('svg.hl-live'), function (svg) {
    var p = svg.querySelector('path.hl-track'), dot = svg.querySelector('.hl-dot');
    if (!p || !dot || !p.getTotalLength) return;
    var L = p.getTotalLength();
    function place(t) { var pt = p.getPointAtLength(L * t); dot.setAttribute('cx', pt.x); dot.setAttribute('cy', pt.y); }
    if (rm) { place(0.62); return; }
    var t0 = null, dur = 18000, vis = true;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) { vis = e[0].isIntersecting; }).observe(svg);
    }
    function loop(ts) {
      if (t0 === null) t0 = ts;
      if (vis) place(((ts - t0) % dur) / dur);
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);
  });

  if (rm || !window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  var scrub = { scrub: true, start: 'top top', end: 'bottom top' };

  // Startseite: „Die Kamera fährt zurück“ – Video wird zur Karte mit runden Ecken
  var hero = document.querySelector('section.hero#home');
  if (hero) {
    var layers = hero.querySelectorAll('.hero-video-bg, .hero-video-overlay, .hl-hero');
    gsap.fromTo(layers, { clipPath: 'inset(0% 0% 0% 0% round 0px)' },
      { clipPath: 'inset(6% 4% 6% 4% round 28px)', ease: 'none', scrollTrigger: Object.assign({ trigger: hero }, scrub) });
    gsap.to(hero.querySelector('.hero-video-bg'), { scale: 1.08, ease: 'none', scrollTrigger: Object.assign({ trigger: hero }, scrub) });
    gsap.to(hero.querySelector('.wrap'), { yPercent: -10, ease: 'none', scrollTrigger: Object.assign({ trigger: hero }, scrub) });
  }

  // Shop: Tiefe – Berge langsamer als der Titel
  var sh = document.querySelector('.shop-page-hero');
  if (sh) {
    gsap.to(sh.querySelector('.hero-video-bg'), { yPercent: 16, ease: 'none', scrollTrigger: Object.assign({ trigger: sh }, scrub) });
    gsap.to(sh.querySelector('.hl-hero'), { yPercent: 8, ease: 'none', scrollTrigger: Object.assign({ trigger: sh }, scrub) });
    gsap.to(sh.querySelector('h1'), { yPercent: -35, ease: 'none', scrollTrigger: Object.assign({ trigger: sh }, scrub) });
  }
})();
