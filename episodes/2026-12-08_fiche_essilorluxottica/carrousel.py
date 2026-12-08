"""Fiche entreprise n°10 : « Que vaut EssilorLuxottica ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-11-26_fiche_schneider/carrousel.py (mêmes pieds, rangées et bulles). Chiffres et formules : sources.md.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "07/12"                    # date de clôture retenue
P = 171.40                        # clôture EL (€), Euronext Paris
P_DEBUT = 269.90                  # clôture du 31/12/2025
NA = 464.247548                   # actions composant le capital au 30/09/2026 (M), EssilorLuxottica
R = 1.0865                        # taux BCE du 07/12/2026 : 1 € = 1,0865 $
JPY = 174.31                      # taux BCE du 07/12/2026 : 1 € = 174,31 ¥
CAP = NA*P/1000                   # capitalisation (Md€)
CHUTE = round((P/P_DEBUT-1)*100)  # variation depuis le 1er janvier (%)
BPA_2025 = 4.98                   # bénéfice net part du groupe par action 2025 (€)
DIV = 4.00                        # dernier dividende (versé en juin 2026)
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

# ---------- 1. couverture ----------
def s_cover(cv, c):
    logo_plein(cv, 'EL', 540-210, 320, 420)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "ESSILORLUXOTTICA ?", 540, 590, 'k', 74, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "Ray-Ban, lunettes Meta, ventes record", 540, 772, 'k', 40, CL_INK, 'c')
    text(c, "et pourtant "+fmt(CHUTE, 0).replace("-", "−")+NB+"% depuis janvier", 540, 846, 'k', 46, CL_RED, 'c')
    text(c, "L'action est passée de 270 € à "+fmt(P, 0)+" € en onze mois.", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('trending-up', 'Croissance'), ('cash-multiple', 'Rentabilité'), ('bank', 'Dividende'), ('account-group-outline', 'Rivaux')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|les comptes !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
ACT = [("Ses magasins et ses sites", 54.2, CL_TEAL), ("Ventes aux opticiens", 45.8, CL_NAVY)]
REG = [("Amérique du Nord", 42.9, CL_TEAL), ("Europe, Moyen-Orient, Afrique", 38.9, CL_NAVY), ("Asie-Pacifique", 12.7, '4F79A8'), ("Amérique latine", 5.5, 'BDBDBD')]
def barres_pct(c, rows, x, y, w, pas=74):
    for j, (lab, p, colr) in enumerate(rows):
        yy = y+j*pas; text(c, lab, x, yy, 'xb', 22, CL_INK, 'l'); text(c, fmt(p)+NB+'%', x+w, yy, 'k', 22, colr, 'r')
        rr(c, x, yy+18, w, 12, 6); col(c, 'EEEBE4'); c.fill(); rr(c, x, yy+18, max(w*p/100, 10), 12, 6); col(c, colr); c.fill()
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Chiffre d'affaires des 9 premiers mois de 2026 (22,3 Md€)")
    carte(c, 40, 350, 1000, 200)
    logo_plein(cv, 'EL', 75, 450, 250)
    for j, l in enumerate(["Franco-italien, n°1 mondial des verres", "correcteurs (Essilor), des lunettes (Ray-Ban,", "Oakley) et des magasins d'optique."]):
        text(c, l, 355, 400+j*50, 'sb', 27, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "PAR CANAL", ['ok'], 80, 608); barres_pct(c, ACT, 80, 652, 420, 70)
    text(c, "Lunettes connectées et audio :", 80, 820, 'sb', 21, CL_GREY, 'l'); text(c, "5,7 % des ventes (1,26 Md€).", 80, 848, 'sb', 21, CL_GREY, 'l')
    famille(c, "PAR RÉGION", ['ok'], 580, 608); barres_pct(c, REG, 580, 652, 420, 56)
    rangee(c, 905, [('neutre', "Cotée à", "Paris", "éligible PEA"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"Md€"), ('ko', "Cours ("+JOUR+")", fmt(P, 2)+NB+"€")])
    src(c, "Source : EssilorLuxottica, chiffre d'affaires du 3e trimestre 2026 (20/10/2026) ; cours EL (Euronext Paris).", 1030)
    pied(cv, c, "Plus d'un euro sur deux vient de ses propres magasins (Sunglass Hut, LensCrafters, Grand Optical…) et de ses sites. "
         "L'Amérique du Nord reste son premier marché.", 'loupe', "Du verre|à la vitrine", 1060)

# ---------- 3. croissance : CA annuel ----------
CA = [19.820, 24.494, 25.395, 26.508, 28.491]
def s_croissance(cv, c):
    titre_clair(c, "LA", "CROISSANCE", "Chiffre d'affaires annuel, en Md€")
    carte(c, 40, 345, 1000, 545)
    base = 770
    graphique(c, [str(2021+i) for i in range(5)], CA, 80, 1000, base, 470, couleur=CL_LIME, bw=120)
    gr = [None]+[t/p-1 for p, t in zip(CA, CA[1:])]; step = 920/5
    for i, gg in enumerate(gr):
        cx = 80+step*(i+.5)
        text(c, '–' if gg is None else ('+' if gg > 0 else '−')+fmt(abs(gg)*100, 0)+NB+'%', cx, base+62, 'xb', 21, CL_GREY if gg is None else (CL_GREEN if gg > 0 else CL_RED), 'c')
    text(c, "en petit : variation sur un an (publiée)", 80, 868, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ok', "Sur 4 ans", "+9,5" + NB + "%/an", ""), ('ok', "9 mois 2026", "+8,9" + NB + "%", "hors change"), ('ok', "Lunettes IA et audio", "1,26" + NB + "Md€", "sur 9 mois")])
    src(c, "Source : EssilorLuxottica, rapports annuels, communiqué du 20/10/2026. GrandVision intégré en juillet 2021.", 1030)
    pied(cv, c, "Les ventes ont bondi en 2022 avec le rachat de GrandVision, puis montent chaque année. "
         "Les lunettes connectées avec Meta pèsent déjà plus d'un milliard d'euros sur neuf mois.", 'site_graphique', "Toujours|plus haut", 1060)

# ---------- 4. d'où vient l'argent (flux du semestre) ----------
def s_flux(cv, c):
    logo_plein(cv, 'EL', 540-150, 214, 300)
    text(c, "1er SEMESTRE 2026", 540, 285, 'k', 50, CL_NAVY, 'c')
    text(c, "D'où vient l'argent, où il va", 540, 338, 'xb', 30, CL_INK, 'c')
    text(c, "Janvier à juin 2026, en milliards d'euros", 540, 376, 'sb', 22, CL_GREY, 'c')
    k = 30; X = [240, 440, 625, 810, 900]
    v = dict(na=6.374, eu=5.785, ap=1.853, la=0.806, ca=14.818, mb=9.405, cr=5.413, ex=2.296, ch=7.109, rn=1.566, im=0.730)
    L = etiquette; f = lambda x: fmt(x, 1); p = lambda x: '('+f(x)+')'
    N = {
     'na': dict(x=X[0], y=470, v=v['na'], c=CL_TEAL, rib=CL_TEAL_R, side='l', lab=L('Amérique|du Nord', f(v['na']), ['43 %'], CL_TEAL)),
     'eu': dict(x=X[0], y=700, v=v['eu'], c=CL_NAVY, rib='B9C6D6', side='l', lab=L('Europe, Moyen-|Orient, Afrique', f(v['eu']), ['39 %'], CL_NAVY)),
     'ap': dict(x=X[0], y=900, v=v['ap'], c='4F79A8', rib='C3D0E2', side='l', lab=L('Asie-|Pacifique', f(v['ap']), ['13 %'], '4F79A8')),
     'la': dict(x=X[0], y=1080, v=v['la'], c='8C8C8C', rib='DDDDDD', side='l', lab=L('Amérique|latine', f(v['la']), ['5 %'], CL_GREY)),
     'ca': dict(x=X[1], y=600, v=v['ca'], c=CL_INK, rib=CL_LIME_R, side='t', lab=L("Chiffre|d'affaires", f(v['ca']), ['+10 % hors change'], CL_INK)),
     'mb': dict(x=X[2], y=540, v=v['mb'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L('Marge|brute', f(v['mb']), ['63 % des ventes'], CL_GREEN)),
     'cr': dict(x=X[2], y=860, v=v['cr'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Coût des|ventes', p(v['cr']), [], CL_RED)),
     'ex': dict(x=X[3], y=510, v=v['ex'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L("Résultat|d'exploitation", f(v['ex']), ['15 % des ventes'], CL_GREEN)),
     'ch': dict(x=X[3], y=640, v=v['ch'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Charges', p(v['ch']), ['magasins, publicité,', 'frais généraux'], CL_RED)),
     'rn': dict(x=X[4], y=480, v=v['rn'], c=CL_GREEN, rib=CL_GREEN_R, side='r', lab=L('Résultat|net', f(v['rn']), [], CL_GREEN, 23)),
     'im': dict(x=X[4], y=600, v=v['im'], c=CL_RED, rib=CL_RED_R, side='r', lab=L('Impôts', p(v['im']), ['et frais', 'financiers'], CL_RED, 21)),
    }
    links = [('na', 'ca', v['na'], CL_TEAL_R), ('eu', 'ca', v['eu'], 'B9C6D6'), ('ap', 'ca', v['ap'], 'C3D0E2'), ('la', 'ca', v['la'], 'DDDDDD'),
             ('ca', 'mb', v['mb']), ('ca', 'cr', v['cr']), ('mb', 'ex', v['ex']), ('mb', 'ch', v['ch']),
             ('ex', 'rn', v['rn']), ('ex', 'im', v['im'])]
    flux(c, N, links, k)
    source(c, "Source : EssilorLuxottica, comptes du 1er semestre 2026", 1440, CX, 18); source(c, "(publiés le 28/07/2026, chiffres IFRS).", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [1448, 2152, 2289, 2360, 2315]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net part du groupe (M€) et marge nette, par année")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [str(y) for y in range(2021, 2026)], RN, 80, 1000, 690, 430, courbe=[x/y/10 for x, y in zip(RN, CA)], cbase=862, ctop=800,
              couleur=CL_GREEN, fmt_b=lambda v: fmt(v, 0))
    text(c, "Marge nette", 1000, 878, 'xb', 21, CL_TEAL, 'r')
    rangee(c, 905, [('ok', "Marge d'exploitation ajustée", "18,6" + NB + "%", "1er semestre 2026"), ('ko', "PER ("+JOUR+")", fmt(P/BPA_2025, 0), "bénéfice 2025 : 4,98 € par action")])
    src(c, "Source : EssilorLuxottica, rapports annuels (2021 retraité) et comptes semestriels 2026.", 1030)
    pied(cv, c, "Environ 8 € de bénéfice pour 100 € de ventes, freiné par l'amortissement des rachats. "
         "Sans ces effets comptables, la marge d'exploitation atteint 18,6 % au 1er semestre 2026, et le bénéfice publié monte de 13 %.", 'reflechit', "Les rachats|pèsent", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Bilan au 30/06/2026 et argent généré")
    carte(c, 40, 345, 1000, 625)
    famille(c, "BILAN", ['neutre', 'neutre'], 80, 385)
    tuile(c, 70, 410, 460, 'neutre', "Dette nette", md(13.4), "dont 3,9 de loyers", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'neutre', "Dette / EBITDA", "2,0" + NB + "ans", "1,7 un an plus tôt", fond='F5F3EE')
    famille(c, "ARGENT GÉNÉRÉ", ['ok', 'ok'], 80, 535)
    tuile(c, 70, 560, 460, 'ok', "Cash-flow libre 2025", md(2.8), "record", fond='F5F3EE')
    tuile(c, 550, 560, 460, 'ok', "Cash-flow libre S1 2026", md(1.07, 2), "+0,1 sur un an", fond='F5F3EE')
    famille(c, "NOTE DE CRÉDIT", ['ok'], 80, 685)
    tuile(c, 70, 710, 940, 'ok', "Relevée par S&P le 23/10/2026, perspective stable", "A+", "", fond='F5F3EE')
    for j, l in enumerate(["Dette nette = dettes − trésorerie (loyers des magasins compris).",
                           "Cash-flow libre = l'argent qui reste après les investissements.",
                           "EBITDA = résultat d'exploitation avant amortissements."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Sources : EssilorLuxottica, résultats annuels 2025 et semestriels 2026 ; communiqué du 23/10/2026.", 1000)
    pied(cv, c, "La dette a grimpé de 2,5 Md€ en six mois, avec les rachats de magasins (près de 2 000 en Thaïlande) et le dividende. "
         "Mais le groupe génère près de 3 Md€ de cash par an.", 'site_tirelire', "Ça tient|la route", 1030)

# ---------- 7. dividende ----------
DV = [2.51, 3.23, 3.95, 3.95, 4.00]
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Par action et par année de versement, en euros")
    carte(c, 40, 345, 1000, 430)
    graphique(c, [str(2022+i) for i in range(5)], DV, 90, 990, 700, 470, couleur=CL_GOLD, fmt_b=lambda v: fmt(v, 2), bw=110)
    text(c, "Versé une fois par an (juin), en espèces ou en actions au choix.", 70, 752, 'sb', 18, CL_GREY, 'l')
    rangee(c, 795, [('ok', "Hausse sur 4 ans", "+59" + NB + "%", "2,51 → 4,00 €"), ('neutre', "Rendement ("+JOUR+")", fmt(DIV/P*100, 1)+NB+"%", "4,00 € par an")])
    rangee(c, 901, [('neutre', "Distribution", "80" + NB + "%", "du bénéfice 2025"), ('neutre', "Paiement", "Espèces ou actions", "au choix")])
    pied(cv, c, "Le dividende a bondi de 59 % en quatre ans, mais il a été gelé en 2025 et n'a gagné que 5 centimes en 2026. "
         "Il prend déjà 80 % du bénéfice.", 'site_enveloppe', "4 € par|action", 1030)

# ---------- 8. face à ses rivaux ----------
def s_rivaux(cv, c):
    titre_clair(c, "FACE À SES", "RIVAUX", "Trimestre juillet-septembre 2026")
    carte(c, 40, 345, 1000, 620)
    xs = [207, 540, 873]
    logo_plein(cv, 'EL', xs[0]-130, 410, 260); logo_plein(cv, 'HOYA', xs[1]-75, 410, 150); logo_plein(cv, 'WRBY', xs[2]-135, 410, 270)
    text(c, "CHIFFRE D'AFFAIRES DU TRIMESTRE (MD€)", 80, 470, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["", "", ""], [7.486, 153.366/JPY, 0.2447/R], 40, 1040, 700, 530, couleur=CL_GOLD, fmt_b=lambda v: fmt(v), bw=150)
    for lab, vals, cols_, y in [("CROISSANCE SUR UN AN (PUBLIÉE)", ["+9" + NB + "%", "+4" + NB + "%", "+10" + NB + "%"], [CL_GREEN]*3, 765),
                                ("MARGE (VOIR DÉFINITIONS CI-DESSOUS)", ["18,6" + NB + "%", "21,2" + NB + "%", "11,7" + NB + "%"], [CL_INK]*3, 865)]:
        text(c, lab, 80, y, 'xb', 21, CL_GREY, 'l', 1, 3)
        for x, vv, cc in zip(xs, vals, cols_): text(c, vv, x, y+48, 'k', 40, cc, 'c')
    src(c, "Hoya : activité Life Care (verres, lentilles…). Marges : EssilorLuxottica d'exploitation ajustée (S1 2026),", 995)
    src(c, "Hoya Life Care (bénéfice du segment), Warby Parker (EBITDA ajusté). BCE du 07/12 : 1 € = 174,31 ¥ = 1,0865 $.", 1019)
    pied(cv, c, "Sur l'optique, le japonais Hoya est huit fois plus petit, l'américain Warby Parker trente fois. "
         "Mais Warby lance le 10 décembre des lunettes connectées avec Google, face aux Ray-Ban Meta.", 'site_longue_vue', "Loin|devant", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('glasses', "Les lunettes Google, dès le 10 décembre", "Avec Warby Parker et Gentle Monster, face aux Ray-Ban Meta."),
                                     ('account-tie', "L'avenir de Delfin, son 1er actionnaire", "Offre de 30 Md€ sur la holding de la famille Del Vecchio."),
                                     ('calendar-month-outline', "Les résultats annuels, en février", "Et le poids des lunettes connectées dans les ventes.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, des lunettes connectées,", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "tu en porterais ?", 540, 868, 'k', 46, CL_GOLD, 'c')
    text(c, "Dis-le en commentaire", 540, 935, 'sb', 30, CL_GREY, 'c'); put_emoji(cv, '👇', 540, 985, 44)
    rr(c, 160, 1040, 760, 70, 35); col(c, CL_NAVY); c.fill(); text(c, "ENREGISTRE-LE POUR LES PROCHAINS RÉSULTATS", 540, 1075, 'xb', 24, WHITE, 'c'); put_emoji(cv, '📌', 935, 1072, 38)
    carte(c, 300, 1150, 650, 200, 22); logo(cv, 'PROFIL', 390, 1250, 120)
    text(c, "ABONNE-TOI", 470, 1205, 'k', 40, CL_GOLD, 'l'); text(c, "à Actions_Benefices", 470, 1252, 'xb', 26, CL_INK, 'l')
    text(c, "la bourse sans jargon,", 470, 1290, 'sb', 23, CL_GREY, 'l'); text(c, "chaque semaine", 470, 1320, 'sb', 23, CL_GREY, 'l'); put_emoji(cv, '🔔', 905, 1195, 40)
    coin(cv, 'salut_chapeau', 150, 1440, 260)
    text(c, "Je détiens des actions EssilorLuxottica.", 540, 1462, 'xb', 21, CL_INK, 'c')
    mention_pedago(c, 1490, CL_GREY, 1)

SLIDES = [s_cover, s_identite, s_croissance, s_flux, s_rentab, s_solid, s_div, s_rivaux, s_fin]
LOGOS |= {'PROFIL'}
NS = len(SLIDES)
def render(i):
    """deux calques : le dessin cairo dessous, les images (logos, pictogrammes, Mister Coin, émojis) dessus"""
    im = Image.new('RGBA', (W, H), 0); s, c = surface()
    SLIDES[i](im, c); cv = fond_clair(); cv.alpha_composite(to_img(s)); cv.alpha_composite(im); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
