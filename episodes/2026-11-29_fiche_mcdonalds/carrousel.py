"""Fiche entreprise n°9 : « Que vaut McDonald's ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-11-23_fiche_alphabet/carrousel.py (mêmes pieds, rangées et bulles). Chiffres et formules : sources.md.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "27/11"                    # date de clôture retenue (vendredi, séance écourtée à New York)
P_USD = 282.62                    # clôture MCD ($), NYSE
HAUT = 341.75                     # plus haut sur 52 semaines ($)
R = 1.0957                        # taux BCE du 27/11/2026 : 1 € = 1,0957 $
def e(usd): return usd/R          # dollars → euros au taux du jour
P = e(P_USD)                      # cours en euros
def md(x, d=1): return fmt(x, d)+NB+'Md€'
CAP = e(199.47)                   # capitalisation (Md€) : 705,78 M d'actions × 282,62 $
CHUTE = round((P_USD/HAUT-1)*100) # écart avec le plus haut sur un an (%)
BPA_12M = 12.64                   # BPA dilué des 12 derniers mois ($) : 9,61 (9 mois 2026) + 3,03 (T4 2025)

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
    logo_plein(cv, 'MCD', 540-70, 320, 140)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "McDONALD'S ?", 540, 600, 'k', 112, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "50 ans de dividende en hausse", 540, 772, 'k', 46, CL_INK, 'c')
    text(c, fmt(CHUTE, 0).replace("-", "−")+NB+"% sous son plus haut de l'année", 540, 846, 'k', 42, CL_RED, 'c')
    text(c, "Les Américains vont un peu moins chez McDo.", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('trending-up', 'Croissance'), ('cash-multiple', 'Rentabilité'), ('bank', 'Dividende'), ('account-group-outline', 'Rivaux')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|les comptes !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
REV = [("Loyers et redevances des franchisés", 62.7, CL_TEAL), ("Ventes de ses propres restaurants", 34.7, CL_NAVY), ("Autres", 2.6, 'BDBDBD')]
def barres_pct(c, rows, x, y, w, pas=74):
    for j, (lab, p, colr) in enumerate(rows):
        yy = y+j*pas; text(c, lab, x, yy, 'xb', 22, CL_INK, 'l'); text(c, fmt(p)+NB+'%', x+w, yy, 'k', 22, colr, 'r')
        rr(c, x, yy+18, w, 12, 6); col(c, 'EEEBE4'); c.fill(); rr(c, x, yy+18, max(w*p/100, 10), 12, 6); col(c, colr); c.fill()
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Chiffre d'affaires du trimestre juillet-septembre 2026")
    carte(c, 40, 350, 1000, 200)
    logo_plein(cv, 'MCD', 80, 450, 115)
    for j, l in enumerate(["Plus de 45 000 restaurants dans 100 pays,", "tenus à 95 % par des franchisés : McDonald's", "touche surtout des loyers et des redevances."]):
        text(c, l, 230, 400+j*50, 'sb', 28, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "D'OÙ VIENT LE CHIFFRE D'AFFAIRES", ['ok'], 80, 608); barres_pct(c, REV, 80, 652, 520, 70)
    famille(c, "VENTES COMPARABLES", ['ok'], 660, 608)
    for j, (v, l, colr) in enumerate([("−0,2 %", "États-Unis", CL_RED), ("+1,4 %", "grands pays (France, Allemagne…)", CL_GREEN), ("+4,2 %", "pays sous licence (Japon…)", CL_GREEN)]):
        y = 668+j*72; text(c, v, 660, y, 'k', 34, colr, 'l'); text(c, l, 660, y+30, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('neutre', "Cotée à", "New York", "CTO"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"Md€"), ('ko', "Cours ("+JOUR+")", fmt(P_USD, 2)+NB+"$", "≈ "+fmt(P, 0)+" €")])
    src(c, "Source : McDonald's, 3e trimestre 2026 (04/11). Ventes comparables : restaurants ouverts depuis plus d'un an.", 1030)
    pied(cv, c, "McDonald's est surtout un propriétaire : il loue les murs et touche une part des ventes de ses franchisés. "
         "Aux États-Unis, les clients sont un peu moins nombreux ; ailleurs, ça progresse.", 'loupe', "Un empire|de loyers", 1060)

# ---------- 3. croissance : CA annuel ----------
CA = [23.223, 23.183, 25.494, 25.920, 26.885]
def s_croissance(cv, c):
    titre_clair(c, "LA", "CROISSANCE", "Chiffre d'affaires annuel, en Md€")
    carte(c, 40, 345, 1000, 545)
    base = 770
    graphique(c, [str(2021+i) for i in range(5)], [e(x) for x in CA], 80, 1000, base, 470, couleur=CL_LIME, bw=120)
    gr = [None]+[t/p-1 for p, t in zip(CA, CA[1:])]; step = 920/5
    for i, gg in enumerate(gr):
        cx = 80+step*(i+.5)
        txt = '–' if gg is None else ('0' if abs(gg) < .005 else ('+' if gg > 0 else '−')+fmt(abs(gg)*100, 0))+(NB+'%' if gg is not None else '')
        text(c, txt, cx, base+62, 'xb', 21, CL_GREY if gg is None or abs(gg) < .005 else (CL_GREEN if gg > 0 else CL_RED), 'c')
    text(c, "en petit : variation sur un an (en dollars)", 80, 868, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ok', "Sur 4 ans", "+3,7" + NB + "%/an"), ('ok', "9 mois 2026", "+5" + NB + "%", "sur un an"), ('neutre', "3e trimestre", "+1" + NB + "%", "sur un an")])
    src(c, "Source : McDonald's, rapports annuels et trimestriels (publiés en dollars, convertis au taux BCE du 27/11).", 1030)
    pied(cv, c, "Une croissance lente mais régulière : +3,7 % par an. Au dernier trimestre, ça ralentit : "
         "les Américains serrent leur budget et McDo relance ses menus à petit prix.", 'court', "Ça ralentit", 1060)

# ---------- 4. d'où vient l'argent (flux du trimestre) ----------
def s_flux(cv, c):
    tt = "3e TRIMESTRE"; lw = 80; x_t = 540-(lw+20+tw(c, tt, 'k', 58))/2; text(c, tt, x_t+lw+20, 236, 'k', 58, CL_NAVY, 'l')
    logo_plein(cv, 'MCD', x_t, 216, lw)
    text(c, "D'où vient l'argent, où il va", 540, 300, 'xb', 34, CL_INK, 'c')
    text(c, "Juillet à septembre 2026, en milliards d'euros", 540, 346, 'sb', 24, CL_GREY, 'c')
    k = 66.0; X = [210, 400, 590, 760, 900]
    v = {kk: e(x)/1000 for kk, x in dict(fr=4487, pr=2480, au=189, ca=7157, mr=4215, cr=2942, ro=3595, fg=620, rn=2486, im=1109).items()}
    L = etiquette; f = lambda x: fmt(x, 2); p = lambda x: '('+f(x)+')'
    N = {
     'fr': dict(x=X[0], y=520, v=v['fr'], c=CL_TEAL, rib=CL_TEAL_R, side='l', lab=L('Loyers et|redevances', f(v['fr']), ['des franchisés'], CL_TEAL)),
     'pr': dict(x=X[0], y=850, v=v['pr'], c=CL_NAVY, rib='B9C6D6', side='l', lab=L('Ses propres|restaurants', f(v['pr']), [], CL_NAVY)),
     'au': dict(x=X[0], y=1050, v=v['au'], c='9E9E9E', rib='DDDDDD', side='l', lab=L('Autres', f(v['au']), [], CL_GREY)),
     'ca': dict(x=X[1], y=560, v=v['ca'], c=CL_INK, rib=CL_LIME_R, side='t', lab=L("Chiffre|d'affaires", f(v['ca']), ['+1 % sur 1 an'], CL_INK)),
     'mr': dict(x=X[2], y=520, v=v['mr'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L('Marge des|restaurants', f(v['mr']), [], CL_GREEN)),
     'cr': dict(x=X[2], y=820, v=v['cr'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Coûts des|restaurants', p(v['cr']), ['nourriture, salaires,', 'loyers'], CL_RED)),
     'ro': dict(x=X[3], y=500, v=v['ro'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L("Résultat|d'exploitation", f(v['ro']), ['50 % du CA'], CL_GREEN)),
     'fg': dict(x=X[3], y=780, v=v['fg'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Frais|généraux', p(v['fg']), ['nets'], CL_RED)),
     'rn': dict(x=X[4], y=480, v=v['rn'], c=CL_GREEN, rib=CL_GREEN_R, side='r', lab=L('Résultat|net', f(v['rn']), ['35 % du', 'CA'], CL_GREEN, 23)),
     'im': dict(x=X[4], y=720, v=v['im'], c=CL_RED, rib=CL_RED_R, side='r', lab=L('Impôts', p(v['im']), ['et intérêts'], CL_RED, 21)),
    }
    links = [('fr', 'ca', v['fr'], CL_TEAL_R), ('pr', 'ca', v['pr'], 'B9C6D6'), ('au', 'ca', v['au'], 'DDDDDD'),
             ('ca', 'mr', v['mr']), ('ca', 'cr', v['cr']), ('mr', 'ro', v['ro']), ('mr', 'fg', v['fg']), ('ro', 'rn', v['rn']), ('ro', 'im', v['im'])]
    flux(c, N, links, k)
    source(c, "Source : McDonald's, comptes du 3e trimestre 2026 (en dollars,", 1440, CX, 18); source(c, "convertis au taux BCE du 27/11 : 1 € = 1,0957 $).", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [7.545, 6.177, 8.469, 8.223, 8.563]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net (Md€) et marge nette, par année")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [str(y) for y in range(2021, 2026)], [e(x) for x in RN], 80, 1000, 690, 430, courbe=[x/y*100 for x, y in zip(RN, CA)], cbase=862, ctop=800,
              couleur=CL_GREEN, fmt_b=lambda v: fmt(v, 1))
    text(c, "Marge nette", 1000, 878, 'xb', 21, CL_TEAL, 'r')
    rangee(c, 905, [('ok', "Marge d'exploitation", "50" + NB + "%", "3e trimestre 2026"), ('neutre', "PER ("+JOUR+")", fmt(P_USD/BPA_12M, 1), "bénéfice des 12 derniers mois")])
    src(c, "Source : McDonald's, rapports annuels et trimestriels. 2022 : charge de 1,3 Md$ liée à la vente des restaurants en Russie.", 1030)
    pied(cv, c, "Une rentabilité hors norme : environ 32 $ de bénéfice pour 100 $ de chiffre d'affaires. "
         "C'est le modèle de la franchise : les franchisés paient les frais des restaurants, McDo encaisse les loyers.", 'reflechit', "La machine|à loyers", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Bilan au 31/12/2025 et cash généré")
    carte(c, 40, 345, 1000, 625)
    famille(c, "BILAN", ['ko', 'ko'], 80, 385)
    tuile(c, 70, 410, 460, 'ko', "Dette financière", md(e(39.973)), "à long terme", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'ko', "Capitaux propres", "−" + md(-e(-1.791)), "négatifs", fond='F5F3EE')
    famille(c, "CASH GÉNÉRÉ", ['ok', 'ok'], 80, 535)
    tuile(c, 70, 560, 460, 'ok', "Cash-flow libre 2025", "≈" + NB + md(e(7.19)), "84 % du bénéfice", fond='F5F3EE')
    tuile(c, 550, 560, 460, 'ok', "Cash de l'activité", md(e(8.254)), "9 mois 2026", fond='F5F3EE')
    famille(c, "CAPACITÉ À PAYER SES INTÉRÊTS", ['ok'], 80, 685)
    tuile(c, 70, 710, 940, 'ok', "Résultat d'exploitation ÷ intérêts (3e trimestre 2026)", "8,8" + NB + "fois", "", fond='F5F3EE')
    for j, l in enumerate(["Capitaux propres négatifs : les rachats d'actions et dividendes cumulés",
                           "dépassent les bénéfices gardés. Ce n'est pas une faillite,",
                           "mais une dette élevée assumée, couverte par des loyers stables."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Sources : McDonald's, rapport annuel 2025 (10-K) et 10-Q du 3e trimestre 2026. Dollars convertis au taux BCE du 27/11.", 1000)
    pied(cv, c, "Le bilan fait peur au premier coup d'œil : plus de dettes que de biens comptables. "
         "Mais McDo génère plus de 6 Md€ de cash par an et paie largement ses intérêts.", 'sceptique', "Bizarre|mais voulu", 1030)

# ---------- 7. dividende ----------
DV = [5.25, 5.66, 6.23, 6.78, 7.17, 7.51]
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Par action et par année de versement, en euros")
    carte(c, 40, 345, 1000, 430)
    graphique(c, [str(2021+i) for i in range(6)], [e(x) for x in DV], 90, 990, 700, 470, couleur=CL_GOLD, fmt_b=lambda v: fmt(v, 2), bw=100)
    text(c, "Versé en 4 fois. 50e hausse annuelle d'affilée en septembre 2026 (1,93 $ par trimestre).", 70, 752, 'sb', 18, CL_GREY, 'l')
    rangee(c, 795, [('ok', "Hausse sur 5 ans", "+43" + NB + "%", "5,25 → 7,51 $"), ('neutre', "Rendement ("+JOUR+")", fmt(7.72/P_USD*100, 1)+NB+"%", "7,72 $ par an")])
    rangee(c, 901, [('neutre', "Distribution", "60" + NB + "%", "du bénéfice 2025"), ('neutre', "Prochain versement", "15 déc.", "1,93 $")])
    pied(cv, c, "McDonald's fait partie des « rois du dividende » : 50 ans de hausse sans interruption. "
         "Versé en dollars : 15 % retenus aux États-Unis, sous réserve du formulaire W-8BEN.", 'site_trophee', "50 ans|de hausse !", 1030)

# ---------- 8. face à ses rivaux ----------
def s_rivaux(cv, c):
    titre_clair(c, "FACE À SES", "RIVAUX", "Trimestre juillet-septembre 2026")
    carte(c, 40, 345, 1000, 620)
    xs = [207, 540, 873]
    logo_plein(cv, 'MCD', xs[0]-35, 398, 70); logo_plein(cv, 'KFC', xs[1]-75, 398, 150); logo_plein(cv, 'BK', xs[2]-32, 398, 64)
    for x, n in zip(xs, ["McDonald's", "Yum! (KFC, Taco Bell)", "RBI (Burger King…)"]): text(c, n, x, 466, 'xb', 19, CL_GREY, 'c')
    text(c, "CHIFFRE D'AFFAIRES DU TRIMESTRE (MD€)", 80, 512, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["", "", ""], [e(7.157), e(2.054), e(2.525)], 40, 1040, 700, 590, couleur=CL_GOLD, fmt_b=lambda v: fmt(v), bw=150)
    for lab, vals, cols_, y in [("VENTES COMPARABLES SUR UN AN", ["+1,5" + NB + "%", "0" + NB + "%", "+3,8" + NB + "%"], [CL_GREEN, CL_GREY, CL_GREEN], 765),
                                ("BÉNÉFICE PAR ACTION AJUSTÉ, SUR UN AN", ["+11" + NB + "%", "−1" + NB + "%", "+7" + NB + "%"], [CL_GREEN, CL_RED, CL_GREEN], 865)]:
        text(c, lab, 80, y, 'xb', 21, CL_GREY, 'l', 1, 3)
        for x, vv, cc in zip(xs, vals, cols_): text(c, vv, x, y+48, 'k', 40, cc, 'c')
    src(c, "Yum! hors Pizza Hut, vendu en septembre 2026. Ajusté = hors éléments exceptionnels. 1 € = 1,0957 $ (BCE, 27/11).", 995)
    src(c, "Sources : résultats publiés par McDonald's, Yum! Brands et Restaurant Brands International.", 1019)
    pied(cv, c, "McDonald's fait plus de chiffre d'affaires que les maisons mères de KFC et de Burger King réunies. "
         "Mais ce trimestre, Burger King a vendu plus vite que lui (+8,4 % aux États-Unis).", 'site_longue_vue', "Burger King|accélère", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('hamburger', "Les menus à petit prix aux États-Unis", "Pour faire revenir les clients : les ventes ont viré au positif en septembre."),
                                     ('storefront-outline', "Les ouvertures de restaurants", "Environ 2 600 prévues en 2026, dont 1 000 en Chine."),
                                     ('calendar-month-outline', "Les résultats annuels, début février", "Pour voir si les menus à petit prix pèsent sur les marges.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, tu vas plus souvent", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "chez McDo qu'il y a un an ?", 540, 868, 'k', 46, CL_GOLD, 'c')
    text(c, "Dis-le en commentaire", 540, 935, 'sb', 30, CL_GREY, 'c'); put_emoji(cv, '👇', 540, 985, 44)
    rr(c, 160, 1040, 760, 70, 35); col(c, CL_NAVY); c.fill(); text(c, "ENREGISTRE-LE POUR LES PROCHAINS RÉSULTATS", 540, 1075, 'xb', 24, WHITE, 'c'); put_emoji(cv, '📌', 935, 1072, 38)
    carte(c, 300, 1150, 650, 200, 22); logo(cv, 'PROFIL', 390, 1250, 120)
    text(c, "ABONNE-TOI", 470, 1205, 'k', 40, CL_GOLD, 'l'); text(c, "à Actions_Benefices", 470, 1252, 'xb', 26, CL_INK, 'l')
    text(c, "la bourse sans jargon,", 470, 1290, 'sb', 23, CL_GREY, 'l'); text(c, "chaque semaine", 470, 1320, 'sb', 23, CL_GREY, 'l'); put_emoji(cv, '🔔', 905, 1195, 40)
    coin(cv, 'salut_chapeau', 150, 1440, 260)
    mention_pedago(c, 1475, CL_GREY, 1)

SLIDES = [s_cover, s_identite, s_croissance, s_flux, s_rentab, s_solid, s_div, s_rivaux, s_fin]
LOGOS |= {'PROFIL'}
NS = len(SLIDES)
def render(i):
    """deux calques : le dessin cairo dessous, les images (logos, pictogrammes, Mister Coin, émojis) dessus"""
    im = Image.new('RGBA', (W, H), 0); s, c = surface()
    SLIDES[i](im, c); cv = fond_clair(); cv.alpha_composite(to_img(s)); cv.alpha_composite(im); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
