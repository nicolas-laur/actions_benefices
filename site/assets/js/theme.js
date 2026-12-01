/* Thème du site : entrées à ressort à l'apparition (une fois), parallaxe, récit épinglé et tracé doré de l'accueil.
   Sans dépendance ; sans JavaScript, tout reste visible. */
(function () {
  document.documentElement.classList.add('js');
  var calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // pages intérieures : les blocs encore sous l'écran au chargement entreront au défilement (ceux déjà visibles ne bougent pas : pas de clignotement)
  document.querySelectorAll('main .section > *, main .grille > *, main .lecture, main .tuiles > *').forEach(function (el) {
    if (el.closest('.mq-couverture, .mq-recit, .hero') || el.classList.contains('mq-anim') || el.closest('.mq-anim')) return;
    if (el.getBoundingClientRect().top < innerHeight * .92) return;
    var i = [].indexOf.call(el.parentNode.children, el); el.classList.add('mq-anim'); el.style.setProperty('--i', i % 6);
  });
  // 1. entrées : chaque élément s'anime une seule fois quand il arrive à l'écran
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('vu'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('.mq-anim, .mq-mot, .mq-pastille, .mq-note, .mq-trait').forEach(function (el) {
    if (!el.closest('.mq-cote')) io.observe(el);
  });
  // 2. récit épinglé : l'étape active suit le repère qui passe au milieu de l'écran
  var recit = document.querySelector('.mq-recit');
  if (recit) {
    var reperes = recit.querySelectorAll('.mq-repere');
    function etape(k) {
      recit.dataset.k = k;
      recit.querySelectorAll('[data-k]').forEach(function (el) { if (el !== recit && !el.classList.contains('mq-repere')) el.classList.toggle('actif', el.dataset.k === String(k)); });
    }
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) etape(e.target.dataset.k); });
    }, { rootMargin: '-50% 0px -50% 0px' });
    reperes.forEach(function (r) { io2.observe(r); });
  }
  // parallaxe : décalage proportionnel à la distance entre l'élément et le milieu de l'écran (moitié moins fort sur téléphone)
  var plans = [].slice.call(document.querySelectorAll('[data-vitesse]')), recitEl = document.querySelector('.mq-recit');
  if (!calme && (plans.length || recitEl)) {
    var attente = false;
    function parallaxe() {
      attente = false;
      var h = innerHeight, f = innerWidth < 860 ? .5 : 1;
      plans.forEach(function (el) {
        var r = el.getBoundingClientRect(), py = parseFloat(el.style.getPropertyValue('--py')) || 0;
        var centre = r.top - py + r.height / 2;            // position sans le décalage déjà appliqué
        if (centre < -h || centre > 2 * h) return;
        el.style.setProperty('--py', ((centre - h / 2) * -el.dataset.vitesse * f).toFixed(1) + 'px');
      });
      if (recitEl) {                                       // avancement du récit épinglé, de 0 à 1
        var rr = recitEl.getBoundingClientRect(), course = rr.height - h;
        recitEl.style.setProperty('--p', Math.min(1, Math.max(0, -rr.top / (course || 1))).toFixed(3));
      }
    }
    addEventListener('scroll', function () { if (!attente) { attente = true; requestAnimationFrame(parallaxe); } }, { passive: true });
    addEventListener('resize', parallaxe); parallaxe();
  }
  // 3. tracé doré : sa longueur dessinée suit la position de la zone dans l'écran
  var zone = document.querySelector('.mq-trace-zone'), trace = zone && zone.querySelector('.mq-trace');
  if (trace && !calme) {
    var demande = false;
    function maj() {
      demande = false;
      var r = zone.getBoundingClientRect(), h = innerHeight;
      var p = Math.min(1, Math.max(0, (h - r.top) / (h * .8 + r.height)));
      trace.style.setProperty('--avance', (1 - p).toFixed(3));
    }
    addEventListener('scroll', function () { if (!demande) { demande = true; requestAnimationFrame(maj); } }, { passive: true });
    maj();
  }
})();

// mode clair / sombre : réglage de l'appareil par défaut ; le bouton fixe un choix gardé dans le navigateur
(function () {
  var d = document.documentElement, bs = document.querySelectorAll('.bascule-theme, .menu-theme'), b = bs[0];
  function choisi() { try { return localStorage.getItem('theme'); } catch (e) { return null; } }
  function etiquette() { if (b) b.setAttribute('aria-label', d.dataset.theme === 'clair' ? 'Passer en mode sombre' : 'Passer en mode clair'); }
  etiquette();
  bs.forEach(function (x) { x.addEventListener('click', function () {
    d.dataset.theme = d.dataset.theme === 'clair' ? 'sombre' : 'clair';
    try { localStorage.setItem('theme', d.dataset.theme); } catch (e) {}
    etiquette(); document.dispatchEvent(new Event('theme'));
  }); });
  var m = matchMedia('(prefers-color-scheme: light)');
  (m.addEventListener ? m.addEventListener.bind(m, 'change') : m.addListener.bind(m))(function (e) {
    if (choisi()) return;                       // le visiteur a choisi : on ne suit plus l'appareil
    d.dataset.theme = e.matches ? 'clair' : 'sombre'; etiquette(); document.dispatchEvent(new Event('theme'));
  });
})();


