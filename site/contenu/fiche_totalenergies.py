"""Fiche entreprise TotalEnergies (carrousel n°8 du 29/11/2026). Chiffres et sources : episodes/2026-11-29_fiche_totalenergies/sources.md (clôture du 27/11/2026 ; comptes publiés en dollars, convertis au taux BCE du 27/11/2026, 1,0957)."""
from composants import *

META = dict(slug='totalenergies', titre='Que vaut TotalEnergies ?', nom='TotalEnergies', date='2026-11-29', date_txt='29/11/2026', chiffres_au='27/11/2026',
            # comptes : à mettre à jour après chaque publication trimestrielle (site/outils/MAJ_FICHES.md)
            comptes="3e trimestre 2026", comptes_officiel="Comptes du 3e trimestre 2026, publiés le 29/10/2026 (en dollars, convertis en euros au taux BCE du 27/11/2026)", comptes_publies='2026-10-29',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des comptes, sert à l'historique
            prochains_resultats='2027-02-11', date_confirmee=False, prochains_txt='début février 2027 (résultats annuels 2026)', ticker='tte',
            description="Fiche entreprise TotalEnergies : croissance, rentabilité, solidité, dividende et rivaux (Shell, ExxonMobil), comptes du 3e trimestre 2026, PER recalculé chaque soir, sources en lien.",
            accroche="Un bénéfice multiplié par 2,2 en un an et une action en hausse de 41 % depuis janvier. Le pétrole cher fait ses affaires : que disent vraiment ses comptes ?",
            detient=False, devise='USD', pose='loupe', logo='tte.png')
USD = 1.0957          # taux BCE du 27/11/2026 : TotalEnergies publie en dollars, tous les montants sont convertis à ce taux (années passées comprises)
def UNITE(): return dv('de dollars', "d'euros")
def e(x): return cv(x)   # comptes publiés en $ → devise affichée (bouton $ / €) ; cours et dividende restent en € (cotation à Paris)

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; BPA, dividende et actions : derniers comptes publiés ----
from cours import cours, per, fr_per, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours gelé à la valeur ci-dessous
BPA12 = (19.511+2.906)/2.234/USD   # bénéfice net des 12 derniers mois par action, en € (9,16 € ; sources.md, section 4)
ACTIONS = 172.092/78.56            # milliards d'actions : capitalisation de 172 092 M€ au 27/11 ÷ 78,56 € (sources.md, section 0)
DIV_AN = 3.40          # dividende au titre de l'exercice 2025
DEBUT = 55.59          # clôture du 31/12/2025 (78,56 / 1,4132, variation 2026 publiée par TotalEnergies)
CN = cours('tte', 78.56, '2026-11-27', 0.26, fige=FIGE)
JOUR = jj_mm(CN['date'])
PER_N = per(CN['c'], BPA12)

AN = list(range(2021, 2026))
CA = [205.863, 280.999, 237.128, 214.550, 201.196]; RN = [16.032, 20.526, 21.384, 15.758, 13.127]; MARGE = [7.8, 7.3, 9.0, 7.3, 6.5]
DV = [2.64, 2.81, 3.01, 3.22, 3.40]

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {AN[i]}", md(x)]
        if i: l.append(f"{'+' if x >= CA[i-1] else '−'}{fr(abs(100*(x/CA[i-1]-1)), 0)} % sur un an (en dollars)")
        t.append('\n'.join(l))
    return t

