"""Fiche entreprise n°11 : « Que vaut Air Liquide ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-12-08_fiche_essilorluxottica/carrousel.py. Chiffres et formules : sources.md.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "07/12"                    # date de clôture retenue
P = 195.00                        # clôture AI (€), Euronext Paris (record historique de clôture)
P_DEBUT = 145.69                  # clôture du 31/12/2025, ajustée des actions gratuites de juin 2026 (Zonebourse : +33,71 % à 194,80 €)
NA = 638.161486                   # actions composant le capital au 30/06/2026 (M), Air Liquide
R = 1.0865                        # taux BCE du 07/12/2026 : 1 € = 1,0865 $
CAP = NA*P/1000                   # capitalisation (Md€)
HAUSSE = round((P/P_DEBUT-1)*100) # variation depuis le 1er janvier (%)
BPA = 3518/NA                     # bénéfice net 2025 (3 518 M€) par action actuelle (€)
DIV = 3.70                        # dividende versé en mai 2026, avant l'attribution d'1 action gratuite pour 10 en juin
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
    logo_plein(cv, 'AI', 540-200, 330, 400)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "AIR LIQUIDE ?", 540, 600, 'k', 116, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "Record historique en bourse", 540, 772, 'k', 40, CL_INK, 'c')
    text(c, "+"+fmt(HAUSSE, 0)+NB+"% depuis janvier", 540, 846, 'k', 46, CL_GREEN, 'c')
    text(c, "Et 4 Md€ de rachats d'actions annoncés en octobre.", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('trending-up', 'Croissance'), ('cash-multiple', 'Rentabilité'), ('bank', 'Dividende'), ('account-group-outline', 'Rivaux')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|les comptes !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
ACT = [("Industriel marchand", 45.6, CL_TEAL), ("Grande industrie", 28.1, CL_NAVY), ("Santé", 16.4, '4F79A8'), ("Électronique", 9.9, 'BDBDBD')]
REG = [("Europe, Moyen-Orient, Afrique", 40.2, CL_TEAL), ("Amériques", 38.9, CL_NAVY), ("Asie-Pacifique", 20.9, '4F79A8')]
def barres_pct(c, rows, x, y, w, pas=74):
    for j, (lab, p, colr) in enumerate(rows):
        yy = y+j*pas; text(c, lab, x, yy, 'xb', 22, CL_INK, 'l'); text(c, fmt(p)+NB+'%', x+w, yy, 'k', 22, colr, 'r')
        rr(c, x, yy+18, w, 12, 6); col(c, 'EEEBE4'); c.fill(); rr(c, x, yy+18, max(w*p/100, 10), 12, 6); col(c, colr); c.fill()
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Gaz et services, 9 premiers mois de 2026 (20,5 Md€, 97 % des ventes)")
    carte(c, 40, 350, 1000, 200)
    logo_plein(cv, 'AI', 75, 450, 250)
    for j, l in enumerate(["Français, il produit et livre des gaz", "(oxygène, azote, hydrogène…) aux usines,", "aux hôpitaux et aux patients à domicile."]):
        text(c, l, 355, 400+j*50, 'sb', 27, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "PAR ACTIVITÉ", ['ok'], 80, 608); barres_pct(c, ACT, 80, 652, 420, 56)
    famille(c, "PAR RÉGION", ['ok'], 580, 608); barres_pct(c, REG, 580, 652, 420, 56)
    text(c, "Plus de 900 000", 580, 832, 'sb', 21, CL_GREY, 'l'); text(c, "actionnaires individuels.", 580, 860, 'sb', 21, CL_GREY, 'l')
    rangee(c, 905, [('neutre', "Cotée à", "Paris", "éligible PEA"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"Md€"), ('ok', "Cours ("+JOUR+")", fmt(P, 2)+NB+"€", "record")])
    src(c, "Source : Air Liquide, chiffre d'affaires du 3e trimestre 2026 (29/10/2026) ; cours AI (Euronext Paris).", 1030)
    pied(cv, c, "Près de la moitié des ventes vient des bouteilles et du vrac livrés aux artisans et aux usines (industriel marchand). "
         "Les gros sites reliés par canalisation pèsent un peu plus d'un quart.", 'loupe', "L'air,|ça rapporte", 1060)

# ---------- 3. croissance : CA annuel ----------
CA = [23.335, 29.934, 27.608, 27.058, 26.940]
def s_croissance(cv, c):
    titre_clair(c, "LA", "CROISSANCE", "Chiffre d'affaires annuel, en Md€")
    carte(c, 40, 345, 1000, 545)
    base = 770
    graphique(c, [str(2021+i) for i in range(5)], CA, 80, 1000, base, 470, couleur=CL_LIME, bw=120)
    gr = [None]+[t/p-1 for p, t in zip(CA, CA[1:])]; step = 920/5
    for i, gg in enumerate(gr):
        cx = 80+step*(i+.5)
        text(c, '–' if gg is None else ('+' if gg > 0 else '−')+fmt(abs(gg)*100, 0 if abs(gg) >= .01 else 1)+NB+'%', cx, base+62, 'xb', 21, CL_GREY if gg is None else (CL_GREEN if gg > 0 else CL_RED), 'c')
    text(c, "en petit : variation sur un an (publiée)", 80, 868, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ok', "Sur 4 ans", "+3,7" + NB + "%/an", ""), ('ok', "9 mois 2026", "+2,8" + NB + "%", "en comparable"), ('ok', "Électronique", "+8,1" + NB + "%", "sur 9 mois")])
    src(c, "Source : Air Liquide, résultats annuels et communiqué du 29/10/2026. Comparable = hors change, énergie et rachats.", 1030)
    pied(cv, c, "En 2022, les ventes ont gonflé avec la flambée de l'énergie, qu'Air Liquide refacture à ses gros clients, puis sont redescendues. "
         "À données comparables, elles progressent chaque année (de +2 % à +7 %).", 'court', "Lent mais|sûr", 1060)

# ---------- 4. d'où vient l'argent (flux du semestre) ----------
def s_flux(cv, c):
    logo_plein(cv, 'AI', 540-150, 214, 300)
    text(c, "1er SEMESTRE 2026", 540, 285, 'k', 50, CL_NAVY, 'c')
    text(c, "D'où vient l'argent, où il va", 540, 338, 'xb', 30, CL_INK, 'c')
    text(c, "Janvier à juin 2026, en milliards d'euros", 540, 376, 'sb', 22, CL_GREY, 'c')
    k = 31; X = [240, 440, 625, 810, 900]
    v = dict(am=5.225, eu=5.414, ap=2.768, it=0.420, ca=13.828, mb=8.875, cr=4.953, ex=2.893, ch=5.982, rn=1.823, im=1.070)
    L = etiquette; f = lambda x: fmt(x, 2); p = lambda x: '('+f(x)+')'
    N = {
     'eu': dict(x=X[0], y=470, v=v['eu'], c=CL_TEAL, rib=CL_TEAL_R, side='l', lab=L('Europe, Moyen-|Orient, Afrique', f(v['eu']), ['39 %'], CL_TEAL)),
     'am': dict(x=X[0], y=690, v=v['am'], c=CL_NAVY, rib='B9C6D6', side='l', lab=L('Amériques', f(v['am']), ['38 %'], CL_NAVY)),
     'ap': dict(x=X[0], y=900, v=v['ap'], c='4F79A8', rib='C3D0E2', side='l', lab=L('Asie-|Pacifique', f(v['ap']), ['20 %'], '4F79A8')),
     'it': dict(x=X[0], y=1080, v=v['it'], c='8C8C8C', rib='DDDDDD', side='l', lab=L('Ingénierie|et autres', f(v['it']), ['3 %'], CL_GREY)),
     'ca': dict(x=X[1], y=600, v=v['ca'], c=CL_INK, rib=CL_LIME_R, side='t', lab=L("Chiffre|d'affaires", f(v['ca']), ['+2,6 % en comparable'], CL_INK)),
     'mb': dict(x=X[2], y=540, v=v['mb'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L('Après|achats', f(v['mb']), ['64 % des ventes'], CL_GREEN)),
     'cr': dict(x=X[2], y=860, v=v['cr'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Achats (énergie,|gaz, matériel)', p(v['cr']), [], CL_RED)),
     'ex': dict(x=X[3], y=510, v=v['ex'], c=CL_GREEN, rib=CL_GREEN_R, side='t', lab=L("Résultat|opérationnel", f(v['ex']), ['21 % des ventes'], CL_GREEN)),
     'ch': dict(x=X[3], y=640, v=v['ch'], c=CL_RED, rib=CL_RED_R, side='b', lab=L('Charges', p(v['ch']), ['dont 2,56 de salaires', 'et 1,33 d\'amortissements'], CL_RED)),
     'rn': dict(x=X[4], y=480, v=v['rn'], c=CL_GREEN, rib=CL_GREEN_R, side='r', lab=L('Résultat|net', f(v['rn']), [], CL_GREEN, 23)),
     'im': dict(x=X[4], y=600, v=v['im'], c=CL_RED, rib=CL_RED_R, side='r', lab=L('Impôts', p(v['im']), ['frais financiers', 'et exceptionnel'], CL_RED, 21)),
    }
    links = [('eu', 'ca', v['eu'], CL_TEAL_R), ('am', 'ca', v['am'], 'B9C6D6'), ('ap', 'ca', v['ap'], 'C3D0E2'), ('it', 'ca', v['it'], 'DDDDDD'),
             ('ca', 'mb', v['mb']), ('ca', 'cr', v['cr']), ('mb', 'ex', v['ex']), ('mb', 'ch', v['ch']),
             ('ex', 'rn', v['rn']), ('ex', 'im', v['im'])]
    flux(c, N, links, k)
    source(c, "Source : Air Liquide, comptes du 1er semestre 2026", 1440, CX, 18); source(c, "(publiés le 28/07/2026). Résultat net part du groupe.", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [2572, 2759, 3078, 3306, 3518]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net part du groupe (M€) et marge nette, par année")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [str(y) for y in range(2021, 2026)], RN, 80, 1000, 690, 430, courbe=[x/y/10 for x, y in zip(RN, CA)], cbase=862, ctop=800,
              couleur=CL_GREEN, fmt_b=lambda v: fmt(v, 0))
    text(c, "Marge nette", 1000, 878, 'xb', 21, CL_TEAL, 'r')
    rangee(c, 905, [('ok', "Marge opérationnelle", "20,9" + NB + "%", "1er semestre 2026, +1 point"), ('ko', "PER ("+JOUR+")", fmt(P/BPA, 0), "bénéfice 2025 : "+fmt(BPA, 2)+" € par action")])
    src(c, "Source : Air Liquide, rapports annuels et comptes semestriels 2026. Bénéfice par action sur le nombre d'actions actuel.", 1030)
    pied(cv, c, "Le bénéfice monte chaque année depuis 2021, et la marge avec lui : 13 € pour 100 € de ventes en 2025. "
         "Le groupe vise encore un point de marge opérationnelle en plus en 2026, puis en 2027.", 'site_balance', "Réglé comme|une horloge", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Dette, cash et plan BEYOND (2026-2030)")
    carte(c, 40, 345, 1000, 625)
    famille(c, "BILAN", ['neutre', 'ok'], 80, 385)
    tuile(c, 70, 410, 460, 'neutre', "Dette nette (30/06/2026)", md(13.9), "8,4 fin 2025", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'ok', "Cash généré en 2025", md(6.9), "+4,8 % sur un an", fond='F5F3EE')
    famille(c, "ANNONCÉ LE 5 OCTOBRE", ['ok', 'neutre'], 80, 535)
    tuile(c, 70, 560, 460, 'ok', "Rachats d'actions", md(4, 0), "d'ici fin 2028", fond='F5F3EE')
    tuile(c, 550, 560, 460, 'neutre', "Capital à déployer", "> 40" + NB + "Md€", "de 2026 à 2030", fond='F5F3EE')
    famille(c, "RACHAT DU 1er SEMESTRE", ['neutre'], 80, 685)
    tuile(c, 70, 710, 940, 'neutre', "DIG Airgas, gaz industriels en Corée du Sud", "Finalisé", "en Asie-Pacifique", fond='F5F3EE')
    for j, l in enumerate(["Dette nette = dettes − trésorerie.",
                           "Cash généré = capacité d'autofinancement, avant investissements.",
                           "Rachat d'actions : chaque action restante pèse un peu plus."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Sources : Air Liquide, résultats annuels 2025, semestriels 2026 et communiqué du 29/10/2026.", 1000)
    pied(cv, c, "La dette a bondi de 5,5 Md€ en six mois avec le rachat de DIG Airgas et le dividende. "
         "Mais le groupe génère près de 7 Md€ de cash par an et lance 4 Md€ de rachats d'actions.", 'site_tirelire', "De quoi|voir venir", 1030)

# ---------- 7. dividende ----------
DV = [2.75, 2.90, 2.95, 3.20, 3.30, 3.70]
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Par action et par année de versement, en euros")
    carte(c, 40, 345, 1000, 430)
    graphique(c, [str(2021+i) for i in range(6)], DV, 90, 990, 700, 470, couleur=CL_GOLD, fmt_b=lambda v: fmt(v, 2), bw=100)
    text(c, "Montants versés, plus 1 action gratuite pour 10 en 2022, 2024 et 2026.", 70, 752, 'sb', 18, CL_GREY, 'l')
    rangee(c, 795, [('ok', "Hausse sur 5 ans", "+35" + NB + "%", "2,75 → 3,70 €"), ('neutre', "Rendement ("+JOUR+")", fmt(DIV/1.1/P*100, 1)+NB+"%", "3,70 € ÷ 1,1 (actions gratuites)")])
    rangee(c, 901, [('neutre', "Distribution", "61" + NB + "%", "du bénéfice 2025"), ('ok', "Prime de fidélité", "+10" + NB + "%", "au nominatif depuis 2 ans")])
    pied(cv, c, "Le dividende monte chaque année depuis 2021, et Air Liquide distribue en plus une action gratuite pour 10 tous les deux ans. "
         "Ceux qui gardent leurs actions au nominatif touchent 10 % de plus.", 'site_trophee', "Cadeau|bonus !", 1030)

# ---------- 8. face à ses rivaux ----------
def logo_txt(cv, c, key, cx, cy, h, nom, colr, size):
    """symbole + nom écrit en texte, centré sur cx"""
    im = Image.open(f'{D}/logos/{key}.png'); w_l = h*im.width/im.height; w = w_l+12+tw(c, nom, 'k', size); x = cx-w/2
    logo_plein(cv, key, x, cy, w_l); text(c, nom, x+w_l+12, cy+size*.36, 'k', size, colr, 'l')
def s_rivaux(cv, c):
    titre_clair(c, "FACE À SES", "RIVAUX", "Trimestre juillet-septembre 2026")
    carte(c, 40, 345, 1000, 620)
    xs = [207, 540, 873]
    logo_plein(cv, 'AI', xs[0]-115, 410, 230); logo_txt(cv, c, 'LIN', xs[1], 410, 40, "Linde", '00376B', 32); logo_txt(cv, c, 'APD', xs[2], 410, 44, "Air Products", '2E9B6E', 26)
    text(c, "CHIFFRE D'AFFAIRES DU TRIMESTRE (MD€)", 80, 470, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["", "", ""], [7.259, 9.404/R, 3.5556/R], 40, 1040, 700, 530, couleur=CL_GOLD, fmt_b=lambda v: fmt(v), bw=150)
    for lab, vals, cols_, y in [("CROISSANCE SUR UN AN (PUBLIÉE)", ["+10" + NB + "%", "+9" + NB + "%", "+12" + NB + "%"], [CL_GREEN]*3, 765),
                                ("MARGE OPÉRATIONNELLE", ["20,9" + NB + "%", "29,4" + NB + "%", "24,1" + NB + "%"], [CL_INK]*3, 865)]:
        text(c, lab, 80, y, 'xb', 21, CL_GREY, 'l', 1, 3)
        for x, vv, cc in zip(xs, vals, cols_): text(c, vv, x, y+48, 'k', 40, cc, 'c')
    src(c, "Marges : Air Liquide au 1er semestre 2026 ; Linde et Air Products ajustées, trimestre juillet-septembre.", 995)
    src(c, "Croissance avec rachats (DIG Airgas) et ventes d'actifs (Air Products). BCE du 07/12 : 1 € = 1,0865 $.", 1019)
    pied(cv, c, "Le leader mondial Linde vend un peu plus et reste nettement plus rentable. "
         "Air Liquide grignote l'écart : il vise un point de marge en plus chaque année jusqu'en 2027.", 'site_longue_vue', "Linde|devant", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('cash-refund', "Le rachat d'actions", "1 Md€ d'ici fin 2026, 4 Md€ d'ici fin 2028."),
                                     ('chip', "L'électronique, portée par les puces IA", "+12 % au 3e trimestre en comparable."),
                                     ('calendar-month-outline', "Les résultats annuels du 19 février", "Objectif 2026 : un point de marge en plus.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, tu as déjà reçu", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "des actions gratuites ?", 540, 868, 'k', 46, CL_GOLD, 'c')
    text(c, "Dis-le en commentaire", 540, 935, 'sb', 30, CL_GREY, 'c'); put_emoji(cv, '👇', 540, 985, 44)
    rr(c, 160, 1040, 760, 70, 35); col(c, CL_NAVY); c.fill(); text(c, "ENREGISTRE-LE POUR LES PROCHAINS RÉSULTATS", 540, 1075, 'xb', 24, WHITE, 'c'); put_emoji(cv, '📌', 935, 1072, 38)
    carte(c, 300, 1150, 650, 200, 22); logo(cv, 'PROFIL', 390, 1250, 120)
    text(c, "ABONNE-TOI", 470, 1205, 'k', 40, CL_GOLD, 'l'); text(c, "à Actions_Benefices", 470, 1252, 'xb', 26, CL_INK, 'l')
    text(c, "la bourse sans jargon,", 470, 1290, 'sb', 23, CL_GREY, 'l'); text(c, "chaque semaine", 470, 1320, 'sb', 23, CL_GREY, 'l'); put_emoji(cv, '🔔', 905, 1195, 40)
    coin(cv, 'salut_chapeau', 150, 1440, 260)
    text(c, "Je détiens des actions Air Liquide.", 540, 1462, 'xb', 21, CL_INK, 'c')
    mention_pedago(c, 1490, CL_GREY, 1)

SLIDES = [s_cover, s_identite, s_croissance, s_flux, s_rentab, s_solid, s_div, s_rivaux, s_fin]
LOGOS |= {'PROFIL'}
NS = len(SLIDES)
def render(i):
    """deux calques : le dessin cairo dessous, les images (logos, pictogrammes, Mister Coin, émojis) dessus"""
    im = Image.new('RGBA', (W, H), 0); s, c = surface()
    SLIDES[i](im, c); cv = fond_clair(); cv.alpha_composite(to_img(s)); cv.alpha_composite(im); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
