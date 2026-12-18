"""Carrousel « Les News » du 18/12/2026 : l'actualité des marchés du lundi 14 au jeudi 17 décembre.
Sélection de Nicolas (18/12, les six news proposées) : BCE, Paris et Wall Street, Aubay, Stellantis, budget 2027, introductions en bourse.
Fonds Gemini 1930 (fonds/, prompts dans prompts_gemini.md), gabarit lib/carrousel.py. Chiffres et sources : compte_rendu.md (mise à jour du 18/12).
usage : python3 prep_fonds.py puis python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *
LOGOS |= {'PROFIL', 'US', 'FR', 'EU', 'ANTH', 'STLA', 'GIB'}
import carrousel as _lib
_kpi0 = _lib.kpi
def kpi_logos(cv, rows, cx, cy, mood, w=860, h=380):
    """kpi du gabarit, plus un logo rond dans la plaque, à gauche du montant, pour les lignes à 6 champs (repris des News du 11/12)"""
    keys = [r[5] if len(r) > 5 else None for r in rows]
    if not any(keys): return _kpi0(cv, rows, cx, cy, mood, w, h)
    rows2 = []
    for r, k in zip(rows, keys):
        lab, val, sub, dv, dcol = r[:5]
        rows2.append((lab, (' '*6 + val) if k else val, sub, dv, dcol))
    _kpi0(cv, rows2, cx, cy, mood, w, h)
    rh = (h-30)/len(rows)
    for i, k in enumerate(keys):
        if k: logo(cv, k, cx-w/2+40+26, cy-h/2+15+rh*i+rh/2+20, 50)
_lib.kpi = kpi_logos

# ======================= DONNÉES (compte_rendu.md) =======================
R = 1.0711          # taux de référence BCE du jeudi 17/12/2026 (1 € = 1,0711 $)
def eur(usd): return usd/R
P = NB+'%'
# =========================================================================

TOP = [("EU", "La BCE remonte ses taux"), ("📈", "Paris plonge, Wall Street rebondit"),
       ("🔨", "Aubay : une offre à 80 € par action"), ("STLA", "Stellantis : usines à l'arrêt"),
       ("FR", "Budget 2027 : ce qui change"), ("🚢", "Bourse : l'année des géants")]
def pill_emoji(cv, s_, emo, cx, cy, size, esz):
    """pastille dorée avec l'émoji DANS la plaque, à droite du texte (retour du 07/12)"""
    s2, c2 = surface(); wt = tw(c2, s_, 'xb', size, 2); w = wt+60+esz+18
    rr(c2, cx-w/2, cy-size*.95, w, size*1.9, size*.95); col(c2, GD); c2.fill()
    text(c2, s_, cx-w/2+30+wt/2, cy, 'xb', size, INK, 'c', 1, 2); cv.alpha_composite(to_img(s2))
    put_emoji(cv, emo, cx+w/2-30-esz/2, cy-2, esz)
SITE = "actionsbenefices.com"
def mention_site(cv, c, y, size=27):
    s1 = "Retrouve plus de contenus sur "; w1 = tw(c, s1, 'sb', size); w2 = tw(c, SITE, 'xb', size); w = int(w1+w2+60+46)
    def dr(k, ww, hh):
        x = 30+46; text(k, s1, x, hh/2, 'sb', size, ICE, 'l', .95); text(k, SITE, x+w1, hh/2, 'xb', size, GD, 'l')
    tp(cv, w, 64, dr, 540, y, 'or', rx=.06, frost=14, dim=.5, bev=14)
    put_emoji(cv, '🌐', 540-w/2+30+18, y, 30)
def puce(cv, key, cx, cy, size):
    if key in LOGOS: logo(cv, key, cx, cy, size)
    else: put_emoji(cv, key, cx, cy, int(size*.8))

