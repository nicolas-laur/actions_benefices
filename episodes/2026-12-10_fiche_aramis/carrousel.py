"""Fiche entreprise n°12 : « Que vaut Aramis Group ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-12-08_fiche_airliquide/carrousel.py (rentabilité négative et diapo sans dividende reprises d'Alstom). Chiffres et formules : sources.md.
Pas de logo Aramis disponible depuis l'atelier : le nom est écrit en texte (mot-symbole maison), à remplacer si Nicolas fournit le logo.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "15/12"                    # date de clôture retenue
P = 2.850                         # clôture ARAMI (€), Euronext Paris (Zonebourse, 15/12 17 h 55)
P_DEBUT = 4.63                    # clôture du 31/12/2025, déduite de la variation depuis le 1er janvier (Zonebourse : −38,44 % à 2,850 € le 15/12)
P_IPO = 23.0                      # prix d'introduction, 18/06/2021 (Euronext)
NA = 82.85                        # actions (M) : capital de 1 657 k€ au nominal de 0,02 €
R = 1.0754                        # taux BCE du 14/12/2026 (dernier publié à la clôture du 15/12) : 1 € = 1,0754 $
CAP = NA*P                        # capitalisation (M€)
def mn(x, d=1): return fmt(x, d)+NB+'M€'
def md(x, d=1): return fmt(x, d)+NB+'Md€'

def rangee(c, y, items, h=90, x0=40, x1=1040, gap=16):
    """rangée de tuiles de même largeur, alignée sur les bords des cartes principales (40 → 1040), au-dessus de y = 1000 (retour du 21/11)"""
    n = len(items); w = (x1-x0-gap*(n-1))/n; assert y+h <= 1000, (y, h)
    for j, it in enumerate(items): tuile(c, x0+j*(w+gap), y, w, *it, h=h)
def src(c, s_, y): text(c, s_, 40, y, 'sb', 19, CL_GREY, 'l')
CX = 950                                                                    # bord droit du contenu sous y = 1000 (icônes des applis)

def pied(cv, c, lect, pose, bul, y_libre):
    """bas de diapo : Mister Coin en bas à gauche, encadré de lecture (carte blanche simple) à sa droite, bulle au-dessus de lui"""
    k0 = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); n = len(wrap(k0, lect, 'sb', 26, CX-300-90))
    h = int(n*26*1.36+44); y = 1488-h; lecture_claire(c, lect, 300, y, CX-300, 26, filet=None)
    ch = int(max(210, min(300, 1492-max(y_libre, y-40)-70)))
    bb = coin(cv, pose, 150, 1492, ch)
    if bul: bulle(c, bul, 150, bb[1]-46, (150, bb[1]+10), 27)
def bulle(c, s_, x, y, tip, size=27):
    """bulle bleu marine au-dessus de Mister Coin ; '|' = deux lignes"""
    L = s_.split('|'); w = max(tw(c, l, 'xb', size) for l in L)+50; lh = size*1.22; h = size*2.0+lh*(len(L)-1); x = max(20+w/2, x); y = y-lh*(len(L)-1)/2
    c.move_to(x-16, y+h/2-2); c.line_to(tip[0], tip[1]); c.line_to(x+16, y+h/2-2); c.close_path(); col(c, CL_NAVY); c.fill()
    rr(c, x-w/2, y-h/2, w, h, min(h/2, size)); col(c, CL_NAVY); c.fill()
    for j, l in enumerate(L): text(c, l, x, y+(j-(len(L)-1)/2)*lh, 'xb', size, WHITE, 'c')

def nom_aramis(c, x, cy, size, colr=CL_NAVY, al='l'):
    """mot-symbole « aramis group » écrit en texte, faute de logo officiel"""
    w1 = tw(c, "aramis", 'k', size); w2 = tw(c, " group", 'sb', size*.62); w = w1+w2
    x0 = {'l': x, 'c': x-w/2, 'r': x-w}[al]
    text(c, "aramis", x0, cy, 'k', size, colr, 'l'); text(c, " group", x0+w1, cy+size*.06, 'sb', size*.62, CL_GOLD, 'l'); return w

# ---------- 1. couverture ----------
def s_cover(cv, c):
    picto(cv, 'car-side', 540, 330, 130, CL_NAVY)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "ARAMIS GROUP ?", 540, 600, 'k', 104, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "N°1 européen de l'occasion en ligne", 540, 772, 'k', 40, CL_INK, 'c')
    text(c, fmt((P/P_DEBUT-1)*100, 0).replace('-', '−')+NB+"% depuis janvier", 540, 846, 'k', 46, CL_RED, 'c')
    text(c, "Et "+fmt((P/P_IPO-1)*100, 0).replace('-', '−')+NB+"% depuis son entrée en bourse à 23 € (2021).", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('trending-up', 'Croissance'), ('cash-multiple', 'Rentabilité'), ('bank', 'Dividende'), ('account-group-outline', 'Rivaux')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|le capot !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
ACT = [("Voitures reconditionnées", 65.8, CL_TEAL), ("Voitures pré-immatriculées", 22.8, CL_NAVY), ("Ventes aux pros", 6.0, '4F79A8'), ("Services", 5.4, 'BDBDBD')]
PAYS = [("France", 47.9, CL_TEAL), ("Royaume-Uni", 17.6, CL_NAVY), ("Espagne", 14.1, '4F79A8'), ("Belgique", 12.1, 'BDBDBD')]
def barres_pct(c, rows, x, y, w, pas=74):
    for j, (lab, p, colr) in enumerate(rows):
        yy = y+j*pas; text(c, lab, x, yy, 'xb', 22, CL_INK, 'l'); text(c, fmt(p)+NB+'%', x+w, yy, 'k', 22, colr, 'r')
        rr(c, x, yy+18, w, 12, 6); col(c, 'EEEBE4'); c.fill(); rr(c, x, yy+18, max(w*p/100, 10), 12, 6); col(c, colr); c.fill()
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Exercice d'octobre 2025 à septembre 2026 (2,25 Md€ de ventes)")
    carte(c, 40, 350, 1000, 200)
    nom_aramis(c, 80, 440, 62)
    for j, l in enumerate(["Français, il rachète, remet en état", "et vend en ligne des voitures", "d'occasion, dans 6 pays d'Europe."]):
        text(c, l, 440, 400+j*50, 'sb', 27, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "PAR ACTIVITÉ", ['ok'], 80, 608); barres_pct(c, ACT, 80, 652, 420, 56)
    famille(c, "PAR PAYS", ['ok'], 580, 608); barres_pct(c, PAYS, 580, 652, 420, 56)
    text(c, "Puis Autriche (6,6 %) et Italie (1,7 %).", 580, 862, 'sb', 19, CL_GREY, 'l')
    rangee(c, 905, [('neutre', "Cotée à", "Paris", "éligible PEA"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"M€"), ('ko', "Cours ("+JOUR+")", fmt(P, 3)+NB+"€", "4,63 € fin 2025")])
    src(c, "Source : Aramis Group, résultats annuels 2026 (25/11/2026) ; cours ARAMI (Euronext Paris).", 1030)
    pied(cv, c, "Deux tiers des ventes viennent des voitures reconditionnées dans ses ateliers. "
         "Le constructeur Stellantis (Peugeot, Fiat, Jeep…) détient 60,5 % du capital.", 'loupe', "Un garage|géant", 1060)

# ---------- 3. croissance : CA par exercice ----------
CA = [1.769, 1.945, 2.238, 2.380, 2.250]
EX = ["21/22", "22/23", "23/24", "24/25", "25/26"]
def s_croissance(cv, c):
    titre_clair(c, "LA", "CROISSANCE", "Chiffre d'affaires par exercice (clos fin septembre), en Md€")
    carte(c, 40, 345, 1000, 545)
    base = 770
    graphique(c, EX, CA, 80, 1000, base, 470, couleur=CL_LIME, bw=120, fmt_b=lambda v: fmt(v, 2))
    gr = [None]+[t/p-1 for p, t in zip(CA, CA[1:])]; step = 920/5
    for i, gg in enumerate(gr):
        cx = 80+step*(i+.5)
        text(c, '–' if gg is None else ('+' if gg > 0 else '−')+fmt(abs(gg)*100, 0)+NB+'%', cx, base+62, 'xb', 21, CL_GREY if gg is None else (CL_GREEN if gg > 0 else CL_RED), 'c')
    text(c, "en petit : variation sur un an", 80, 868, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ok', "Sur 4 ans", "+6,2" + NB + "%/an", ""), ('ko', "Voitures (particuliers)", "114" + NB + "074", "−4,2 %"), ('ok', "Juillet-sept. 2026", "+0,6" + NB + "%", "voitures")])
    src(c, "Source : Aramis Group, résultats annuels ; ABC Bourse (exercices 2021/22 à 2023/24).", 1030)
    pied(cv, c, "Après trois ans de hausse, les ventes reculent de 5 % : moins de voitures neuves pré-immatriculées "
         "(guerre au Moyen-Orient, selon le groupe) et réorganisations au Royaume-Uni et en Autriche.", 'court', "Coup de|frein", 1060)

# ---------- 4. d'où vient l'argent (flux de l'exercice) ----------
def s_flux(cv, c):
    nom_aramis(c, 540, 214, 56, al='c')
    text(c, "EXERCICE 2025/26", 540, 285, 'k', 50, CL_NAVY, 'c')
    text(c, "D'où vient l'argent, où il va", 540, 338, 'xb', 30, CL_INK, 'c')
    text(c, "Octobre 2025 à septembre 2026, en millions d'euros", 540, 376, 'sb', 22, CL_GREY, 'c')
    k = 0.25; X = [240, 440, 625, 810]
    v = dict(fr=1078.3, uk=395.5, es=317.1, be=271.2, at=149.4, it=38.5, ca=2250.0, mb=264.3, cr=1985.7, ex=8.5, ch=255.8)
    L = etiquette; f = lambda x: fmt(x, 0) if x >= 100 else fmt(x, 1); p = lambda x: '('+f(x)+')'
    N = {
     'fr': dict(x=X[0], y=450, v=v['fr'], c=CL_TEAL, rib=CL_TEAL_R, side='l', lab=L('France', f(v['fr']), ['48 %'], CL_TEAL)),
     'uk': dict(x=X[0], y=755, v=v['uk'], c=CL_NAVY, rib='B9C6D6', side='l', lab=L('Royaume-Uni', f(v['uk']), [], CL_NAVY, 23)),
     'es': dict(x=X[0], y=880, v=v['es'], c='4F79A8', rib='C3D0E2', side='l', lab=L('Espagne', f(v['es']), [], '4F79A8', 23)),
     'be': dict(x=X[0], y=985, v=v['be'], c='6E8FB5', rib='D3DDEA', side='l', lab=L('Belgique', f(v['be']), [], '6E8FB5', 23)),
     'at': dict(x=X[0], y=1080, v=v['at'], c='8C8C8C', rib='DDDDDD', side='l', lab=L('Autriche', f(v['at']), [], CL_GREY, 21)),
     'it': dict(x=X[0], y=1155, v=v['it'], c='ABABAB', rib='E6E6E6', side='l', lab=L('Italie', f(v['it']), [], CL_GREY, 21)),
     'ca': dict(x=X[1], y=600, v=v['ca'], c=CL_INK, rib=CL_LIME_R, side='t', lab=L("Chiffre|d'affaires", fmt(v['ca'], 0), ['−5,4 % sur un an'], CL_INK)),
     'mb': dict(x=X[2], y=540, v=v['mb'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L('Marge|brute', f(v['mb']), ['12 % des ventes'], CL_GREEN)),
     'cr': dict(x=X[2], y=640, v=v['cr'], c=CL_RED, rib=CL_RED_R, side='r', lab=L("Prix des|voitures,|remise|en état", p(v['cr']), [], CL_RED, 23)),
     'ex': dict(x=X[3], y=470, v=v['ex'], c=CL_GREEN, rib=CL_GREEN_R, side='r', lab=L("Résultat|opérationnel", f(v['ex']), ['0,4 % des ventes'], CL_GREEN, 23)),
     'ch': dict(x=X[3], y=560, v=v['ch'], c=CL_RED, rib=CL_RED_R, side='r', lab=L('Frais de|structure', p(v['ch']), ['salaires, publicité,', 'sites, amortissements'], CL_RED, 23)),
    }
    links = [('fr', 'ca', v['fr'], CL_TEAL_R), ('uk', 'ca', v['uk'], 'B9C6D6'), ('es', 'ca', v['es'], 'C3D0E2'), ('be', 'ca', v['be'], 'D3DDEA'),
             ('at', 'ca', v['at'], 'DDDDDD'), ('it', 'ca', v['it'], 'E6E6E6'),
             ('ca', 'mb', v['mb']), ('ca', 'cr', v['cr']), ('mb', 'ex', v['ex']), ('mb', 'ch', v['ch'])]
    flux(c, N, links, k)
    carte(c, 560, 1180, 460, 150, 20)
    text(c, "Puis frais financiers (7,2)", 790, 1222, 'sb', 23, CL_INK, 'c'); text(c, "et impôts (4,4) :", 790, 1254, 'sb', 23, CL_INK, 'c')
    text(c, "perte nette de 3,1 M€", 790, 1298, 'k', 30, CL_RED, 'c')
    source(c, "Source : Aramis Group, résultats annuels 2026", 1440, CX, 18); source(c, "(publiés le 25/11/2026). Exercice clos le 30/09/2026.", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [-60.2, -32.3, 5.0, 19.9, -3.1]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net (M€) et marge nette, par exercice")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [""]*5, RN, 80, 1000, 690, 450, courbe=[x/y/10 for x, y in zip(RN, CA)], cbase=862, ctop=800,
              couleur=CL_GREEN, fmt_b=lambda v: ('+' if v > 0 else '−')+fmt(abs(v), 1), fmt_c=lambda v: fmt(v, 1).replace('-', '−')+NB+'%')
    for i, l in enumerate(EX): text(c, l, 80+184*(i+.5), 752, 'sb', 22, CL_GREY, 'c')
    text(c, "Marge nette", 1000, 878, 'xb', 21, CL_TEAL, 'r')
    rangee(c, 905, [('ko', "EBITDA ajusté", mn(43.1), "67,8 M€ un an plus tôt"), ('neutre', "Marge par voiture", "2" + NB + "316 €", "marge brute, particuliers")])
    src(c, "Source : Aramis Group, communiqués ; ABC Bourse (exercices 2021/22 à 2023/24). Résultat net consolidé.", 1030)
    pied(cv, c, "Aramis gagne environ 2 300 € sur chaque voiture vendue, mais ses frais avalent presque tout. "
         "Résultat : un bénéfice deux exercices sur cinq, et une petite perte cette année.", 'sceptique', "Ça passe|de justesse", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Bilan au 30/09/2026, flux de l'exercice")
    carte(c, 40, 345, 1000, 625)
    famille(c, "BILAN", ['ko', 'ok'], 80, 385)
    tuile(c, 70, 410, 460, 'ko', "Dette nette", mn(33.6), "6,1 M€ un an plus tôt", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'ok', "Dette ÷ EBITDA ajusté".replace('÷', '/'), "0,8" + NB + "an", "moins d'un an de résultat", fond='F5F3EE')
    famille(c, "ARGENT GÉNÉRÉ", ['ok', 'neutre'], 80, 535)
    tuile(c, 70, 560, 460, 'ok', "Cash de l'activité", mn(23.0), "85,3 M€ un an plus tôt", fond='F5F3EE')
    tuile(c, 550, 560, 460, 'neutre', "Investissements", mn(15.2), "ateliers, sites, outils", fond='F5F3EE')
    famille(c, "CE QUI A PESÉ", ['neutre'], 80, 685)
    tuile(c, 70, 710, 940, 'neutre', "Solde du rachat de Motordepot (Autriche)", mn(34, 0), "complément de prix versé", fond='F5F3EE')
    for j, l in enumerate(["Dette nette = dettes − trésorerie.", "Cash de l'activité = l'argent encaissé par le métier, avant investissements.",
                           "Stock de voitures à vendre : 209,7 M€."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Source : Aramis Group, résultats annuels 2026 (25/11/2026).", 1000)
    pied(cv, c, "La dette a augmenté avec le solde du rachat autrichien, mais elle reste faible : moins d'une année d'EBITDA. "
         "L'activité continue de dégager du cash, quatre fois moins qu'il y a un an.", 'site_tirelire', "Pas de|panique", 1030)

# ---------- 7. dividende ----------
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Depuis l'entrée en bourse, en juin 2021")
    carte(c, 40, 345, 1000, 430)
    text(c, "0" + NB + "€", 540, 520, 'k', 150, CL_GOLD, 'c')
    text(c, "Aucun dividende versé depuis l'entrée en bourse.", 540, 640, 'xb', 30, CL_INK, 'c')
    text(c, "Le groupe réinvestit dans ses ateliers et ses stocks,", 540, 695, 'sb', 24, CL_GREY, 'c')
    text(c, "et a soldé cette année le rachat de Motordepot.", 540, 730, 'sb', 24, CL_GREY, 'c')
    rangee(c, 795, [('ko', "Rendement ("+JOUR+")", "0" + NB + "%", ""), ('neutre', "Exercice 2025/26", mn(-3.1).replace('-', '−'), "pas de bénéfice à partager")])
    rangee(c, 901, [('ok', "Action française", "PEA", "éligible"), ('neutre', "Actionnaire principal", "Stellantis", "60,5 % du capital")])
    pied(cv, c, "Pas de dividende : Aramis réinvestit tout ce qu'il gagne. Sa priorité 2027 : réunir ses six pays "
         "sur un même système et une même marque.", 'site_parapluie', "Rien|pour l'instant", 1030)

# ---------- 8. face à ses rivaux ----------
def logo_txt(cv, c, key, cx, cy, h, nom, colr, size):
    """symbole + nom écrit en texte, centré sur cx"""
    im = Image.open(f'{D}/logos/{key}.png'); w_l = h*im.width/im.height; w = w_l+12+tw(c, nom, 'k', size); x = cx-w/2
    logo_plein(cv, key, x, cy, w_l); text(c, nom, x+w_l+12, cy+size*.36, 'k', size, colr, 'l')
def s_rivaux(cv, c):
    titre_clair(c, "FACE À SES", "RIVAUX", "Trimestre juillet-septembre 2026")
    carte(c, 40, 345, 1000, 620)
    xs = [207, 540, 873]
    nom_aramis(c, xs[0], 410, 40, al='c'); logo_plein(cv, 'AG1', xs[1]-130, 410, 260); logo_plein(cv, 'CVNA', xs[2]-120, 410, 240)
    text(c, "CHIFFRE D'AFFAIRES DU TRIMESTRE (MD€)", 80, 470, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["", "", ""], [0.5566, 2.3456, 8.040/R], 40, 1040, 700, 530, couleur=CL_GOLD, fmt_b=lambda v: fmt(v, 2), bw=150)
    for lab, vals, cols_, y in [("VOITURES VENDUES AUX PARTICULIERS, SUR UN AN", ["+0,6" + NB + "%", "+16" + NB + "%", "+39" + NB + "%"], [CL_GREEN]*3, 765),
                                ("MARGE D'EBITDA AJUSTÉ", ["1,9" + NB + "%", "3,2" + NB + "%", "10,0" + NB + "%"], [CL_INK]*3, 865)]:
        text(c, lab, 80, y, 'xb', 21, CL_GREY, 'l', 1, 3)
        for x, vv, cc in zip(xs, vals, cols_): text(c, vv, x, y+48, 'k', 40, cc, 'c')
    src(c, "Auto1 : groupe entier, ventes aux particuliers = Autohero. Marge d'Aramis sur l'exercice 2025/26.", 995)
    src(c, "Carvana (États-Unis) : 8,04 Md$ au taux BCE du 14/12 (1 € = 1,0754 $).", 1019)
    pied(cv, c, "L'allemand Autohero (Auto1) a vendu plus de voitures qu'Aramis aux particuliers ce trimestre, "
         "l'américain Carvana sept fois plus, avec une marge cinq fois plus forte.", 'site_longue_vue', "Ça roule|vite en face", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('calendar-month-outline', "Les ventes du trimestre, le 26 janvier", "Objectif 2026/27 : 110 000 à 120 000 voitures."),
                                     ('swap-horizontal', "Les rachats de voitures aux particuliers", "31 % des achats du groupe, contre 25 % un an avant."),
                                     ('sync', "Un seul système pour les 6 pays", "La convergence visée en 2027, 25 à 50 M€ d'EBITDA.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, tu achèterais", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "ta voiture en ligne ?", 540, 868, 'k', 46, CL_GOLD, 'c')
    text(c, "Dis-le en commentaire", 540, 935, 'sb', 30, CL_GREY, 'c'); put_emoji(cv, '👇', 540, 985, 44)
    rr(c, 160, 1040, 760, 70, 35); col(c, CL_NAVY); c.fill(); text(c, "ENREGISTRE-LE POUR LES PROCHAINS RÉSULTATS", 540, 1075, 'xb', 24, WHITE, 'c'); put_emoji(cv, '📌', 935, 1072, 38)
    carte(c, 300, 1150, 650, 200, 22); logo(cv, 'PROFIL', 390, 1250, 120)
    text(c, "ABONNE-TOI", 470, 1205, 'k', 40, CL_GOLD, 'l'); text(c, "à Actions_Benefices", 470, 1252, 'xb', 26, CL_INK, 'l')
    text(c, "la bourse sans jargon,", 470, 1290, 'sb', 23, CL_GREY, 'l'); text(c, "chaque semaine", 470, 1320, 'sb', 23, CL_GREY, 'l'); put_emoji(cv, '🔔', 905, 1195, 40)
    coin(cv, 'salut_chapeau', 150, 1440, 260)
    mention_pedago(c, 1480, CL_GREY, 1)

SLIDES = [s_cover, s_identite, s_croissance, s_flux, s_rentab, s_solid, s_div, s_rivaux, s_fin]
LOGOS |= {'PROFIL'}
NS = len(SLIDES)
def render(i):
    """deux calques : le dessin cairo dessous, les images (logos, pictogrammes, Mister Coin, émojis) dessus"""
    im = Image.new('RGBA', (W, H), 0); s, c = surface()
    SLIDES[i](im, c); cv = fond_clair(); cv.alpha_composite(to_img(s)); cv.alpha_composite(im); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