// menu repliable (téléphone) : le bouton ☰ ouvre le panneau des rubriques ; Échap, un lien ou un clic hors du panneau le referme
(function () {
  var h = document.querySelector('.entete'), b = h && h.querySelector('.burger');
  if (!b) return;
  function ouvrir(o) {
    h.classList.toggle('ouvert', o); document.documentElement.classList.toggle('menu-ouvert', o);
    b.setAttribute('aria-expanded', o); b.setAttribute('aria-label', o ? 'Fermer le menu' : 'Ouvrir le menu');
  }
  b.addEventListener('click', function () { ouvrir(!h.classList.contains('ouvert')); });
  h.querySelectorAll('.menu a').forEach(function (a) { a.addEventListener('click', function () { ouvrir(false); }); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && h.classList.contains('ouvert')) { ouvrir(false); b.focus(); } });
  document.addEventListener('click', function (e) { if (h.classList.contains('ouvert') && !h.contains(e.target)) ouvrir(false); });
  matchMedia('(min-width: 861px)').addEventListener('change', function (m) { if (m.matches) ouvrir(false); });
})();

// téléphone : les pièces en parallaxe restent, mais réduites (60 %) et collées au bord le plus proche, à moitié hors cadre,
// pour laisser le texte libre (rien de décoratif sur un texte). Une décoration qui recouvre encore un titre, un paragraphe ou
// un bouton est masquée ; les pièces du récit épinglé, qui défilent de haut en bas, passent derrière les textes (z-index).
(function () {
  var deco = [].slice.call(document.querySelectorAll('.mq-flottant'));
  if (!deco.length) return;
  deco.forEach(function (d) { d.dataset.l0 = d.style.left; d.dataset.w0 = d.style.width; });
  function verifier() {
    var mobile = innerWidth <= 860;
    deco.forEach(function (d) {
      d.classList.remove('sur-texte'); d.style.left = d.dataset.l0; d.style.width = d.dataset.w0;
      if (!mobile || d.classList.contains('mq-etincelle') || !d.offsetParent) return;
      var w = Math.max(22, Math.round(parseFloat(d.dataset.w0) * .6)), pw = d.offsetParent.clientWidth;
      var gauche = parseFloat(d.dataset.l0) < 50, vis = Math.min(28, Math.max(12, w * .5));
      d.style.width = w + 'px'; d.style.left = (gauche ? vis - w : pw - vis) + 'px';
    });
    if (!mobile) return;
    // surface réellement couverte par les lettres (lignes de texte), pas la boîte entière du paragraphe ; boutons en entier
    var textes = [], rg = document.createRange();
    document.querySelectorAll('main h1, main h2, main h3, main p, main li, main .mq-note, main label').forEach(function (t) {
      rg.selectNodeContents(t); [].push.apply(textes, [].slice.call(rg.getClientRects()));
    });
    document.querySelectorAll('main .bouton').forEach(function (b) { textes.push(b.getBoundingClientRect()); });
    textes = textes.filter(function (r) { return r.width && r.height; });
    deco.forEach(function (d) {
      if (d.classList.contains('recit')) return;
      var r = d.getBoundingClientRect(), m = 40;   // marge verticale : la parallaxe déplace les pièces au défilement
      if (!r.width) return;
      var touche = textes.some(function (t) { return r.left < t.right && r.right > t.left && r.top - m < t.bottom && r.bottom + m > t.top; });
      if (touche || (d.classList.contains('mq-etincelle') && (r.right > innerWidth + 20 || r.left < -20))) d.classList.add('sur-texte');
    });
  }
  addEventListener('load', verifier);
  var l = innerWidth; addEventListener('resize', function () { if (innerWidth !== l) { l = innerWidth; verifier(); } });
})();

// fiches : bouton $ / € ; la fiche existe dans les deux devises (build.py), le choix est gardé pour toutes les fiches
(function () {
  var blocs = document.querySelectorAll('.dv-bloc');
  if (!blocs.length) return;
  var d = document.documentElement;
  function courante() { var x = d.dataset.dv; return x && document.querySelector('.dv-bloc[data-devise="' + x + '"]') ? x : document.querySelector('.dv-bloc.pub').dataset.devise; }
  function marquer() { var c = courante(); document.querySelectorAll('.choix-devise button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.d === c); }); }
  marquer();
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.choix-devise button'); if (!b) return;
    var y = b.getBoundingClientRect().top;
    d.dataset.dv = b.dataset.d; try { localStorage.setItem('devise', b.dataset.d); } catch (x) {}
    marquer();
    // garder le bouton sous le doigt : même position à l'écran dans le bloc qui apparaît
    var n = document.querySelector('.dv-bloc[data-devise="' + b.dataset.d + '"] .choix-devise button[data-d="' + b.dataset.d + '"]');
    if (n) scrollBy(0, n.getBoundingClientRect().top - y);
    document.dispatchEvent(new Event('devise'));
  });
})();

// calendrier des publications : filtres par type de rendez-vous et par valeurs ; les dates passées depuis la mise en ligne sont masquées
(function () {
  var tout = document.querySelector('.ev-tout'); if (!tout) return;
  var auj = new Date(); auj = auj.getFullYear() + '-' + String(auj.getMonth() + 1).padStart(2, '0') + '-' + String(auj.getDate()).padStart(2, '0');
  var f = 'tout', v = 'tout';
  function appliquer() {
    var n = 0;
    tout.querySelectorAll('.ev').forEach(function (e) {
      var ok = e.dataset.date >= auj && (f === 'tout' || e.dataset.type === f) && (v === 'tout' || e.dataset.fiche === '1');
      e.hidden = !ok; if (ok) n++;
    });
    tout.querySelectorAll('.ev-mois').forEach(function (m) { m.hidden = !m.querySelector('.ev:not([hidden])'); });
    var a = tout.querySelector('.ev-aucun'); if (a) a.hidden = n > 0;
  }
  document.querySelectorAll('.ev-filtres button').forEach(function (b) {
    b.addEventListener('click', function () {
      if (b.dataset.f) f = b.dataset.f; else v = b.dataset.v;
      b.parentNode.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      appliquer();
    });
  });
  appliquer();
})();