def _flux():
    d = dict(ca=66.819, pv=61.859, ac=4.960, mb=26.654, ah=35.205, ro=13.364, ch=13.290, rn=8.363, im=5.001)
    v = {i: e(x) for i, x in d.items()}
    N = {'ca': (170, 130, INK), 'pv': (400, 110, TEAL), 'ac': (400, 530, RED), 'mb': (620, 100, GREEN), 'ah': (620, 330, RED),
         'ro': (820, 90, GREEN), 'ch': (820, 300, RED), 'rn': (990, 80, GREEN), 'im': (990, 220, RED)}
    L = [('ca', 'pv', v['pv'], TEAL_R), ('ca', 'ac', v['ac'], RED_R), ('pv', 'mb', v['mb'], GREEN_R), ('pv', 'ah', v['ah'], RED_R),
         ('mb', 'ro', v['ro'], GREEN_R), ('mb', 'ch', v['ch'], RED_R), ('ro', 'rn', v['rn'], GREEN_R), ('ro', 'im', v['im'], RED_R)]
    lab = {'ca': ('l', [("Chiffre d'affaires", 'n'), (fr(v['ca']), 'v'), ('+37 % sur 1 an', 's')]),
           'pv': ('t', [('Ventes', 'n'), (fr(v['pv']), 'v'), ('hors taxes', 's')]),
           'ac': ('b', [('Taxes sur les carburants', 'n'), ('('+fr(v['ac'])+')', 'v')]),
           'mb': ('t', [('Marge', 'n'), (fr(v['mb']), 'v'), ('après achats', 's')]),
           'ah': ('b', [('Achats de pétrole,', 'n'), ('gaz et électricité', 'n'), ('('+fr(v['ah'])+')', 'v')]),
           'ro': ('t', [("Résultat d'exploitation", 'n'), (fr(v['ro']), 'v')]),
           'ch': ('b', [('Charges', 'n'), ('('+fr(v['ch'])+')', 'v'), (f"dont {fr(e(4.180))} d'usure des installations", 's')]),
           'rn': ('r', [('Résultat net', 'n'), (fr(v['rn']), 'v'), ('13,5 % des ventes', 's')]),
           'im': ('r', [('Impôts et frais financiers', 'n'), ('('+fr(v['im'])+')', 'v')])}
    def m(i): return md(d[i])
    T = {'ca': ["Chiffre d'affaires du trimestre", m('ca'), "+37 % sur un an", "3e trimestre 2026 (juillet à septembre)."],
         'pv': ["Ventes hors taxes", m('pv'), "Chiffre d'affaires moins les droits d'accises."],
         'ac': ["Taxes sur les carburants", m('ac'), "Droits d'accises : taxes sur les produits pétroliers, reversées aux États."],
         'ah': ["Achats de pétrole, gaz et électricité", m('ah'), "Achats, nets de la variation des stocks."],
         'mb': ["Marge après achats", m('mb'), "Ventes hors taxes moins les achats."],
         'ch': ["Charges", m('ch'), f"Autres charges d'exploitation, exploration, amortissements et dépréciations ({fr(e(4.180))} Md{SYM()} : l'usure des installations), autres charges nettes des autres produits."],
         'ro': ["Résultat d'exploitation", m('ro'), "Marge après achats moins les charges, avant impôts et frais financiers."],
         'im': ["Impôts et frais financiers", m('im'), f"Impôt de {fr(e(5.080))} Md{SYM()} et coût de la dette, nets des autres produits financiers et de la part des sociétés mises en équivalence."],
         'rn': ["Résultat net", m('rn'), "13,5 % des ventes hors taxes", f"Dont {fr(e(8.263))} Md{SYM()} pour les actionnaires de TotalEnergies (part du groupe)."]}
    noms = dict(ca="Chiffre d'affaires", pv='Ventes hors taxes', ac='Taxes sur les carburants', mb='Marge après achats', ah='Achats',
                ro="Résultat d'exploitation", ch='Charges', rn='Résultat net', im='Impôts et frais financiers')
    P = {'ch': ['factory'], 'rn': ['cash-multiple']}
    return flux(N, L, v, 6, lab, "Compte de résultat de TotalEnergies au 3e trimestre 2026 en rubans : du chiffre d'affaires au résultat net",
                H=640, tips={i: '\n'.join(x) for i, x in T.items()}, noms=noms, pictos=P)

