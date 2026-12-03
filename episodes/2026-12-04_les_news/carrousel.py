"""Carrousel « Les News » du 04/12/2026 : l'actualité des marchés du lundi 30 novembre au jeudi 3 décembre.
Une de la semaine : la mort de Warren Buffett (couverture + 2 diapos, citations tirées de docs/references/citations_buffett.md uniquement).
8 sujets, fonds Gemini 1930 (fonds/, prompts dans prompts_gemini.md), gabarit lib/carrousel.py. Chiffres et sources : sources.md.
Chiffres provisoires (clôtures du mercredi 02/12, taux BCE du 02/12) tant que VERSION != 'jeudi' : tout se règle dans le bloc DONNÉES.
usage : python3 carrousel.py [numéros…] [planche]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from carrousel import *
LOGOS |= {'PROFIL', 'NVDA', 'US', 'FR', 'EU', 'AIR', 'SAF', 'CRM', 'ADBE'}
import carrousel as _lib
_kpi0 = _lib.kpi
def kpi_logos(cv, rows, cx, cy, mood, w=860, h=380):
    """kpi du gabarit, plus un logo rond dans la plaque, à gauche du montant, pour les lignes à 6 champs (retour du 25/11 : logos dans le verre)"""
    keys = [r[5] if len(r) > 5 else None for r in rows]
    if not any(keys): return _kpi0(cv, rows, cx, cy, mood, w, h)
    rows2 = []
    for r, k in zip(rows, keys):
        lab, val, sub, dv, dcol = r[:5]
        rows2.append((lab, (' '*3 + val) if k else val, sub, dv, dcol))
    _kpi0(cv, rows2, cx, cy, mood, w, h)
    rh = (h-30)/len(rows)
    for i, k in enumerate(keys):
        if k: logo(cv, k, cx-w/2+40+26, cy-h/2+15+rh*i+rh/2+20, 50)
_lib.kpi = kpi_logos

# ======================= DONNÉES (sources.md) =======================
R = 1.0827          # taux de référence BCE du jeudi 03/12/2026 (1 € = 1,0827 $)
def eur(usd): return usd/R
def e2(usd): return f"{fmt(eur(usd), 2)}{NB}€"
def md(usd, d=1): return f"{fmt(eur(usd), d)}{NB}Md€"
P = NB+'%'
# Paris (clôtures)
CAC_27 = 8156.09    # clôture du vendredi 27/11 (Idéal Investisseur, MoneyVox)
CAC_02 = 8359.09
CAC_03 = 8365.59    # clôture du jeudi 3/12 (ABC Bourse, BFM Bourse)
def cac_sem():
    fin = CAC_03 or CAC_02
    return (sgn_pct(fin/CAC_27-1), f"du 27/11 au {'3/12' if CAC_03 else '2/12'}, hors dividendes") if CAC_27 else ("…", "clôture du 27/11 à confirmer")
def sgn_pct(x, d=2): return f"{'+' if x >= 0 else '−'}{fmt(abs(x)*100, d)}{P}"
# ====================================================================

TOP = [("🕊️", "Warren Buffett s'en va à 96 ans"), ("AIR", "Paris : l'aéronautique décolle"), ("EU", "Zone euro : l'inflation recule"),
       ("🛢️", "Pétrole : tension à Ormuz"), ("US", "Wall Street : le Dow s'arrête à 7"), ("NVDA", "Nvidia : Huang face au Congrès"),
       ("CRM", "Salesforce : bon trimestre, action en chute"), ("🛍️", "Cyber Monday : record d'achats en ligne")]
def puce(cv, key, cx, cy, size):
    if key in LOGOS: logo(cv, key, cx, cy, size)
    else: put_emoji(cv, key, cx, cy, int(size*.8))

def polaroid(cv, cx, cy, w=300, rot=-4.0, legende="Warren Buffett", sous="1930 – 2026"):
    """tirage instantané (comme Ellison, 20/11) : photo fournie par Nicolas (photo/buffett.png), cadre blanc cassé, marge large en bas, ombre portée"""
    S = 3; pw = w-36; ph = pw; Hh = 18+ph+96
    card = Image.new('RGBA', (w*S, Hh*S), (247, 243, 234, 255))
    ph_im = Image.open(f'{D}/photo/buffett.png').convert('RGB'); k = min(ph_im.size); x0 = (ph_im.width-k)//2
    ph_im = ph_im.crop((x0, 0, x0+k, k)).resize((pw*S, ph*S), Image.LANCZOS); card.paste(ph_im, (18*S, 18*S))
    dr = ImageDraw.Draw(card); dr.rectangle((0, 0, w*S-1, Hh*S-1), outline=(201, 191, 168, 255), width=2*S)
    f1 = ImageFont.truetype(f'{ROOT}/fonts/Rye-Regular.ttf', 30*S); f2 = ImageFont.truetype(f'{ROOT}/fonts/InterDisplay-SemiBold.otf', 21*S)
    dr.text((w*S/2, (18+ph+36)*S), legende, font=f1, fill=(59, 36, 18, 230), anchor='mm')
    dr.text((w*S/2, (18+ph+74)*S), sous, font=f2, fill=(90, 70, 50, 220), anchor='mm')
    card = card.resize((w, Hh), Image.LANCZOS).rotate(rot, Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', card.size, (0, 0, 0, 0)); sh.putalpha(card.getchannel('A').point(lambda v: int(v*.45)))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    cv.alpha_composite(sh, (int(cx-card.width/2+8), int(cy-card.height/2+14))); cv.alpha_composite(card, (int(cx-card.width/2), int(cy-card.height/2)))
    return (cx-card.width/2, cy-card.height/2, cx+card.width/2, cy+card.height/2)

def s_cover(cv, c):
    text(c, "SEMAINE DU 30 NOVEMBRE AU 3 DÉCEMBRE 2026", 540, 236, 'sb', 26, ICE, 'c', .85, 4)
    glow_text(cv, "LES NEWS", 540, 345, 150, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    polaroid(cv, 290, 640, w=310, rot=-4)
    tp(cv, 440, 290, lambda k, w, h: None, 705, 650, 'or', rx=.06, frost=14, dim=.5)   # plaque de verre : le titre et la ligne d'info ne passent pas sur les branches du décor
    for j, l in enumerate(["WARREN BUFFETT", "NOUS A QUITTÉS"]):
        glow_text(cv, l, 705, 560+j*78, 54, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.55, reflect=False)
    text(c, "L'« oracle d'Omaha » est mort", 705, 705, 'sb', 27, ICE, 'c', .9)
    text(c, f"mardi 1er décembre, à 96{NB}ans", 705, 743, 'sb', 27, ICE, 'c', .9)
    n = len(TOP); rh = 54; ph = n*rh+14; y0 = 852
    def dr(k, w, h):
        for j, (e, s_) in enumerate(TOP):
            y = 7+rh*j+rh/2; text(k, s_, 104, y, 'xb', 27, WHITE, 'l', .97)
            if j: k.move_to(30, 7+rh*j); k.line_to(w-30, 7+rh*j); k.set_line_width(1.2); col(k, WHITE, .12); k.stroke()
    tp(cv, 880, ph, dr, 540, y0+ph/2, 'or', rx=.04, frost=14, dim=.62)
    for j, (e, s_) in enumerate(TOP): puce(cv, e, 540-440+58, y0+7+rh*j+rh/2, 40)
    bb = coin(cv, 'salut_chapeau', 150, 1505, 180); bulle_pres(c, "Merci, Warren.|Chapeau bas.", bb, 28, .35)
    text(c, "SWIPE", 920, 1440, 'xb', 26, WHITE, 'r', .85, 4); put_emoji(cv, '👉', 962, 1438, 44)

TXT = {
 'b1_fait': f"Warren Buffett est mort mardi 1er décembre, à 96{NB}ans. En 61{NB}ans, il a fait d'une filature textile en difficulté un géant valant 1{NB}200{NB}Md$ ({md(1200, 0)}).",
 'b1_lect': f"Environ 9{NB}points d'écart par an pendant 61{NB}ans{NB}: au bout, 132{NB}fois plus. C'est la force des intérêts composés.",
 'b2_b9': f"Pour qui sait analyser les entreprises, Buffett défendait de concentrer ses choix. Pour qui ne sait pas, il conseillait le fonds indiciel (lettre de 1993).",
 'aer_fait': f"Mercredi, le CAC 40 signe sa plus forte hausse depuis le 4{NB}novembre, porté par Airbus{NB}: environ 90{NB}avions livrés en novembre selon La Tribune, plus qu'attendu.",
 'aer_lect': f"Le marché anticipe{NB}: l'action monte dès que l'objectif annuel redevient crédible, avant même qu'il soit atteint.",
 'inf_fait': f"Les prix montent de 3,7{P} sur un an en novembre, contre 4,0{P} en octobre. La BCE devrait pourtant relever encore ses taux le 17{NB}décembre.",
 'inf_lect': f"Taux réel = taux du placement moins inflation{NB}: 1,7{P} − 3,2{P}, le Livret A perd environ 1,5{NB}point de pouvoir d'achat.",
 'pet_fait': f"Mardi, le Brent bondit de 4,81{P}{NB}: les Gardiens de la révolution iraniens affirment que deux pétroliers ont heurté des mines à Ormuz. Jeudi, il retombe avec la hausse des stocks américains.",
 'pet_lect': f"Quand une route clé du pétrole est menacée, le marché ajoute au prix du baril une «{NB}prime de risque{NB}».",
 'ws_fait': f"Mercredi, le Dow Jones signe sa 7e{NB}hausse d'affilée, sa plus longue série depuis mai 2025. Jeudi, la série s'arrête, pendant que la tech repart.",
 'ws_lect': f"Rotation sectorielle{NB}: quand l'argent change de secteur, un indice peut monter pendant qu'un autre baisse.",
 'nv_fait': f"Jeudi, devant le Sénat, Jensen Huang reconnaît que des ordinateurs équipés de puces Nvidia passent en contrebande vers la Chine, tout en niant toute vente en connaissance de cause.",
 'nv_lect': f"Risque réglementaire{NB}: une enquête politique peut peser sur une action autant que ses résultats.",
 'crm_fait': f"Mercredi soir, Salesforce annonce un chiffre d'affaires de 11,63{NB}Md$ ({md(11.63, 2)}), au-dessus des attentes. Mais sa prévision pour le trimestre en cours déçoit.",
 'crm_lect': f"Une action regarde devant{NB}: une prévision décevante pèse plus qu'un bon trimestre déjà passé.",
 'cm_fait': f"Les Américains ont dépensé 15,6{NB}Md$ en ligne lundi ({md(15.6)}){NB}: jamais une seule journée n'avait fait autant, selon Adobe.",
 'cm_lect': f"Malgré des taux en hausse, le consommateur américain continue de dépenser{NB}: un chiffre que les distributeurs suivent de près.",
}
CITATIONS = [
 ("« Le prix, c'est ce que vous payez{NB}; la valeur, c'est ce que vous obtenez.{NB}»".replace('{NB}', NB), "Leçon de son maître Benjamin Graham, qu'il aimait citer (lettre de 2008)"),
 (f"«{NB}Si vous n'êtes pas prêt à garder une action dix ans, ne pensez même pas à la garder dix minutes.{NB}»", "Lettre aux actionnaires de 1996"),
 (f"«{NB}Nous essayons simplement d'être craintifs quand les autres sont avides, et avides seulement quand les autres sont craintifs.{NB}»", "Lettre aux actionnaires de 1986"),
]

def citation(cv, quote, src, cy, w=860, size=29):
    k0 = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); L = wrap(k0, quote, 'sb', size, w-140); lh = size*1.32
    h = int(len(L)*lh+36+34)
    def dr(k, ww, hh):
        rr(k, 18, 18, 6, hh-36, 3); col(k, GD, .9); k.fill()
        for i, l in enumerate(L): text(k, l, 84, 18+lh*i+lh/2, 'sb', size, WHITE, 'l', .97)
        text(k, src, 84, 18+lh*len(L)+18, 'sb', 21, GD2, 'l', .85)
    tp(cv, w, h, dr, 540, cy+h/2, 'or', rx=.03, ry=0, bev=14)
    put_emoji(cv, '💬', 540-w/2+50, cy+h/2, 30)
    return h
def hcit(quote, size=29):
    k0 = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)); return int(len(wrap(k0, quote, 'sb', size, 720))*size*1.32+36+34)

def brk_pill(cv, cx, cy, w=330):
    """logo Berkshire Hathaway (marque en toutes lettres) sur une plaque blanche dans le verre"""
    im = Image.open(f'{D}/logos/BRK_wordmark.png').convert('RGBA'); k = (w-44)/im.width; im = im.resize((int(im.width*k), int(im.height*k)), Image.LANCZOS)
    s, c = surface(); rr(c, cx-w/2, cy-im.height/2-14, w, im.height+28, (im.height+28)/2); col(c, WHITE, .96); c.fill(); cv.alpha_composite(to_img(s))
    cv.alpha_composite(im, (int(cx-im.width/2), int(cy-im.height/2)))

def s_buffett1(cv, c):
    rows = [("GAIN ANNUEL MOYEN, 1965-2025", f"19,7{P}", f"S&P{NB}500{NB}: 10,5{P}", None, GR),
            ("GAIN TOTAL, 1964-2025", f"+6{NB}099{NB}294{P}", f"S&P{NB}500{NB}: +46{NB}061{P}", None, GR),
            ("SA FORTUNE", md(160), "160 Md$ (Bloomberg), promise aux œuvres", None, GD)]
    b0 = _lib.bulle_pres; _lib.bulle_pres = lambda *a, **k: None            # diapo d'hommage : Mister Coin sobre, souriant, sans bulle (retour du 03/12)
    try: sujet(cv, c, 1, 1, "WARREN BUFFETT", "L'ORACLE S'EST ÉTEINT", TXT['b1_fait'], rows, 'or', TXT['b1_lect'],
               'assis', "", tsize=72, emo='🕊️', ch='auto')
    finally: _lib.bulle_pres = b0
    h = hauteur(TXT['b1_fait']); kh = len(rows)*100+30; ky = 392+h+GAP+kh/2
    brk_pill(cv, 540+430-40-165, ky-kh/2+15+(kh-30)/len(rows)/2-19, 330)
def s_buffett2(cv, c):
    entete(cv, c, 2, "WARREN BUFFETT", "SES GRANDES LEÇONS", 'FFB020', 74)
    y = 392
    for q, src in CITATIONS: y += citation(cv, q, src, y)+GAP
    hb = hauteur(TXT['b2_b9']); texte(cv, TXT['b2_b9'], y+hb/2, '📈'); y += hb
    ch = int(max(220, min(330, 1505-y-30)))
    bb = coin(cv, 'reflechit', 60+ch*.62, 1505, ch); bulle_pres(c, "À méditer…", bb, 32, .3)
def s_aero(cv, c):
    sem, sem_sub = cac_sem()
    sujet(cv, c, 3, 3, "BOURSE DE PARIS", "L'AÉRO DÉCOLLE", TXT['aer_fait'],
          [("CAC 40, MERCREDI 2/12", f"+1,72{P}", f"{fmt(CAC_02, 2)}{NB}pts", None, GR),
           ("CAC 40, SUR LA SEMAINE", sem, sem_sub, None, GD),
           ("AIRBUS, MERCREDI 2/12", f"+6,4{P}", f"202,60{NB}€, en tête du CAC 40", None, GR, 'AIR'),
           ("SAFRAN VEUT RACHETER THEON", f"47{NB}€", f"par action proposés (Theon{NB}: +43,4{P})", None, GD, 'SAF')],
          'bleu', TXT['aer_lect'], 'site_saut_joie', "Décollage|immédiat !", glow='35D6FF', tsize=84, emo='FR', ch='auto')
def s_inflation(cv, c):
    sujet(cv, c, 4, 4, "ZONE EURO", "L'INFLATION RECULE", TXT['inf_fait'],
          [("INFLATION ZONE EURO, NOVEMBRE", f"3,7{P}", f"octobre{NB}: 4,0{P}", None, OR),
           ("FRANCE, NOVEMBRE", f"3,2{P}", "indice harmonisé (Eurostat)", None, OR, 'FR'),
           ("BCE, 17 DÉCEMBRE", f"2,75{P}", f"taux de dépôt attendu (2,50{P} aujourd'hui)", None, GD),
           ("LIVRET A", f"1,7{P}", "sous l'inflation française", None, RD)],
          'orange', TXT['inf_lect'], 'site_tirelire', "Et mon|Livret A ?", tsize=84, emo='EU', ch='auto')
def s_petrole(cv, c):
    sujet(cv, c, 5, 5, "PÉTROLE", "TENSION À ORMUZ", TXT['pet_fait'],
          [("BRENT, MARDI 1/12", e2(94.79), f"le baril (94,79{NB}$), +4,81{P}", None, OR),
           ("BRENT, JEUDI 3/12", e2(92.94), f"le baril (92,94{NB}$), −2,51{P}", None, GR),
           ("SUR LE MOIS DE NOVEMBRE", f"−19{P}", "environ, avant ce rebond", None, RD)],
          'orange', TXT['pet_lect'], 'inquiet', "À suivre|de près…", tsize=86, emo='🛢️', ch=250)   # taille fixe : les pieds restent sur les rochers de la falaise
def s_ws(cv, c):
    sujet(cv, c, 6, 6, "WALL STREET", "LE DOW S'ARRÊTE À 7", TXT['ws_fait'],
          [("DOW JONES, JEUDI 3/12", f"51{NB}156,87", f"points, +0,75{P} sur la semaine", f"−0,20{P}", RD),
           ("S&P 500, JEUDI 3/12", f"7{NB}405,98", f"points, +1,49{P} sur la semaine", f"+0,06{P}", GR),
           ("NASDAQ, JEUDI 3/12", f"24{NB}773,02", f"points, +2,67{P} sur la semaine", f"+0,34{P}", GR),
           ("FED, 9 DÉCEMBRE", f"94{P}", "de chances d'une hausse des taux (FedWatch, 2/12)", None, OR)],
          'bleu', TXT['ws_lect'], 'site_graphique', "Tout le monde|change de voie !", glow='35D6FF', tsize=80, emo='US', ch='auto')
def s_nvidia(cv, c):
    sujet(cv, c, 7, 7, "NVIDIA", "HUANG FACE AU CONGRÈS", TXT['nv_fait'],
          [("NVIDIA, MERCREDI 2/12", f"−3,00{P}", f"{e2(151.72)} (151,72{NB}$), avant l'audition", None, RD),
           ("NVIDIA, JEUDI 3/12", f"≈{NB}−1{P}", "jusqu'à −4 % le matin, puis reprise", None, RD),
           ("AUDITION À HUIS CLOS", f"≈{NB}12{NB}h", "mardi 1er décembre, à la Chambre", None, GD)],
          'bleu', TXT['nv_lect'], 'sceptique', "Il va falloir|s'expliquer…", glow='35D6FF', tsize=68, emo='NVDA', ch='auto')
def s_crm(cv, c):
    sujet(cv, c, 8, 8, "SALESFORCE", "BONS CHIFFRES, ACTION EN CHUTE", TXT['crm_fait'],
          [("CHIFFRE D'AFFAIRES DU TRIMESTRE", md(11.63, 2), f"+13{P} sur un an", None, GR, 'CRM'),
           ("MERCREDI 2/12, À LA CLÔTURE", e2(192.37), f"(192,37{NB}$)", None, GD),
           ("JEUDI 3/12, À LA CLÔTURE", f"−10,13{P}", f"{e2(172.88)} (172,88{NB}$)", None, RD)],
          'bleu', TXT['crm_lect'], 'choc', "Bons chiffres…|et ça chute ?!", glow='35D6FF', tsize=56, emo='CRM', ch='auto')
def s_cyber(cv, c):
    sujet(cv, c, 9, 9, "ÉTATS-UNIS", "RECORD DU CYBER MONDAY", TXT['cm_fait'],
          [("CYBER MONDAY, LUNDI 30/11", md(15.6), f"+9,5{P} sur un an", None, GR, 'ADBE'),
           ("BLACK FRIDAY, 27/11", md(13.1), f"+11,1{P} sur un an", None, GR),
           ("CYBER WEEK (5 JOURS)", md(48.6), f"+9,9{P}, de Thanksgiving à lundi", None, GR)],
          'or', TXT['cm_lect'], 'site_enveloppe', "Livraison|express !", tsize=66, emo='US', ch='auto')
def s_fin(cv, c):
    glow_text(cv, "ET TOI,", 540, 300, 110, top='FFFFFF', bottom='CFF4FF', glow='35D6FF', ga=.5, reflect=False)
    for j, l in enumerate(["QUELLE LEÇON", "DE BUFFETT", "TE MARQUE", "LE PLUS ?"]):
        glow_text(cv, l, 540, 410+j*88, 80, top='FFFFFF', bottom='FFE3A0', glow='FFB020', ga=.7, reflect=False)
    tp(cv, 440, 120, lambda k, w, h: None, 540, 795, 'bleu', rx=.12, frost=14, dim=.5)
    text(c, "Dis-le en commentaire", 540, 770, 'sb', 34, ICE, 'c', .85); put_emoji(cv, '👇', 540, 822, 46)
    gpill(c, "ENREGISTRE-LE POUR LA SEMAINE PROCHAINE", 540, 900, GD, 30); put_emoji(cv, '📌', 540+375, 895, 40)
    bloc_abonne(cv, c, 1090); coin(cv, 'salut_chapeau', 540, 1450, 240); mention_pedago(c)

SLIDES = [s_cover, s_buffett1, s_buffett2, s_aero, s_inflation, s_petrole, s_ws, s_nvidia, s_crm, s_cyber, s_fin]
FONDS = ['couverture', 'buffett1', 'buffett2', 'aero', 'halles', 'petrole', 'rotation', 'audition', 'nuages', 'colis', 'couverture']
NS = len(SLIDES)
def fond_ep(name):
    """fond Gemini de l'épisode ; tant que Nicolas ne l'a pas déposé, un dégradé neutre pour caler la mise en page"""
    if os.path.exists(f'{D}/fonds/fond_{name}.jpg'): return fond(name)
    a = np.zeros((H, W, 3), np.float32); a[:] = np.interp(np.arange(H), [0, H], [40, 12])[:, None, None]; a[..., 2] += 18
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def render(i):
    cv = fond_ep(FONDS[i]).copy(); s, c = surface()
    SLIDES[i](cv, c); cv.alpha_composite(to_img(s)); return cv.convert('RGB')
if __name__ == '__main__': sortie(render, NS)
