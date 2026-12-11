"""Carrousel « Les News » du 11/12/2026 : l'actualité des marchés du lundi 7 au jeudi 10 décembre.
Sélection de Nicolas (11/12) : cybersécurité, bitcoin et cryptographie (une de la semaine), la Fed, le jeudi rouge, Nvidia, Ubisoft.
Fonds Gemini 1930 (fonds/, prompts dans prompts_gemini.md), gabarit lib/carrousel.py. Chiffres et sources : compte_rendu.md (mise à jour du 11/12).
usage : python3 prep_fonds.py puis python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *
LOGOS |= {'PROFIL', 'NVDA', 'US', 'FR', 'BTC', 'UBI'}
import carrousel as _lib
_kpi0 = _lib.kpi
def kpi_logos(cv, rows, cx, cy, mood, w=860, h=380):
    """kpi du gabarit, plus un logo rond dans la plaque, à gauche du montant, pour les lignes à 6 champs (retour du 25/11 : logos dans le verre)"""
    keys = [r[5] if len(r) > 5 else None for r in rows]
    if not any(keys): return _kpi0(cv, rows, cx, cy, mood, w, h)
    rows2 = []
    for r, k in zip(rows, keys):
        lab, val, sub, dv, dcol = r[:5]
        rows2.append((lab, (' '*6 + val) if k else val, sub, dv, dcol))   # 6 espaces : avec 3, le logo mangeait le premier caractère (« ≈ », « 4 », « 1 »)
    _kpi0(cv, rows2, cx, cy, mood, w, h)
    rh = (h-30)/len(rows)
    for i, k in enumerate(keys):
        if k: logo(cv, k, cx-w/2+40+26, cy-h/2+15+rh*i+rh/2+20, 50)
_lib.kpi = kpi_logos

# ======================= DONNÉES (compte_rendu.md) =======================
R = 1.0855          # taux de référence BCE du jeudi 10/12/2026 (1 € = 1,0855 $)
def eur(usd): return usd/R
def e2(usd): return f"{fmt(eur(usd), 2)}{NB}€"
def e0(usd): return f"{fmt(eur(usd), 0)}{NB}€"
P = NB+'%'
# =========================================================================

TOP = [("BTC", "Bitcoin : l'IA fait trembler le chiffrement"), ("US", "La Fed remonte encore ses taux"),
       ("📉", "Jeudi rouge à Wall Street et à Paris"), ("NVDA", "Nvidia : rapport en retard, patron à 1 $"),
       ("UBI", "Ubisoft s'envole avec Tencent")]
def pill_emoji(cv, s_, emo, cx, cy, size, esz):
    """pastille dorée avec l'émoji DANS la plaque, à droite du texte (retour du 07/12) ; la pastille est posée sur la toile avant l'émoji, sinon elle le recouvre"""
    s2, c2 = surface(); wt = tw(c2, s_, 'xb', size, 2); w = wt+60+esz+18
    rr(c2, cx-w/2, cy-size*.95, w, size*1.9, size*.95); col(c2, GD); c2.fill()
    text(c2, s_, cx-w/2+30+wt/2, cy, 'xb', size, INK, 'c', 1, 2); cv.alpha_composite(to_img(s2))
    put_emoji(cv, emo, cx+w/2-30-esz/2, cy-2, esz)
SITE = "actionsbenefices.com"
VIDEOS = {   # rappels vers nos contenus (demande de Nicolas, 11/12) : titres exacts des publications
 'crypto': ("NOTRE VIDÉO DU 09/12", "« L'IA a cassé le chiffrement d'Internet ? »"),
 'ubi': ("NOTRE VIDÉO DU 05/11", "« Ubisoft : −95 % en bourse, que s'est-il passé ? »"),
 'nvda': ("NOTRE FICHE DU 22/11", "« Que vaut Nvidia après −14 % ? »"),
}
def rappel(cv, c, y, key, w=860, h=92):
    """bandeau de verre « à revoir » sous l'encadré de lecture : pictogramme 🎬, date en petites capitales, titre de la publication"""
    lab, titre = VIDEOS[key]
    def dr(k, ww, hh):
        text(k, lab, 84, 30, 'xb', 21, CY2, 'l', .95, 3)
        text(k, titre, 84, 64, 'b', 27, WHITE, 'l', .97)
    tp(cv, w, h, dr, 540, y+h/2, 'bleu', rx=.03, ry=0, bev=14)
    put_emoji(cv, '🎬', 540-w/2+50, y+h/2, 34)
    return y+h
def lect_rappel(lect, key):
    """extra de sujet() : l'encadré de lecture puis le rappel vidéo (lect passé à None dans sujet)"""
    def ex(cv, c, y):
        hl = hauteur(lect); texte(cv, lect, y+hl/2, '💡'); y2 = rappel(cv, c, y+hl+32, key)
        assert 1505-max(220, min(370, 1505-(y2+GAP)-30)) > y2+10, ('Mister Coin mord sur le rappel', key, y2)
        return y2
    return ex