SOURCES = [("TotalEnergies, résultats du 3e trimestre 2026 (29/10/2026)", "https://finviz.com/news/411109/totalenergies-se-third-quarter-2026-results"),
           ("TotalEnergies, comptes de résultat du 3e trimestre 2026", "https://totalenergies.com/system/files/documents/totalenergies_comptes-resultats-3t26_2026_fr.pdf"),
           ("TotalEnergies, états financiers consolidés du 4e trimestre 2025", "https://totalenergies.com/system/files/documents/totalenergies_etats-financiers-t4-2025_2026_fr.pdf"),
           ("TotalEnergies, cours de l'action sur Euronext", "https://totalenergies.com/investors/totalenergies-shares/totalenergies-share-price-euronext"),
           ("TotalEnergies, communiqués sur le dividende", "https://totalenergies.com/fr/node/28211"),
           ("TotalEnergies, calendrier du dividende", "https://totalenergies.com/fr/actionnaires/action-et-dividende/dividende"),
           ("Shell, résultats du 3e trimestre 2026", "https://www.directorstalkinterviews.com/shell-reports-10-8bn-q3-earnings-launches-5bn-share-buyback/4121268295"),
           ("ExxonMobil, résultats du 3e trimestre 2026", "https://investor.exxonmobil.com/company-information/press-releases/detail/1213/exxonmobil-announces-third-quarter-2026-results"),
           ("Banque de France, taux de référence BCE du 27/11/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-11-27")]

