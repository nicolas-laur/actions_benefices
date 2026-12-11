"""Fiche entreprise n°13 : « Que vaut DBV Technologies ? » (cours : paramètres du jour ci-dessous), 9 diapos, thème clair, livrée en 4:5 seulement.
Modèle : episodes/2026-12-10_fiche_aramis/carrousel.py. Biotech sans ventes : la diapo croissance devient l'essai clinique, la diapo rivaux les traitements.
DBV publie en dollars : montants convertis en euros au taux BCE du jour retenu, dollars en petit. Chiffres et formules : sources.md.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *

# ---------- paramètres du jour (seul bloc à changer pour mettre la fiche à jour ; voir sources.md, section 0) ----------
JOUR = "10/12"                    # date de clôture retenue
P = 1.487                         # clôture DBV (€), Euronext Paris (Zonebourse)
P_DEBUT = 3.38                    # clôture du 31/12/2025, déduite de la variation depuis le 1er janvier (Zonebourse : −56,01 % à 1,487 €)
NA = 314.388807                   # actions composant le capital au 31/08/2026 (M), DBV (dernier relevé trouvé)
R = 1.0855                        # taux BCE du 10/12/2026 : 1 € = 1,0855 $
CAP = NA*P                        # capitalisation (M€)
HAUSSE = round((P/P_DEBUT-1)*100) # variation depuis le 1er janvier (%)
def e(usd): return usd/R          # millions de dollars → millions d'euros
def mn(x, d=1): return fmt(x, d)+NB+'M€'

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
    logo_plein(cv, 'DBV', 540-55, 300, 110)
    text(c, "QUE VAUT", 540, 470, 'k', 128, CL_INK, 'c'); text(c, "DBV TECHNOLOGIES ?", 540, 600, 'k', 84, CL_GOLD, 'c')
    carte(c, 90, 700, 900, 300)
    text(c, "Son patch anti-allergie devant la FDA", 540, 772, 'k', 38, CL_INK, 'c')
    text(c, fmt(HAUSSE, 0).replace('-', '−')+NB+"% depuis janvier", 540, 846, 'k', 46, CL_RED, 'c')
    text(c, "Décision des autorités américaines le 29 septembre 2027.", 540, 914, 'sb', 27, CL_GREY, 'c')
    text(c, "Que disent vraiment ses comptes ?", 540, 952, 'sb', 27, CL_GREY, 'c')
    for j, (pc, t) in enumerate([('flask-outline', 'Essai'), ('cash-multiple', 'Trésorerie'), ('bank', 'Dividende'), ('account-group-outline', 'Concurrence')]):
        x = 180+j*240; picto(cv, pc, x, 1080, 54, CL_TEAL); text(c, t, x, 1135, 'xb', 24, CL_INK, 'c')
    bb = coin(cv, 'lit_journal_v2_titre', 250, 1500, 400); bulle_pres(c, "On ouvre|les comptes !", bb, 30, .28, bg=CL_NAVY, fg=WHITE)
    text(c, "SWIPE", 905, 1440, 'xb', 28, CL_INK, 'r', .8, 4); put_emoji(cv, '👉', 935, 1438, 44)

# ---------- 2. carte d'identité ----------
def s_identite(cv, c):
    titre_clair(c, "CARTE", "D'IDENTITÉ", "Biotech française, cotée depuis 2012")
    carte(c, 40, 350, 1000, 200)
    logo_plein(cv, 'DBV', 90, 450, 140)
    for j, l in enumerate(["Basée à Châtillon (92), elle a mis au point", "un patch qui habitue peu à peu la peau", "des enfants allergiques à l'arachide."]):
        text(c, l, 300, 400+j*50, 'sb', 27, CL_INK, 'l')
    carte(c, 40, 570, 1000, 315)
    famille(c, "SON PRODUIT : LE PATCH VIASKIN", ['neutre', 'neutre'], 80, 608)
    for j, (pc, t, s_) in enumerate([('file-document-check-outline', "4 à 7 ans : dossier accepté par la FDA", "le 30/11/2026, décision attendue le 29/09/2027"),
                                     ('baby-face-outline', "1 à 3 ans : dossier à déposer en 2027", "dépôt en plusieurs fois discuté avec la FDA"),
                                     ('cash-multiple', "Aucune vente pour l'instant", "rien n'est autorisé à la vente")]):
        y = 665+j*72; picto(cv, pc, 100, y, 40, CL_TEAL); text(c, t, 140, y-12, 'xb', 25, CL_INK, 'l'); text(c, s_, 140, y+18, 'sb', 20, CL_GREY, 'l')
    rangee(c, 905, [('neutre', "Cotée à", "Paris", "et au Nasdaq"), ('neutre', "Capitalisation", "≈"+NB+fmt(CAP, 0)+NB+"M€"), ('ko', "Cours ("+JOUR+")", fmt(P, 3)+NB+"€", "3,38 € fin 2025")])
    src(c, "Sources : DBV Technologies, communiqués du 28/10 et du 30/11/2026 ; cours DBV (Euronext Paris).", 1030)
    pied(cv, c, "DBV n'a qu'un produit, encore en attente d'autorisation. Toute sa valeur dépend donc "
         "de la réponse de la FDA, l'autorité américaine du médicament.", 'loupe', "Tout sur|un patch", 1060)

# ---------- 3. l'essai clinique (à la place de la croissance) ----------
def s_essai(cv, c):
    titre_clair(c, "L'ESSAI", "CLINIQUE", "Phase 3 VITESSE, enfants de 4 à 7 ans, 12 mois de patch")
    carte(c, 40, 345, 1000, 545)
    text(c, "PART D'ENFANTS « RÉPONDEURS » AU BOUT D'UN AN", 80, 395, 'xb', 21, CL_GREY, 'l', 1, 3)
    graphique(c, ["Patch Viaskin", "Patch placebo"], [46.6, 14.8], 140, 940, 770, 480, couleur=CL_LIME, fmt_b=lambda v: fmt(v)+NB+'%', bw=220)
    text(c, "Répondeur : passe de 30 mg ou moins à au moins 300 mg de protéine tolérée (ou de 100 à 600 mg).", 80, 850, 'sb', 19, CL_GREY, 'l')
    rangee(c, 905, [('ok', "Enfants suivis", "654", "dans 86 centres"), ('ok', "Écart", "+31,8" + NB + "pts", "seuil visé : 15"), ('ok', "Objectif", "Atteint", "16/12/2025")])
    src(c, "Source : DBV Technologies, résultats de VITESSE (16/12/2025). Placebo = patch sans arachide.", 1030)
    pied(cv, c, "Près d'un enfant sur deux tolère nettement plus d'arachide après un an de patch, contre un sur sept "
         "avec un faux patch. C'est ce résultat que la FDA examine.", 'site_graphique', "Essai|réussi", 1060)

# ---------- 4. où va l'argent (flux des 9 mois) ----------
def s_flux(cv, c):
    logo_plein(cv, 'DBV', 540-40, 252, 80)
    text(c, "9 PREMIERS MOIS 2026", 540, 340, 'k', 50, CL_NAVY, 'c')
    text(c, "D'où vient l'argent, où il va", 540, 390, 'xb', 30, CL_INK, 'c')
    text(c, "Janvier à septembre 2026, en millions d'euros", 540, 426, 'sb', 22, CL_GREY, 'c')
    k = 3.6; X = [250, 480, 700]
    v = dict(pe=e(163.3), ci=e(3.1), dp=e(166.4), rd=e(111.6), ga=e(39.1), sm=e(15.7))
    L = etiquette; f = lambda x: fmt(x, 1); p = lambda x: '('+f(x)+')'
    N = {
     'pe': dict(x=X[0], y=560, v=v['pe'], c=CL_RED, rib=CL_RED_R, side='l', lab=L("Perte|d'exploitation", f(v['pe']), ['comblée par', 'la trésorerie'], CL_RED)),
     'ci': dict(x=X[0], y=1125, v=v['ci'], c=CL_GREEN, rib=CL_GREEN_R, side='l', lab=L("Crédit d'impôt|recherche…", f(v['ci']), [], CL_GREEN, 22)),
     'dp': dict(x=X[1], y=560, v=v['dp'], c=CL_INK, rib='DDDDDD', side='t', lab=L("Dépenses", f(v['dp']), ['166,4 M$'], CL_INK)),
     'rd': dict(x=X[2], y=530, v=v['rd'], c=CL_RED, rib=CL_RED_R, side='r', lab=L("Recherche,|essais,|fabrication", p(v['rd']), ['67 % des dépenses'], CL_RED)),
     'ga': dict(x=X[2], y=925, v=v['ga'], c='B04A4E', rib='E4BDBE', side='r', lab=L("Frais|généraux", p(v['ga']), [], 'B04A4E')),
     'sm': dict(x=X[2], y=1080, v=v['sm'], c='D27C5A', rib='F0CDBE', side='r', lab=L("Préparation|du lancement", p(v['sm']), [], 'D27C5A', 23)),
    }
    links = [('pe', 'dp', v['pe'], CL_RED_R), ('ci', 'dp', v['ci'], CL_GREEN_R),
             ('dp', 'rd', v['rd']), ('dp', 'ga', v['ga']), ('dp', 'sm', v['sm'])]
    flux(c, N, links, k)
    carte(c, 470, 1185, 550, 140, 20)
    text(c, "Avec les intérêts de la trésorerie :", 745, 1222, 'sb', 23, CL_INK, 'c')
    text(c, "perte nette de "+mn(e(162.5)), 745, 1264, 'k', 30, CL_RED, 'c'); text(c, "(162,5 M$)", 745, 1300, 'sb', 21, CL_GREY, 'c')
    source(c, "Source : DBV Technologies, comptes au 30/09/2026 (28/10/2026).", 1440, CX, 18); source(c, "Taux BCE du 10/12 : 1 € = 1,0855 $.", 1462, CX, 18)
    text(c, "Mise en page inspirée de App Economy Insights (How They Make Money)", 600, 1488, 'sb', 17, CL_GREY, 'c')
    coin(cv, 'site_calculatrice', 115, 1450, 240)

# ---------- 5. rentabilité ----------
RN = [-e(x) for x in (97.8, 96.3, 72.7, 113.9, 147.0, 162.5)]
def s_rentab(cv, c):
    titre_clair(c, "LA", "RENTABILITÉ", "Résultat net par année, en millions d'euros")
    carte(c, 40, 345, 1000, 545)
    graphique(c, [""]*6, RN, 70, 1010, 810, 470, couleur=CL_GREEN, bw=100, fmt_b=lambda v: '−'+fmt(abs(v), 0), hachure=(5,))
    for i, l in enumerate(["2021", "2022", "2023", "2024", "2025", "9 mois 2026"]): text(c, l, 70+940/6*(i+.5), 445, 'sb', 22, CL_GREY, 'c')
    text(c, "En dollars : −97,8 / −96,3 / −72,7 / −113,9 / −147,0 / −162,5 M$.", 80, 875, 'sb', 18, CL_GREY, 'l')
    rangee(c, 905, [('ko', "3e trimestre 2026", "−"+mn(e(64.5)), "deux fois plus qu'un an avant"), ('ko', "Ventes", "0" + NB + "€", "aucun produit autorisé")])
    src(c, "Source : DBV Technologies, résultats annuels 2021 à 2025 et comptes au 30/09/2026 (normes américaines).", 1030)
    pied(cv, c, "Une biotech sans produit perd de l'argent chaque année : elle paie ses essais avant de pouvoir vendre. "
         "Les pertes grossissent à l'approche du lancement espéré.", 'sceptique', "Ça coûte|cher", 1060)

# ---------- 6. solidité ----------
def s_solid(cv, c):
    titre_clair(c, "LA", "SOLIDITÉ", "Trésorerie au 30/09/2026 et actions émises")
    carte(c, 40, 345, 1000, 625)
    famille(c, "TRÉSORERIE", ['ok', 'ko'], 80, 385)
    tuile(c, 70, 410, 460, 'ok', "Argent disponible", mn(e(165.7), 0), "165,7 M$", fond='F5F3EE')
    tuile(c, 550, 410, 460, 'ko', "Dépensé en 9 mois", mn(e(159.4), 0), "159,4 M$", fond='F5F3EE')
    famille(c, "AUTONOMIE", ['ko'], 80, 535)
    tuile(c, 70, 560, 940, 'ko', "Activité financée jusqu'au", "3e trimestre 2027", "décision de la FDA le 29/09/2027", fond='F5F3EE')
    famille(c, "NOMBRE D'ACTIONS", ['ko'], 80, 685)
    tuile(c, 70, 710, 940, 'ko', "103 millions fin novembre 2024 → 314 millions fin août 2026", "×" + NB + "3", "en 21 mois", fond='F5F3EE')
    for j, l in enumerate(["Autonomie = combien de temps le cash tient au rythme actuel.", "Doute sur la continuité de l'activité, écrit par DBV dans ses comptes.",
                           "Nouvelles actions vendues : chaque action pèse moins."]):
        text(c, l, 80, 855+j*40, 'sb', 23, CL_GREY, 'l')
    src(c, "Sources : DBV Technologies, comptes au 30/09/2026 ; nombre d'actions publié chaque mois (AMF).", 1000)
    pied(cv, c, "La trésorerie tient jusqu'à la décision de la FDA, pas beaucoup plus. Pour financer ses essais, "
         "DBV a déjà triplé son nombre d'actions : chaque actionnaire possède une plus petite part.", 'sueur', "Ça va être|serré", 1030)

# ---------- 7. dividende ----------
def s_div(cv, c):
    titre_clair(c, "LE", "DIVIDENDE", "Par action")
    carte(c, 40, 345, 1000, 430)
    text(c, "0" + NB + "€", 540, 520, 'k', 150, CL_GOLD, 'c')
    text(c, "Pas de bénéfice, donc pas de dividende.", 540, 640, 'xb', 30, CL_INK, 'c')
    text(c, "Tout l'argent levé auprès des actionnaires sert", 540, 695, 'sb', 24, CL_GREY, 'c')
    text(c, "aux essais et à la préparation du lancement.", 540, 730, 'sb', 24, CL_GREY, 'c')
    rangee(c, 795, [('ko', "Rendement ("+JOUR+")", "0" + NB + "%", ""), ('ko', "Perte sur 9 mois", "−"+mn(e(162.5), 0), "162,5 M$")])
    rangee(c, 901, [('ok', "Action française", "PEA", "éligible"), ('neutre', "Aussi cotée au", "Nasdaq", "sous forme d'ADS")])
    pied(cv, c, "Ici, l'actionnaire ne touche rien : il parie sur l'autorisation du patch et sur ses ventes futures. "
         "Ce pari n'a rien de garanti.", 'site_parapluie', "Rien|pour l'instant", 1030)

# ---------- 8. face aux traitements existants ----------
def s_rivaux(cv, c):
    titre_clair(c, "FACE AUX", "TRAITEMENTS", "Allergie à l'arachide, aux États-Unis")
    carte(c, 40, 345, 1000, 620)
    cols = [(207, 'bandage', "Viaskin", "DBV", "Patch sur la peau", "En attente", CL_GOLD, "décision 29/09/2027"),
            (540, 'pill', "Palforzia", "Stallergenes Greer", "Poudre à avaler", "Arrêté", CL_RED, "le 31/07/2026"),
            (873, 'needle', "Xolair", "Roche et Novartis", "Piqûre", "Autorisé", CL_GREEN, "depuis 2024")]
    for x, pc, nom, lab, mode, st, colst, quand in cols:
        picto(cv, pc, x, 430, 70, CL_NAVY); text(c, nom, x, 512, 'k', 38, CL_INK, 'c'); text(c, lab, x, 550, 'sb', 21, CL_GREY, 'c')
        text(c, mode, x, 665, 'xb', 25, CL_INK, 'c')
        text(c, st, x, 795, 'k', 40, colst, 'c'); text(c, quand, x, 835, 'sb', 21, CL_GREY, 'c')
    text(c, "COMMENT ÇA SE PREND", 80, 615, 'xb', 21, CL_GREY, 'l', 1, 3)
    text(c, "STATUT AUPRÈS DE LA FDA", 80, 740, 'xb', 21, CL_GREY, 'l', 1, 3)
    text(c, "Xolair n'est pas une immunothérapie : il limite les réactions en cas d'exposition accidentelle.", 80, 905, 'sb', 18, CL_GREY, 'l')
    src(c, "Sources : DBV (30/11/2026) ; Stallergenes Greer (arrêt de Palforzia) ; FDA (Xolair, février 2024).", 995)
    pied(cv, c, "Depuis l'arrêt de Palforzia, plus aucune immunothérapie contre l'arachide n'est autorisée aux États-Unis. "
         "Si la FDA dit oui, le patch de DBV serait la seule pour les 4-7 ans.", 'site_longue_vue', "La place|est libre", 1050)

# ---------- 9. ce qu'il faut surveiller ----------
def s_fin(cv, c):
    titre_clair(c, "CE QU'IL FAUT", "SURVEILLER", None)
    carte(c, 40, 320, 1000, 420)
    for j, (pc, t, s_) in enumerate([('file-document-check-outline', "La lettre du « 74e jour » de la FDA", "Prochaine étape de l'examen du dossier 4-7 ans."),
                                     ('timer-sand', "La trésorerie, à chaque trimestre", "Financée jusqu'au 3e trimestre 2027."),
                                     ('calendar-month-outline', "La décision de la FDA, le 29/09/2027", "Puis le dossier des 1-3 ans, prévu en 2027.")]):
        y = 400+j*120; picto(cv, pc, 110, y+6, 50, CL_TEAL); text(c, t, 160, y-10, 'xb', 31, CL_INK, 'l'); text(c, s_, 160, y+30, 'sb', 24, CL_GREY, 'l')
    text(c, "Et toi, tu miserais sur", 540, 810, 'k', 46, CL_INK, 'c'); text(c, "une biotech avant la FDA ?", 540, 868, 'k', 46, CL_GOLD, 'c')
    text(c, "Dis-le en commentaire", 540, 935, 'sb', 30, CL_GREY, 'c'); put_emoji(cv, '👇', 540, 985, 44)
    rr(c, 160, 1040, 760, 70, 35); col(c, CL_NAVY); c.fill(); text(c, "ENREGISTRE-LE POUR LA DÉCISION DE LA FDA", 540, 1075, 'xb', 24, WHITE, 'c'); put_emoji(cv, '📌', 935, 1072, 38)
    carte(c, 300, 1150, 650, 200, 22); logo(cv, 'PROFIL', 390, 1250, 120)
    text(c, "ABONNE-TOI", 470, 1205, 'k', 40, CL_GOLD, 'l'); text(c, "à Actions_Benefices", 470, 1252, 'xb', 26, CL_INK, 'l')
    text(c, "la bourse sans jargon,", 470, 1290, 'sb', 23, CL_GREY, 'l'); text(c, "chaque semaine", 470, 1320, 'sb', 23, CL_GREY, 'l'); put_emoji(cv, '🔔', 905, 1195, 40)
    coin(cv, 'salut_chapeau', 150, 1440, 260)
    mention_pedago(c, 1480, CL_GREY, 1)

SLIDES = [s_cover, s_identite, s_essai, s_flux, s_rentab, s_solid, s_div, s_rivaux, s_fin]
LOGOS |= {'PROFIL'}
NS = len(SLIDES)
def render(i):
    """deux calques : le dessin cairo dessous, les images (logos, pictogrammes, Mister Coin, émojis) dessus"""
    im = Image.new('RGBA', (W, H), 0); s, c = surface()
    SLIDES[i](im, c); cv = fond_clair(); cv.alpha_composite(to_img(s)); cv.alpha_composite(im); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
