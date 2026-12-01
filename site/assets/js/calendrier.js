// Calendrier des publications : vues jour, mois et année (en plus de la liste), dans l'esprit du calendrier du téléphone.
// Les rendez-vous viennent de build.py (JSON #ev-data) ; les filtres « type » et « nos fiches » s'appliquent à toutes les vues.
// Navigation : flèches, balayage gauche/droite sur téléphone, touches ← et →.
(function () {
  var zone = document.querySelector('.cal-vue'), src = document.getElementById('ev-data');
  if (!zone || !src) return;
  var EV = JSON.parse(src.textContent), R = (document.querySelector('script[src*="calendrier.js"]').getAttribute('src').split('assets/')[0]);
  var MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  var JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche'];
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function de(s) { var p = s.split('-'); return new Date(+p[0], p[1] - 1, +p[2]); }
  function jsem(d) { return (d.getDay() + 6) % 7; }                       // lundi = 0
  function maj(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var AUJ = iso(new Date()), vue = 'mois', cur = new Date(), sel = AUJ;
  try { var v = localStorage.getItem('cal-vue'); if (v) vue = v; } catch (e) {}
  // filtres de la page (boutons gérés par theme.js)
  function filtre() {
    var f = (document.querySelector('.ev-filtres button[data-f][aria-pressed="true"]') || {}).dataset || {};
    var v = (document.querySelector('.ev-filtres button[data-v][aria-pressed="true"]') || {}).dataset || {};
    return EV.filter(function (e) { return (!f.f || f.f === 'tout' || e.t === f.f) && (!v.v || v.v === 'tout' || e.f); });
  }
  function parJour(evs) { var m = {}; evs.forEach(function (e) { (m[e.d] = m[e.d] || []).push(e); }); return m; }
  function points(l) {
    if (!l) return '';
    var t = []; l.forEach(function (e) { if (t.indexOf(e.t) < 0) t.push(e.t); });
    return '<span class="cal-pts">' + t.map(function (x) { return '<i class="pt t-' + x + '"></i>'; }).join('') + '</span>';
  }
  function carte(e) {
    var lien = e.f ? '<a href="' + R + 'fiches/' + e.f + '/">Voir la fiche →</a>' : '<span class="gris">Fiche à venir</span>';
    return '<li class="cal-ev t-' + e.t + '"><div><p class="ev-nom">' + esc(e.n) + '</p><p class="ev-type t-' + e.ty + '">' + esc(e.l)
      + (e.e ? ' <span class="badge">Date estimée</span>' : '') + '</p>' + (e.x ? '<p class="ev-det gris">' + esc(e.x) + '</p>' : '') + '</div>' + lien + '</li>';
  }
  function journee(d, m) {
    var l = m[d] || [], t = de(d);
    var titre = '<h3 class="cal-jour-titre">' + maj(JOURS[jsem(t)]) + ' ' + t.getDate() + ' ' + MOIS[t.getMonth()] + (d === AUJ ? ' <span class="badge or">Aujourd\'hui</span>' : '') + '</h3>';
    if (l.length) return titre + '<ul class="cal-evs">' + l.map(carte).join('') + '</ul>';
    var suiv = Object.keys(m).sort().filter(function (x) { return x > d; })[0];
    return titre + '<div class="cal-vide"><img src="' + R + 'assets/img/site_longue_vue.webp" alt="" width="90" height="90"><p>Aucun rendez-vous ce jour-là.</p>'
      + (suiv ? '<button type="button" class="bouton" data-aller="' + suiv + '">Prochain rendez-vous : ' + de(suiv).getDate() + ' ' + MOIS[de(suiv).getMonth()] + ' →</button>' : '') + '</div>';
  }
  function tete(txt, aria) {
    return '<div class="cal-tete"><button type="button" class="cal-nav" data-pas="-1" aria-label="' + aria[0] + '">‹</button><h2>' + txt + '</h2>'
      + '<button type="button" class="cal-nav" data-pas="1" aria-label="' + aria[1] + '">›</button><button type="button" class="cal-auj" data-aller="' + AUJ + '">Aujourd\'hui</button></div>';
  }
  var ENTETE = '<div class="cal-sem">' + JOURS.map(function (j) { return '<span>' + j.charAt(0).toUpperCase() + '</span>'; }).join('') + '</div>';
  function mois(m) {
    var a = cur.getFullYear(), mo = cur.getMonth(), p = new Date(a, mo, 1), n = new Date(a, mo + 1, 0).getDate(), h = '';
    for (var k = 0; k < jsem(p); k++) h += '<span class="cal-case vide"></span>';
    for (var j = 1; j <= n; j++) {
      var d = iso(new Date(a, mo, j)), l = m[d], we = jsem(new Date(a, mo, j)) > 4;
      var noms = l ? '<span class="cal-noms">' + l.slice(0, 2).map(function (e) { return '<em class="t-' + e.t + '">' + esc(e.n) + '</em>'; }).join('') + (l.length > 2 ? '<em class="plus">+' + (l.length - 2) + '</em>' : '') + '</span>' : '';
      h += '<button type="button" class="cal-case' + (d === AUJ ? ' auj' : '') + (d === sel ? ' sel' : '') + (we ? ' we' : '') + (d < AUJ ? ' passe' : '') + '" data-jour="' + d + '"'
        + ' aria-label="' + j + ' ' + MOIS[mo] + (l ? ', ' + l.length + ' rendez-vous' : '') + '"><b>' + j + '</b>' + points(l) + noms + '</button>';
    }
    return tete(maj(MOIS[mo]) + ' ' + a, ['Mois précédent', 'Mois suivant']) + ENTETE + '<div class="cal-grille">' + h + '</div>'
      + '<div class="cal-detail">' + journee(sel.slice(0, 7) === iso(p).slice(0, 7) ? sel : iso(p), m) + '</div>';
  }
  function annee(m) {
    var a = cur.getFullYear(), h = '';
    for (var mo = 0; mo < 12; mo++) {
      var p = new Date(a, mo, 1), n = new Date(a, mo + 1, 0).getDate(), c = '', nb = 0;
      for (var k = 0; k < jsem(p); k++) c += '<span></span>';
      for (var j = 1; j <= n; j++) {
        var d = iso(new Date(a, mo, j)), l = m[d]; if (l) nb += l.length;
        c += '<span class="' + (d === AUJ ? 'auj ' : '') + (l ? 'a-ev t-' + l[0].t : '') + '">' + j + '</span>';
      }
      h += '<button type="button" class="cal-mini" data-mois="' + mo + '" aria-label="' + MOIS[mo] + ' ' + a + ', ' + nb + ' rendez-vous"><h3>' + maj(MOIS[mo]) + (nb ? ' <small>' + nb + '</small>' : '') + '</h3><div>' + c + '</div></button>';
    }
    return tete(String(a), ['Année précédente', 'Année suivante']) + '<div class="cal-annee">' + h + '</div>';
  }
  function jour(m) {
    var s = de(sel), lun = new Date(s), bande = ''; lun.setDate(s.getDate() - jsem(s));
    for (var k = 0; k < 7; k++) {
      var x = new Date(lun); x.setDate(lun.getDate() + k); var d = iso(x);
      bande += '<button type="button" class="cal-j' + (d === sel ? ' sel' : '') + (d === AUJ ? ' auj' : '') + '" data-jour="' + d + '"><span>' + JOURS[k].charAt(0).toUpperCase() + '</span><b>' + x.getDate() + '</b>' + points(m[d]) + '</button>';
    }
    return tete(maj(MOIS[s.getMonth()]) + ' ' + s.getFullYear(), ['Jour précédent', 'Jour suivant']) + '<div class="cal-bande">' + bande + '</div><div class="cal-detail">' + journee(sel, m) + '</div>';
  }
  function rendre() {
    document.querySelectorAll('.cal-vues button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.vue === vue); });
    var liste = vue === 'liste';
    zone.hidden = liste; var l = document.querySelector('.ev-tout'); if (l) l.hidden = !liste;
    if (liste) return;
    var m = parJour(filtre());
    zone.innerHTML = vue === 'mois' ? mois(m) : vue === 'annee' ? annee(m) : jour(m);
    zone.className = 'cal-vue v-' + vue;
  }
  function pas(n) {
    if (vue === 'mois') { cur = new Date(cur.getFullYear(), cur.getMonth() + n, 1); }
    else if (vue === 'annee') { cur = new Date(cur.getFullYear() + n, 0, 1); }
    else { var s = de(sel); s.setDate(s.getDate() + n); sel = iso(s); cur = s; }
    rendre();
  }
  zone.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.dataset.pas) pas(+b.dataset.pas);
    else if (b.dataset.aller) { sel = b.dataset.aller; cur = de(sel); if (vue === 'annee') vue = 'jour'; rendre(); }
    else if (b.dataset.jour) {
      sel = b.dataset.jour; cur = de(sel);
      if (vue === 'mois') { rendre(); var d = zone.querySelector('.cal-detail'); if (d && innerWidth < 760) d.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
      else rendre();
    }
    else if (b.dataset.mois != null) { cur = new Date(cur.getFullYear(), +b.dataset.mois, 1); vue = 'mois'; rendre(); }
  });
  document.querySelectorAll('.cal-vues button').forEach(function (b) {
    b.addEventListener('click', function () { vue = b.dataset.vue; try { localStorage.setItem('cal-vue', vue); } catch (e) {} if (vue !== 'liste') cur = de(sel); rendre(); });
  });
  document.querySelectorAll('.ev-filtres button').forEach(function (b) { b.addEventListener('click', function () { setTimeout(rendre, 0); }); });
  // balayage sur téléphone
  var x0 = null, y0 = null;
  zone.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  zone.addEventListener('touchend', function (e) {
    if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) pas(dx < 0 ? 1 : -1);
  }, { passive: true });
  addEventListener('keydown', function (e) {
    if (zone.hidden || /input|textarea|select/i.test((e.target.tagName || ''))) return;
    if (e.key === 'ArrowLeft') pas(-1); else if (e.key === 'ArrowRight') pas(1);
  });
  rendre();
})();