def mention_site(cv, c, y, size=27):
    """« Retrouve plus de contenus sur actionsbenefices.com » sur une plaque de verre sombre (couverture et dernière diapo)"""
    s1 = "Retrouve plus de contenus sur "; w1 = tw(c, s1, 'sb', size); w2 = tw(c, SITE, 'xb', size); w = int(w1+w2+60+46)
    def dr(k, ww, hh):
        x = 30+46; text(k, s1, x, hh/2, 'sb', size, ICE, 'l', .95); text(k, SITE, x+w1, hh/2, 'xb', size, GD, 'l')
    tp(cv, w, 64, dr, 540, y, 'or', rx=.06, frost=14, dim=.5, bev=14)
    put_emoji(cv, '🌐', 540-w/2+30+18, y, 30)

def puce(cv, key, cx, cy, size):
    if key in LOGOS: logo(cv, key, cx, cy, size)
    else: put_emoji(cv, key, cx, cy, int(size*.8))

def s_cover(cv, c):
    text(c, "SEMAINE DU 7 AU 10 DÉCEMBRE 2026", 540, 240, 'sb', 27, ICE, 'c', .85, 4)
    glow_text(cv, "LES NEWS", 540, 360, 170, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    pill_emoji(cv, "L'IA FAIT TREMBLER LE BITCOIN", '🔐', 540, 500, 34, 44)
    n = len(TOP); rh = 64; ph = n*rh+14; y0 = 576
    def dr(k, w, h):
        for j, (e, s_) in enumerate(TOP):
            y = 7+rh*j+rh/2; text(k, s_, 104, y, 'xb', 28, WHITE, 'l', .97)
            if j: k.move_to(30, 7+rh*j); k.line_to(w-30, 7+rh*j); k.set_line_width(1.2); col(k, WHITE, .12); k.stroke()
    tp(cv, 880, ph, dr, 540, y0+ph/2, 'or', rx=.04, frost=14, dim=.62)
    for j, (e, s_) in enumerate(TOP): puce(cv, e, 540-440+58, y0+7+rh*j+rh/2, 44)
    bb = coin(cv, 'lit_journal_v2_titre', 235, 1512, 400); bulle_pres(c, "SAPRISTI !|L'IA crochète les serrures ?!", bb, 32, .26)
    mention_site(cv, c, 975)
    text(c, "SWIPE", 920, 1420, 'xb', 28, WHITE, 'r', .85, 4); put_emoji(cv, '👉', 965, 1418, 48)

TXT = {
 'cy_fait': f"Anthropic et OpenAI confirment des faiblesses dans une partie du chiffrement d'Internet. Rien n'est cassé publiquement, mais tout le monde change ses serrures.",
 'cy_lect': f"Ce ne sont pas les réseaux qui cèdent mais les clés exposées{NB}: d'où les plans de migration.",
 'fed_fait': f"Mercredi, la banque centrale américaine relève son taux d'un quart de point, à l'unanimité. Elle prévoit deux nouvelles hausses en 2027 et aucune baisse avant 2028.",
 'fed_lect': f"Argent plus cher à emprunter{NB}: les entreprises investissent moins et les placements sans risque rapportent plus. La bourse devient moins attirante.",
 'ws_fait': f"Jeudi, l'inflation américaine tombe pile sur les attentes. Pourtant le Dow Jones perd 1{NB}586{NB}points, sa plus forte baisse depuis le 5{NB}novembre, et Paris suit.",
 'ws_lect': f"Un chiffre conforme aux attentes peut faire baisser la bourse s'il confirme que les taux resteront hauts longtemps.",
 'nv_fait': f"Une première depuis 2006{NB}: Nvidia rend son rapport trimestriel en retard et reconnaît des failles dans ses contrôles internes. Les comptes, eux, ne changent pas.",
 'nv_lect': f"La confiance compte autant que les chiffres{NB}: un rapport en retard inquiète, même juste.",
 'ubi_fait': f"Le géant chinois Tencent investit 448{NB}M€ dans Ubisoft{NB}: 350{NB}M€ dans sa filiale Vantage Studios et 98{NB}M€ dans la maison mère. L'action s'envole jeudi.",
 'ubi_lect': f"Les pourcentages ne se compensent pas{NB}: après une baisse de 45{P}, il faut +82{P} pour revenir au point de départ.",
}

def s_cyber(cv, c):
    sujet(cv, c, 1, 1, "CYBERSÉCURITÉ", "L'IA ET LES SERRURES", TXT['cy_fait'],
          [("BITCOIN, VENDREDI 11/12 À 4H42", e0(46809), f"(46{NB}809{NB}$), −10,3{P} en 7{NB}jours", None, RD, 'BTC'),
           ("ANTHROPIC, MARDI 8/12", "INTERDIT", "de casser le chiffrement avec Claude", None, GD),
           ("BITCOIN : PLAN DE MIGRATION", f"FIN JANVIER", "propositions officielles visées (BIP)", None, CY)],
          'bleu', None, 'inquiet', "Mon portefeuille|est sous clé ?", glow='35D6FF', tsize=76, emo='🔐', ch='auto', extra=lect_rappel(TXT['cy_lect'], 'crypto'))
def s_fed(cv, c):
    sujet(cv, c, 2, 2, "LA FED", "LES TAUX MONTENT ENCORE", TXT['fed_fait'],
          [("TAUX DIRECTEUR, MERCREDI 9/12", f"4{P} À 4,25{P}", f"+0,25{NB}point, 2e hausse de 2026", None, OR, 'US'),
           ("TAUX ATTENDU FIN 2027", f"4,6{P}", f"médiane des membres (4,1{P} avant)", None, OR),
           ("INFLATION AMÉRICAINE, NOVEMBRE", f"3,7{P}", "sur un an, publiée jeudi 10/12", None, OR)],
          'orange', TXT['fed_lect'], 'sceptique', "Encore|une hausse ?!", tsize=72, emo='US', ch='auto')
def s_ws(cv, c):
    sujet(cv, c, 3, 3, "JEUDI ROUGE", "WALL STREET DÉCROCHE", TXT['ws_fait'],
          [("DOW JONES, JEUDI 10/12", f"49{NB}148,59", f"pts, −3,18{P} sur la semaine", f"−3,13{P}", RD),
           ("S&P 500, JEUDI 10/12", f"7{NB}046,57", f"pts, −3,43{P} sur la semaine", f"−2,91{P}", RD),
           ("NASDAQ, JEUDI 10/12", f"23{NB}334,34", f"pts, −3,52{P} sur la semaine", f"−3,03{P}", RD),
           ("CAC 40, JEUDI 10/12", f"8{NB}260,81", f"pts, −1,04{P} sur la semaine", f"−1,37{P}", RD, 'FR')],
          'bleu', TXT['ws_lect'], 'choc', "Aïe aïe aïe…", glow='35D6FF', tsize=74, emo='📉', ch='auto')
def s_nvidia(cv, c):
    sujet(cv, c, 4, 4, "NVIDIA", "UN PATRON À 1 DOLLAR", TXT['nv_fait'],
          [("SALAIRE DE BASE DE JENSEN HUANG", f"1{NB}$", f"(0,92{NB}€){NB}; il renonce à 189{NB}M$ d'actions", None, GD, 'NVDA'),
           ("NVIDIA, VENDREDI 4/12", e2(138.81), f"(138,81{NB}$), rapport reporté", f"−7,81{P}", RD),
           ("NVIDIA, JEUDI 10/12", e2(125.57), f"(125,57{NB}$), −9,54{P} en 1{NB}semaine", f"−5,46{P}", RD)],
          'bleu', None, 'sueur', "Moi, je vaux|plus que ça !", glow='35D6FF', tsize=76, emo='NVDA', ch='auto', extra=lect_rappel(TXT['nv_lect'], 'nvda'))
def s_ubi(cv, c):
    sujet(cv, c, 5, 5, "UBISOFT", "TENCENT SORT LE CHÉQUIER", TXT['ubi_fait'],
          [("UBISOFT, JEUDI 10/12", f"3,52{NB}€", "à la clôture", f"+16,62{P}", GR, 'UBI'),
           ("DEPUIS JANVIER", f"−45{P}", "selon MoneyVox, malgré ce bond", None, RD),
           ("POUR EFFACER −45 %", f"+82{P}", "il faut presque doubler (calcul)", None, GD)],
          'or', None, 'site_saut_joie', "Game on !", tsize=68, emo='UBI', ch='auto', extra=lect_rappel(TXT['ubi_lect'], 'ubi'))
def s_fin(cv, c):
    glow_text(cv, "ET TOI,", 540, 300, 110, top='FFFFFF', bottom='CFF4FF', glow='35D6FF', ga=.5, reflect=False)
    for j, l in enumerate(["TU CROIS QUE", "LE BITCOIN", "SURVIVRA", "À L'IA ?"]):
        glow_text(cv, l, 540, 410+j*88, 80, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    tp(cv, 440, 120, lambda k, w, h: None, 540, 795, 'bleu', rx=.12, frost=14, dim=.5)
    text(c, "Dis-le en commentaire", 540, 770, 'sb', 34, ICE, 'c', .85); put_emoji(cv, '👇', 540, 822, 46)
    pill_emoji(cv, "ENREGISTRE-LE POUR LA SEMAINE PROCHAINE", '📌', 540, 900, 30, 38)
    mention_site(cv, c, 985); bloc_abonne(cv, c, 1150); coin(cv, 'salut_chapeau', 540, 1452, 195); mention_pedago(c)

SLIDES = [s_cover, s_cyber, s_fed, s_ws, s_nvidia, s_ubi, s_fin]
FONDS = ['couverture', 'crypto_tour', 'fed_barrage', 'funiculaire', 'registre', 'atelier_jeux', 'couverture']
NS = len(SLIDES)
def render(i):
    cv = fond(FONDS[i]).copy(); s, c = surface()
    SLIDES[i](cv, c); cv.alpha_composite(to_img(s)); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