def corps(R):
    m = META; devise(META['devise'], USD)
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Résultat des activités, trimestre juillet-septembre 2026",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/tte.png" alt="Logo TotalEnergies" style="height:56px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Groupe français : il extrait du pétrole et du gaz, les raffine, les vend en stations… et produit aussi de l\'électricité (solaire, éolien, gaz).</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">D\'où vient le bénéfice</div>' + pbar('Raffinage et chimie', 37.1, RED) + pbar('Pétrole et gaz (extraction)', 32.5, TEAL)
                + pbar('Gaz naturel liquéfié', 19.4, TEAL) + pbar('Électricité', 6.2, LIME) + pbar('Stations-service', 4.8, '#9AA6B8') + '</div>')
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Le trimestre</div>'
                + ''.join(f'<div><b style="font-size:26px">{a}</b><div class="gris">{b}</div></div>' for a, b in
                          [("97 $", "le baril de Brent en moyenne (69 $ un an plus tôt)"), ("33 $", "marge de raffinage européenne par baril (8 $ un an plus tôt)"),
                           ("2,5 millions", "de barils équivalent pétrole produits par jour")]) + '</div>') + '</div>'
        + grille(tuile('neutre', 'Cotée à', 'Paris', 'éligible au PEA'), tuile('neutre', 'Capitalisation', f"≈ {fr(cap, 0)} Md€", "≈ 2,19 milliards d'actions"),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', f"{fr(CN['c'], 2)} €", fr_var(CN['var']) if CN['var'] is not None else '')),
        R, 'loupe', "Ce trimestre, les raffineries rapportent plus que les puits : les attaques sur des raffineries au Moyen-Orient, en Russie et en Ukraine ont fait flamber le prix du gazole, et donc les marges.",
        f"Source : TotalEnergies, résultats du 3e trimestre 2026 (29/10/2026), résultat opérationnel net ajusté des secteurs ; cours de clôture TTE du {jj_mm_aaaa(CN['date'])} (Euronext Paris, via Yahoo Finance), recalculé chaque soir. "
        "Capitalisation ≈ cours × 2,19 milliards d'actions (172,1 Md€ au 27/11/2026 ÷ 78,56 €)."))
    S.append(section(2, 'LA', 'CROISSANCE', f"Chiffre d'affaires annuel, en milliards {UNITE()}",
        carte('<figure>' + barres([e(x) for x in CA], [str(a) for a in AN], fr, LIME, f"Chiffre d'affaires annuel de TotalEnergies en milliards {UNITE()}, de 2021 à 2025", H=380, ident='tc',
                                  tips=_tips_croissance(), nom_barres=f"Chiffre d'affaires (Md{SYM()})") + '</figure>')
        + grille(tuile('ko', 'Sur 4 ans', '−0,6 %/an', '2021 → 2025'), tuile('ok', '9 mois 2026', '+21 %', 'sur un an'), tuile('ok', '3e trimestre 2026', '+37 %', 'sur un an')),
        R, 'sceptique', "Les ventes suivent le prix du pétrole : record en 2022, puis trois ans de baisse. En 2026, le baril repart à la hausse et les ventes avec : +21 % sur neuf mois.",
        f"Source : TotalEnergies, comptes annuels et trimestriels (publiés en dollars ; variations calculées en dollars). 1 € = {fr(USD, 4)} $ (BCE, 27/11/2026), taux appliqué à toutes les années."))
    S.append(section(3, "D'OÙ VIENT", "L'ARGENT", f"3e trimestre 2026 (juillet à septembre), en milliards {UNITE()}", carte('<figure>' + _flux() + '</figure>'), R, None, None,
        "Source : TotalEnergies, comptes du 3e trimestre 2026" + dv("", " (CA 66,8 Md$), convertis au taux BCE du 27/11/2026") + ". Mise en page inspirée de App Economy Insights (How They Make Money)."))
    S.append(section(4, 'LA', 'RENTABILITÉ', f"Résultat net part du groupe (Md{SYM()}) et marge nette, par année",
        carte('<figure>' + barres([e(x) for x in RN], [str(a) for a in AN], fr, GREEN, f"Résultat net part du groupe de TotalEnergies par année en milliards {UNITE()} et marge nette", MARGE, H=420, ident='tr',
                                  tips=[f"Exercice {a}\n{md(rn)} de résultat net part du groupe\nMarge nette : {fr(mg)} %" for a, rn, mg in zip(AN, RN, MARGE)]) + '</figure>')
        + grille(tuile('ok', '9 mois 2026', f"{fr(e(19.511))} Md{SYM()}", '+91 % sur un an'), tuile('ok', '3e trimestre 2026', '×2,2', 'bénéfice sur un an'),
                 tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), 'cours ÷ bénéfice par action, 12 mois'), mn=260),
        R, 'reflechit', f"Entre 6 et 9 {SYM()} de bénéfice pour 100 {SYM()} de ventes selon les années. En 2026, le bénéfice des neuf premiers mois dépasse déjà celui de toute l'année 2025.",
        "Source : TotalEnergies, comptes annuels et trimestriels. 2022 : près de 15 Md$ de provisions liées à la Russie. PER sur le bénéfice des 12 derniers mois (9 mois 2026 et 4e trimestre 2025)."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 30/09/2026 et cash des 9 premiers mois",
        grille(tuile('ok', "Taux d'endettement", '9,1 %', '17,3 % un an plus tôt'), tuile('ok', 'Trésorerie', f"{fr(e(34.208))} Md{SYM()}", dv('au 30/09/2026', '34,2 Md$')),
               tuile('ok', "Cash de l'activité", f"{fr(e(30.635))} Md{SYM()}", '9 mois, +48 %'), tuile('neutre', 'Investissements nets', f"{fr(e(11.204))} Md{SYM()}", '9 mois'), mn=240)
        + carte(f'<div class="surtitre">Rendu aux actionnaires</div><p style="margin:6px 0 0;font-size:18px"><b>{fr(e(2.5))} Md{SYM()}</b>{dv('', ' (2,5 Md$)')} de rachats d\'actions prévus au 4e trimestre 2026, contre 1,5 Md$ au 3e. '
                'Les actions rachetées sont annulées.</p>'),
        R, 'site_balance', "Le pétrole cher remplit les caisses : la dette a fondu en un an et le groupe rachète davantage de ses propres actions.",
        "Source : TotalEnergies, résultats du 3e trimestre 2026. Taux d'endettement = dette nette ÷ (dette nette + capitaux propres). Cash de l'activité = hors variation du besoin en fonds de roulement. "
        + dv("", " Dollars convertis au taux BCE du 27/11/2026.")))
    S.append(section(6, 'LE', 'DIVIDENDE', "Par action, au titre de chaque exercice, en euros (versé en euros)",
        carte('<figure>' + barres(DV, [str(a) for a in AN], lambda x: fr(x, 2), GOLD,
                                  "Dividende de TotalEnergies par action au titre de chaque exercice, en euros", H=320, ident='td',
                                  tips=[f"Exercice {a}\n{fr(x, 2)} € par action" + ("\n+ 1,00 € exceptionnel" if a == 2022 else '') for a, x in zip(AN, DV)])
              + '<figcaption class="source">Versé en 4 fois. 2022 : + 1 € exceptionnel. 2026 : 2 acomptes de 0,90 € déjà décidés (+5,9 %).</figcaption></figure>')
        + grille(tuile('ok', 'Hausse sur 4 ans', '+29 %', '2,64 → 3,40 €'), tuile('neutre', f'Rendement au {JOUR}', f"{fr(100*DIV_AN/CN['c'])} %", 'dividende 2025'),
                 tuile('neutre', 'Distribution', '59 %', 'du bénéfice 2025'), tuile('neutre', 'Prochain détachement', '31/12/2026', '0,90 €'), mn=240),
        R, 'site_tirelire', "Le dividende monte chaque année depuis 2022, même quand le pétrole baisse. Les acomptes de 2026 sont en hausse de 5,9 %. Sur un compte-titres comme au PEA, ce sont des euros versés quatre fois par an.",
        "Source : TotalEnergies, communiqués annuels et calendrier du dividende. Distribution = 3,40 € ÷ 5,81 € de bénéfice par action 2025 (ABC Bourse)."))
    riv = [('TotalEnergies', 'tte.png', e(8.263), '+124 %', e(9.097)), ('Shell', 'shel.png', e(12.057), '+127 %', e(10.814)), ('ExxonMobil', 'xom.png', e(15.4), '+105 %', e(17.505))]
    rows = ''.join(f'<tr><td><img src="{R}assets/img/{lg}" alt="{n}" style="height:{34 if lg != "xom.png" else 22}px;width:auto;max-width:130px"></td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{bn/15*70:.0f}%"></span><b>{fr(bn)} Md{SYM()}</b></div></td>'
                   f'<td style="font-weight:700;color:{GREEN}">{g}</td><td style="font-weight:800;font-size:20px">{fr(aj)} Md{SYM()}</td></tr>' for n, lg, bn, g, aj in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_trophee')(7, 'FACE À SES', 'RIVAUX', "Trimestre juillet-septembre 2026",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Bénéfice net du trimestre</th><th scope="col">Hausse sur un an</th><th scope="col">Bénéfice net ajusté</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'reflechit', "Même histoire chez les géants : bénéfices doublés grâce au raffinage et au gaz. TotalEnergies est le plus petit des trois, l'Américain ExxonMobil gagne presque deux fois plus.",
        "Bénéfice net part du groupe. Ajusté = hors éléments exceptionnels (définitions propres à chaque groupe). Sources : résultats publiés par TotalEnergies, Shell et ExxonMobil (29 et 30/10/2026). "
        + dv("", " Taux BCE du 27/11/2026 : 1 € = 1,0957 $.")))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Le prix du pétrole", "Le Brent est passé de 69 $ à 97 $ en un an (moyennes du 3e trimestre)."),
                                ("Les marges de raffinage", "33 $ par baril au 3e trimestre, contre 13,5 $ au 2e."),
                                ("Les résultats annuels, début 2027", "Et le dividende 2026 complet.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net part du groupe ÷ chiffre d\'affaires ; PER = cours ÷ bénéfice par action des 12 derniers mois ; '
             'part du bénéfice versée = dividende ÷ bénéfice par action. Comptes publiés en dollars, convertis en euros (bouton $ / € en haut de la fiche) au taux de référence BCE du 27/11/2026 (1 € = 1,0957 $), y compris les années passées ; cours et dividende en euros (cotation à Paris). '
             'Cours, capitalisation, PER et rendement recalculés chaque soir avec le dernier cours de clôture. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', "D'où vient l'argent", 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    an = 100*(CN['c']/DEBUT-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/tte.png" alt="TotalEnergies" style="height:56px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>TOTALENERGIES ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours et PER au {jj_mm_aaaa(CN["date"])}</b>, {'recalculés chaque soir' if not FIGE else 'figés (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après les résultats de {m["prochains_txt"]}</span></div>{choix_devise()}</div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ok', 'Bénéfice du 3e trimestre', '×2,2', 'sur un an'), tuile('ok', 'Bénéfice sur 9 mois', f"{fr(e(19.511))} Md{SYM()}", '+91 % sur un an'),
                     tuile('ok' if an >= 0 else 'ko', 'Depuis janvier', ('+' if an >= 0 else '−') + fr(abs(an), 0) + ' %', f"cours au {JOUR}"),
                     tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), '12 derniers mois'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