def s_cover(cv, c):
    text(c, "SEMAINE DU 14 AU 17 DÉCEMBRE 2026", 540, 240, 'sb', 27, ICE, 'c', .85, 4)
    glow_text(cv, "LES NEWS", 540, 360, 170, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    pill_emoji(cv, "LA BCE SERRE LA VIS", '🔩', 540, 500, 34, 44)
    n = len(TOP); rh = 60; ph = n*rh+14; y0 = 572
    def dr(k, w, h):
        for j, (e, s_) in enumerate(TOP):
            y = 7+rh*j+rh/2; text(k, s_, 104, y, 'xb', 28, WHITE, 'l', .97)
            if j: k.move_to(30, 7+rh*j); k.line_to(w-30, 7+rh*j); k.set_line_width(1.2); col(k, WHITE, .12); k.stroke()
    tp(cv, 880, ph, dr, 540, y0+ph/2, 'or', rx=.04, frost=14, dim=.62)
    for j, (e, s_) in enumerate(TOP): puce(cv, e, 540-440+58, y0+7+rh*j+rh/2, 42)
    bb = coin(cv, 'lit_journal_v2_titre', 235, 1512, 400); bulle_pres(c, "Mon Livret A|va remonter ?", bb, 32, .26)
    mention_site(cv, c, y0+ph+GAP)
    text(c, "SWIPE", 920, 1420, 'xb', 28, WHITE, 'r', .85, 4); put_emoji(cv, '👉', 965, 1418, 48)

TXT = {
 'bce_fait': f"Jeudi, la Banque centrale européenne relève ses taux d'un quart de point, pour la troisième fois de l'année. Objectif{NB}: freiner l'inflation, à 3,7{P} sur un an en novembre.",
 'bce_lect': f"Emprunter coûte un peu plus cher, épargner rapporte un peu plus, avec du retard. Un crédit à taux fixe déjà signé, lui, ne bouge pas.",
 'mk_fait': f"Le CAC 40 aligne cinq séances de baisse avant de rebondir jeudi. À Wall Street, les puces électroniques s'envolent{NB}: Nvidia prend près de 12{P} en un jour.",
 'mk_lect': f"Le Nasdaq, plein de valeurs technologiques, bouge plus fort que le Dow Jones, dans les deux sens.",
 'au_fait': f"Le groupe informatique CGI propose de racheter Aubay, une entreprise française de services numériques. Dirigeants et principaux actionnaires soutiennent l'offre.",
 'au_lect': f"C'est une OPA{NB}: l'acheteur paie plus que le cours, c'est la prime. L'action monte vers ce prix, rarement au-dessus, car l'offre peut encore échouer.",
 'st_fait': f"Le constructeur réduit sa production dans neuf usines nord-américaines début 2027 et arrête son usine de Melfi, en Italie, pendant près de deux mois.",
 'st_lect': f"Une action à 2,58{NB}€ n'est pas «{NB}pas chère{NB}» pour autant{NB}: ce qui compte, c'est ce que l'entreprise gagne par rapport à ce prix.",
 'bu_fait': f"Après plusieurs 49.3, le budget de l'État doit être adopté définitivement ce vendredi. Trois mesures qui touchent directement ton argent{NB}:",
 'bu_lect': f"Un barème relevé comme les prix évite de payer plus d'impôt juste parce que ton salaire a suivi l'inflation.",
 'ipo_fait': f"Selon EY, les introductions en bourse ont levé plus du double de 2025 dans le monde. Moins d'entreprises se lancent, mais ce sont des géantes.",
 'ipo_lect': f"Quand une action entre dans un grand indice, les ETF qui le copient doivent l'acheter, automatiquement.",
}

def s_bce(cv, c):
    sujet(cv, c, 1, 1, "LA BCE", "LES TAUX MONTENT", TXT['bce_fait'],
          [("TAUX DE DÉPÔT, JEUDI 17/12", f"2,75{P}", f"+0,25{NB}point, 3e hausse de 2026", None, OR, 'EU'),
           ("CRÉDIT IMMOBILIER SUR 20 ANS", f"3,80{P}", f"taux moyen de décembre (3,70{P} avant)", None, OR),
           ("LIVRET A AU 1ER FÉVRIER ?", f"2,5 À 2,6{P}", f"projection, 1,7{P} aujourd'hui", None, GR)],
          'orange', TXT['bce_lect'], 'site_tirelire', "Mon Livret A|va respirer ?", tsize=84, emo='EU', ch='auto')
def s_marches(cv, c):
    sujet(cv, c, 2, 2, "LES MARCHÉS", "LA TECH REPART", TXT['mk_fait'],
          [("CAC 40, JEUDI 17/12", f"8{NB}074,45", f"pts, −1,9{P} sur la semaine", f"+0,77{P}", GR, 'FR'),
           ("DOW JONES, JEUDI 17/12", f"48{NB}973,79", f"pts, stable sur la semaine", f"+2,21{P}", GR, 'US'),
           ("S&P 500, JEUDI 17/12", f"7{NB}196,60", f"pts, +1,85{P} sur la semaine", f"+3,19{P}", GR),
           ("NASDAQ, JEUDI 17/12", f"24{NB}420,18", f"pts, +3,53{P} sur la semaine", f"+4,14{P}", GR)],
          'bleu', TXT['mk_lect'], 'site_graphique', "Ascenseur|émotionnel !", glow='35D6FF', tsize=86, emo='📈', ch='auto')
def s_aubay(cv, c):
    sujet(cv, c, 3, 3, "AUBAY", "UNE OFFRE À 80 €", TXT['au_fait'],
          [("PRIX PROPOSÉ PAR CGI", f"80{NB}€", f"par action, prime de 42,6{P}", None, GD, 'GIB'),
           ("AUBAY, JEUDI 17/12", f"78,35{NB}€", "à la clôture, juste sous l'offre", f"+39,66{P}", GR),
           ("VALEUR DE L'OPÉRATION", f"≈{NB}1{NB}Md€", "finalisation visée mi-2027", None, GD)],
          'or', TXT['au_lect'], 'etoiles', "80 € ?|Adjugé !", tsize=86, emo='🔨', ch='auto')
def s_stellantis(cv, c):
    sujet(cv, c, 4, 4, "STELLANTIS", "USINES À L'ARRÊT", TXT['st_fait'],
          [("STELLANTIS, MERCREDI 16/12", f"2,58{NB}€", "après l'arrêt de Melfi", f"−8,99{P}", RD, 'STLA'),
           ("DEPUIS JANVIER", f"−73{P}", "selon MoneyVox", None, RD),
           ("VENTES AUX ÉTATS-UNIS", f"−19{P}", "en novembre, sur un an", None, RD)],
          'bleu', TXT['st_lect'], 'sueur', "Ça cale…", glow='35D6FF', tsize=86, emo='STLA', ch='auto')
def s_budget(cv, c):
    sujet(cv, c, 5, 5, "BUDGET 2027", "CE QUI CHANGE", TXT['bu_fait'],
          [("DONS EN FAMILLE EXONÉRÉS", f"70{NB}000{NB}€", f"en 2027, en plus de 100{NB}000{NB}€ par enfant", None, GR, 'FR'),
           ("ASSURANCE-VIE", f"152{NB}500{NB}€", "abattement par bénéficiaire maintenu", None, GD),
           ("BARÈME DE L'IMPÔT", f"+2,2{P}", "relevé comme l'inflation de 2026", None, GD)],
          'or', TXT['bu_lect'], 'site_balance', "Je note,|je note !", tsize=86, emo='FR', ch='auto')
def s_ipo(cv, c):
    sujet(cv, c, 6, 6, "INTRODUCTIONS EN BOURSE", "L'ANNÉE DES GÉANTS", TXT['ipo_fait'],
          [("LEVÉS EN 2026 (AU 10/12)", f"≈{NB}{fmt(eur(410.3), 0)}{NB}Md€", f"(410,3{NB}Md$), +119{P} sur un an", None, GR),
           ("ANTHROPIC, NOVEMBRE", f"≈{NB}{fmt(eur(81.3), 1)}{NB}Md€", f"(81,3{NB}Md$) levés à New York", None, GD, 'ANTH'),
           ("NASDAQ-100, LUNDI 21/12", "ENTRÉE", f"d'Anthropic, 12{NB}Md$ d'achats attendus", None, CY)],
          'bleu', TXT['ipo_lect'], 'site_saut_joie', "Tout le monde|à bord !", glow='35D6FF', tsize=84, emo='🚢', ch='auto')
def s_fin(cv, c):
    glow_text(cv, "ET TOI,", 540, 300, 110, top='FFFFFF', bottom='CFF4FF', glow='35D6FF', ga=.5, reflect=False)
    for j, l in enumerate(["LA HAUSSE DES TAUX,", "BONNE OU MAUVAISE", "NOUVELLE POUR", "TON PORTE-MONNAIE ?"]):
        glow_text(cv, l, 540, 410+j*88, 72, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    tp(cv, 440, 120, lambda k, w, h: None, 540, 795, 'bleu', rx=.12, frost=14, dim=.5)
    text(c, "Dis-le en commentaire", 540, 770, 'sb', 34, ICE, 'c', .85); put_emoji(cv, '👇', 540, 822, 46)
    pill_emoji(cv, "ENREGISTRE-LE POUR LA SEMAINE PROCHAINE", '📌', 540, 900, 30, 38)
    mention_site(cv, c, 985); bloc_abonne(cv, c, 1150); coin(cv, 'salut_chapeau', 540, 1452, 195); mention_pedago(c)

SLIDES = [s_cover, s_bce, s_marches, s_aubay, s_stellantis, s_budget, s_ipo, s_fin]
FONDS = ['couverture', 'bce_pont', 'escalators', 'encheres', 'usine', 'notaire', 'paquebots', 'couverture']
NS = len(SLIDES)
def render(i):
    cv = fond(FONDS[i]).copy(); s, c = surface()
    SLIDES[i](cv, c); cv.alpha_composite(to_img(s)); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
