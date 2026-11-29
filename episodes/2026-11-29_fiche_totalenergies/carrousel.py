"""Fiche entreprise n°8 : « Que vaut TotalEnergies ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-11-23_fiche_alphabet/carrousel.py (mêmes pieds, rangées et bulles). Chiffres et formules : sources.md.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "27/11"                    # date de clôture retenue (vendredi)
P = 78.56                         # clôture TTE (€), Euronext Paris
DEBUT = 55.59                     # clôture du 31/12/2025 (cours du 27/11 / 1,4132, variation 2026 publiée par TotalEnergies)
R = 1.0957                        # taux BCE du 27/11/2026 : 1 € = 1,0957 $
def e(usd): return usd/R          # dollars → euros au taux du jour
def md(x, d=1): return fmt(x, d)+NB+'Md€'
CAP = 172.092                     # capitalisation (Md€), Euronext via Boursorama / ABC Bourse
HAUSSE = round((P/DEBUT-1)*100)   # variation depuis le 1er janvier (%)
BPA_12M = (19.511+2.906)/2.234/R  # bénéfice net des 12 derniers mois par action (€)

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
    logo_plein(cv, 'TTE', 540-80, 310, 160)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "TOTALENERGIES ?", 540, 600, 'k', 98, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "Bénéfice multiplié par 2,2 en un an", 540, 772, 'k', 44, CL_INK, 'c')
    text(c, "+"+fmt(HAUSSE, 0)+NB+"% en bourse depuis janvier", 540, 846, 'k', 46, CL_GREEN, 'c')
    text(c, "Le pétrole cher fait ses affaires.", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('trending-up', 'Croissance'), ('cash-multiple', 'Rentabilité'), ('bank', 'Dividende'), ('account-group-outline', 'Rivaux')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|les comptes !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
SEG = [("Raffinage et chimie", 37.1, CL_RED), ("Pétrole et gaz (extraction)", 32.5, CL_NAVY), ("Gaz naturel liquéfié", 19.4, CL_TEAL),
       ("Électricité", 6.2, CL_LIME), ("Stations-service", 4.8, 'BDBDBD')]
def barres_pct(c, rows, x, y, w, pas=74):
    for j, (lab, p, colr) in enumerate(rows):
        yy = y+j*pas; text(c, lab, x, yy, 'xb', 22, CL_INK, 'l'); text(c, fmt(p)+NB+'%', x+w, yy, 'k', 22, colr, 'r')
        rr(c, x, yy+18, w, 12, 6); col(c, 'EEEBE4'); c.fill(); rr(c, x, yy+18, max(w*p/100, 10), 12, 6); col(c, colr); c.fill()
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Résultat des activités, trimestre juillet-septembre 2026")
    carte(c, 40, 350, 1000, 200)
    logo_plein(cv, 'TTE', 70, 450, 130)
    for j, l in enumerate(["Groupe français : il extrait du pétrole et du gaz,", "les raffine, les vend en stations… et produit", "aussi de l'électricité (solaire, éolien, gaz)."]):
        text(c, l, 230, 400+j*50, 'sb', 28, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "D'OÙ VIENT LE BÉNÉFICE", ['ok'], 80, 608); barres_pct(c, SEG, 80, 652, 500, 50)
    famille(c, "LE TRIMESTRE", ['ok'], 660, 608)
    for j, (v, l) in enumerate([("97 $", "le baril de Brent (69 $ un an plus tôt)"), ("33 $", "marge de raffinage par baril (8 $)"), ("2,5 M", "barils équivalent pétrole par jour")]):
        y = 668+j*72; text(c, v, 660, y, 'k', 34, CL_INK, 'l'); text(c, l, 660, y+30, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('neutre', "Cotée à", "Paris", "éligible PEA"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"Md€"), ('ok', "Cours ("+JOUR+")", fmt(P, 2)+NB+"€")])
    src(c, "Source : TotalEnergies, résultats du 3e trimestre 2026 (29/10/2026) ; cours TTE (Euronext Paris).", 1030)
    pied(cv, c, "Ce trimestre, les raffineries rapportent plus que les puits : les attaques sur des raffineries au Moyen-Orient, "
         "en Russie et en Ukraine ont fait flamber le prix du gazole, et donc les marges.", 'loupe', "Le raffinage|cartonne", 1060)

# ---------- 3. croissance : CA annuel ----------
CA = [205.863, 280.999, 237.128, 214.550, 201.196]
def s_croissance(cv, c):
    titre_clair(c, "LA", "CROISSANCE", "Chiffre d'affaires annuel, en Md€")
    carte(c, 40, 345, 1000, 545)
    base = 770
    graphique(c, [str(2021+i) for i in range(5)], [e(x) for x in CA], 80, 1000, base, 470, couleur=CL_LIME, bw=120)
    gr = [None]+[t/p-1 for p, t in zip(CA, CA[1:])]; step = 920/5
    for i, gg in enumerate(gr):
        cx = 80+step*(i+.5)
        text(c, '–' if gg is None else ('+' if gg > 0 else '−')+fmt(abs(gg)*100, 0)+NB+'%', cx, base+62, 'xb', 21, CL_GREY if gg is None else (CL_GREEN if gg > 0 else CL_RED), 'c')
    text(c, "en petit : variation sur un an (en dollars)", 80, 868, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ko', "Sur 4 ans", "−0,6" + NB + "%/an"), ('ok', "9 mois 2026", "+21" + NB + "%", "sur un an"), ('ok', "3e trimestre", "+37" + NB + "%", "sur un an")])
    src(c, "Source : TotalEnergies, comptes annuels et trimestriels (publiés en dollars, convertis au taux BCE du 27/11).", 1030)
    pied(cv, c, "Les ventes suivent le prix du pétrole : record en 2022, puis trois ans de baisse. "
         "En 2026, le baril repart à la hausse et les ventes avec : +21 % sur neuf mois.", 'sceptique', "Ça dépend|du baril", 1060)

# ---------- 4. d'où vient l'argent (flux du trimestre) ----------
def s_flux(cv, c):
    tt = "3e TRIMESTRE"; lw = 110; x_t = 540-(lw+20+tw(c, tt, 'k', 58))/2; text(c, tt, x_t+lw+20, 236, 'k', 58, CL_NAVY, 'l')
    logo_plein(cv, 'TTE', x_t, 214, lw)
    text(c, "D'où vient l'argent, où il va", 540, 300, 'xb', 34, CL_INK, 'c')
    text(c, "Juillet à septembre 2026, en milliards d'euros", 540, 346, 'sb', 24, CL_GREY, 'c')
    k = 7.2; X = [200, 380, 560, 740, 900]
    v = {kk: e(x)/1000 for kk, x in dict(ca=66819, ac=4960, pv=61859, mb=26654, ah=35205, ro=13364, ch=13290, rn=8363, im=5001).items()}
    L = etiquette; f = lambda x: fmt(x, 1); p = lambda x: '('+f(x)+')'
    N = {
     'ca': dict(x=X[0], y=640, v=v['ca'], c=CL_INK, rib=CL_LIME_R, side='l', lab=L("Chiffre|d'affaires", f(v['ca']), ['+37 % sur 1 an'], CL_INK)),
     'pv': dict(x=X[1], y=610, v=v['pv'], c=CL_TEAL, rib=CL_TEAL_R, side='t', lab=L('Ventes', f(v['pv']), ['hors taxes'], CL_TEAL)),
     'ac': dict(x=X[1], y=1080, v=v['ac'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Taxes sur|les carburants', p(v['ac']), [], CL_RED)),
     'mb': dict(x=X[2], y=590, v=v['mb'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L('Marge', f(v['mb']), ['après achats'], CL_GREEN)),
     'ah': dict(x=X[2], y=810, v=v['ah'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Achats de pétrole,|gaz et électricité', p(v['ah']), [], CL_RED)),
     'ro': dict(x=X[3], y=570, v=v['ro'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L("Résultat|d'exploitation", f(v['ro']), [], CL_GREEN)),
     'ch': dict(x=X[3], y=710, v=v['ch'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Charges', p(v['ch']), ['dont 3,8 d\'usure', 'des installations'], CL_RED)),
     'rn': dict(x=X[4], y=580, v=v['rn'], c=CL_GREEN, rib=CL_GREEN_R, side='r', lab=L('Résultat|net', f(v['rn']), ['13 % des', 'ventes'], CL_GREEN, 23)),
     'im': dict(x=X[4], y=770, v=v['im'], c=CL_RED, rib=CL_RED_R, side='r', lab=L('Impôts', p(v['im']), ['et frais', 'financiers'], CL_RED, 21)),
    }
    links = [('ca', 'pv', v['pv']), ('ca', 'ac', v['ac']), ('pv', 'mb', v['mb']), ('pv', 'ah', v['ah']),
             ('mb', 'ro', v['ro']), ('mb', 'ch', v['ch']), ('ro', 'rn', v['rn']), ('ro', 'im', v['im'])]
    flux(c, N, links, k)
    source(c, "Source : TotalEnergies, comptes du 3e trimestre 2026 (en dollars,", 1440, CX, 18); source(c, "convertis au taux BCE du 27/11 : 1 € = 1,0957 $).", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [16.032, 20.526, 21.384, 15.758, 13.127]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net part du groupe (Md€) et marge nette, par année")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [str(y) for y in range(2021, 2026)], [e(x) for x in RN], 80, 1000, 690, 430, courbe=[x/y*100 for x, y in zip(RN, CA)], cbase=862, ctop=800,
              couleur=CL_GREEN, fmt_b=lambda v: fmt(v, 1))
    text(c, "Marge nette", 1000, 878, 'xb', 21, CL_TEAL, 'r')
    rangee(c, 905, [('ok', "9 mois 2026", "17,8" + NB + "Md€", "+91 % sur un an"), ('ok', "PER ("+JOUR+")", fmt(P/BPA_12M, 1), "bénéfice des 12 derniers mois")])
    src(c, "Source : TotalEnergies, comptes annuels et trimestriels. 2022 : près de 15 Md$ de provisions liées à la Russie.", 1030)
    pied(cv, c, "Entre 6 et 9 € de bénéfice pour 100 € de ventes selon les années. "
         "En 2026, le bénéfice des neuf premiers mois dépasse déjà celui de toute l'année 2025.", 'reflechit', "Ça suit|le pétrole", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Bilan au 30/09/2026 et cash des 9 premiers mois")
    carte(c, 40, 345, 1000, 625)
    famille(c, "BILAN", ['ok', 'ok'], 80, 385)
    tuile(c, 70, 410, 460, 'ok', "Taux d'endettement", "9,1" + NB + "%", "17,3 % un an plus tôt", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'ok', "Trésorerie", md(e(34.208)), "", fond='F5F3EE')
    famille(c, "CASH GÉNÉRÉ", ['ok', 'neutre'], 80, 535)
    tuile(c, 70, 560, 460, 'ok', "Cash de l'activité", md(e(30.635)), "9 mois, +48 %", fond='F5F3EE')
    tuile(c, 550, 560, 460, 'neutre', "Investissements nets", md(e(11.204)), "9 mois", fond='F5F3EE')
    famille(c, "RENDU AUX ACTIONNAIRES", ['ok'], 80, 685)
    tuile(c, 70, 710, 940, 'ok', "Rachats d'actions au 4e trimestre (1,5 Md$ au 3e)", md(e(2.5), 1), "2,5 Md$", fond='F5F3EE')
    for j, l in enumerate(["Taux d'endettement = dette nette ÷ (dette nette + capitaux propres).",
                           "Cash de l'activité = hors variation du besoin en fonds de roulement.",
                           "Rachats d'actions : les actions rachetées sont annulées."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Source : TotalEnergies, résultats du 3e trimestre 2026. Dollars convertis au taux BCE du 27/11.", 1000)
    pied(cv, c, "Le pétrole cher remplit les caisses : la dette a fondu en un an et le groupe rachète "
         "davantage de ses propres actions.", 'site_balance', "Bilan|très solide", 1030)

# ---------- 7. dividende ----------
DV = [2.64, 2.81, 3.01, 3.22, 3.40]
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Par action, au titre de chaque exercice, en euros")
    carte(c, 40, 345, 1000, 430)
    graphique(c, [str(2021+i) for i in range(5)], DV, 90, 990, 700, 470, couleur=CL_GOLD, fmt_b=lambda v: fmt(v, 2), bw=110)
    text(c, "Versé en 4 fois. 2022 : + 1 € exceptionnel. 2026 : 2 acomptes de 0,90 € déjà décidés.", 70, 752, 'sb', 18, CL_GREY, 'l')
    rangee(c, 795, [('ok', "Hausse sur 4 ans", "+29" + NB + "%", "2,64 → 3,40 €"), ('ok', "Rendement ("+JOUR+")", fmt(3.40/P*100, 1)+NB+"%", "dividende 2025")])
    rangee(c, 901, [('neutre', "Distribution", "59" + NB + "%", "du bénéfice 2025"), ('neutre', "Prochain détachement", "31 déc.", "0,90 €")])
    pied(cv, c, "Le dividende monte chaque année depuis 2022, même quand le pétrole baisse. Les acomptes de 2026 sont en hausse de 5,9 %. "
         "Sur un compte-titres comme au PEA, ce sont des euros versés quatre fois par an.", 'site_tirelire', "4 versements|par an", 1030)

# ---------- 8. face à ses rivaux ----------
def s_rivaux(cv, c):
    titre_clair(c, "FACE À SES", "RIVAUX", "Trimestre juillet-septembre 2026")
    carte(c, 40, 345, 1000, 620)
    xs = [207, 540, 873]
    logo_plein(cv, 'TTE', xs[0]-55, 408, 110); logo_plein(cv, 'SHEL', xs[1]-45, 408, 90); logo_plein(cv, 'XOM', xs[2]-120, 408, 240)
    text(c, "BÉNÉFICE NET DU TRIMESTRE (MD€)", 80, 490, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["", "", ""], [e(8.263), e(12.057), e(15.4)], 40, 1040, 700, 530, couleur=CL_GOLD, fmt_b=lambda v: fmt(v), bw=150)
    for lab, vals, cols_, y in [("HAUSSE SUR UN AN", ["+124" + NB + "%", "+127" + NB + "%", "+105" + NB + "%"], [CL_GREEN]*3, 765),
                                ("BÉNÉFICE NET AJUSTÉ (MD€)", [fmt(e(9.097)), fmt(e(10.814)), fmt(e(17.505))], [CL_INK]*3, 865)]:
        text(c, lab, 80, y, 'xb', 21, CL_GREY, 'l', 1, 3)
        for x, vv, cc in zip(xs, vals, cols_): text(c, vv, x, y+48, 'k', 40, cc, 'c')
    src(c, "Ajusté = hors éléments exceptionnels (définitions propres à chaque groupe). Taux BCE du 27/11 : 1 € = 1,0957 $.", 995)
    src(c, "Sources : résultats publiés par TotalEnergies, Shell et ExxonMobil (29 et 30/10/2026).", 1019)
    pied(cv, c, "Même histoire chez les géants : bénéfices doublés grâce au raffinage et au gaz. TotalEnergies est le plus petit "
         "des trois, l'Américain ExxonMobil gagne presque deux fois plus.", 'site_longue_vue', "Tous|à la fête", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('barrel', "Le prix du pétrole", "Le Brent est passé de 69 $ à 97 $ en un an (moyennes du 3e trimestre)."),
                                     ('gas-station', "Les marges de raffinage", "33 $ par baril au 3e trimestre, contre 13,5 $ au 2e."),
                                     ('calendar-month-outline', "Les résultats annuels, début 2027", "Et le dividende 2026 complet.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, ces bénéfices records,", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "ça va durer ?", 540, 868, 'k', 46, CL_GOLD, 'c')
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
