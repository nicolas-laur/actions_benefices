"""Fiche entreprise Nokia (carrousel n°6, publié le 08/12/2026). Chiffres et sources : episodes/2026-11-25_fiche_nokia/sources.md (mise à jour du 08/12 : clôture du 07/12/2026 ; Ericsson et Cisco convertis au taux BCE du 07/12/2026, 11,214 SEK et 1,0865 $)."""
from composants import *

META = dict(slug='nokia', titre='Que vaut Nokia ?', nom='Nokia', date='2026-12-08', date_txt='08/12/2026', chiffres_au='07/12/2026',
            # comptes : à mettre à jour après chaque publication trimestrielle (site/outils/MAJ_FICHES.md)
            comptes="3e trimestre 2026 (juillet à septembre)", comptes_officiel="Rapport intermédiaire du 3e trimestre 2026, publié le 22/10/2026", comptes_publies='2026-10-22',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des derniers chiffres publiés, sert à l'historique
            prochains_resultats='2027-01-28', date_confirmee=True, prochains_txt='28 janvier 2027 (résultats annuels 2026)', ticker='nokia',
            description="Fiche entreprise Nokia : croissance, rentabilité, solidité, dividende et rivaux (Ericsson, Cisco), comptes du 3e trimestre 2026, PER recalculé chaque soir, sources en lien.",
            accroche="Nvidia a vendu 56 % de ses actions Nokia et le cours est loin de son record de juin. L'IA a fait flamber l'action, puis l'a fait chuter : que disent vraiment ses comptes ?",
            detient=True, pose='loupe', logo='nokia.png')
SEK, USD = 11.214, 1.0865   # taux BCE du 07/12/2026, pour Ericsson (couronnes) et Cisco (dollars)

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; BPA, dividende et actions : derniers comptes publiés ----
from cours import cours, per, fr_per, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours gelé à la valeur ci-dessous
BPA12 = 0.1397         # bénéfice net des 12 derniers mois (782 M€, Stock Analysis) ÷ actions en circulation (sources.md, sections 4 et 0)
ACTIONS = 5.661925037  # milliards d'actions en circulation : 5 742 239 696 − 80 314 659 autodétenues (Nokia, 09/11/2026)
DIV_AN = 0.14          # dividende annuel, versé en 4 fois (0,14 € au plus pour l'exercice 2025)
RECORD = 14.805        # record de clôture, 03/06/2026
CN = cours('nokia', 7.214, '2026-12-07', -1.9, fige=FIGE)
JOUR = jj_mm(CN['date'])
PER_N = per(CN['c'], BPA12)

AN = list(range(2021, 2026))
CA = [22.202, 23.761, 21.138, 19.220, 19.889]; RN = [1.623, 4.250, 0.665, 1.277, 0.651]; MARGE = [7.3, 17.9, 3.1, 6.6, 3.3]
DV = [0, 0.06, 0.11, 0.13, 0.14, 0.14]   # par année de versement, 2021 → 2026

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {AN[i]}", f"{fr(x)} Md€"]
        if i: l.append(f"{'+' if x >= CA[i-1] else '−'}{fr(abs(100*(x/CA[i-1]-1)), 0)} % sur un an")
        t.append('\n'.join(l))
    return t

def _flux():
    v = dict(op=0.933, ip=0.839, fx=0.386, ni=2.158, mo=2.902, au=0.094, ca=5.154, mb=2.176, cr=2.979, ex=0.196, ch=1.980, rn=0.176, im=0.020)
    N = {'op': (170, 40, LIME), 'ip': (170, 130, LIME), 'fx': (170, 215, LIME), 'ni': (340, 120, LIME),
         'mo': (170, 340, TEAL), 'au': (170, 560, GREY), 'ca': (500, 190, INK),
         'mb': (670, 140, GREEN), 'cr': (670, 340, RED), 'ex': (840, 110, GREEN), 'ch': (840, 250, RED),
         'rn': (990, 90, GREEN), 'im': (990, 170, RED)}
    L = [('op', 'ni', v['op'], LIME_R), ('ip', 'ni', v['ip'], LIME_R), ('fx', 'ni', v['fx'], LIME_R),
         ('ni', 'ca', v['ni'], LIME_R), ('mo', 'ca', v['mo'], TEAL_R), ('au', 'ca', v['au'], '#DDDDDD'),
         ('ca', 'mb', v['mb'], GREEN_R), ('ca', 'cr', v['cr'], RED_R), ('mb', 'ex', v['ex'], GREEN_R), ('mb', 'ch', v['ch'], RED_R),
         ('ex', 'rn', v['rn'], GREEN_R), ('ex', 'im', v['im'], RED_R)]
    def p(i): return f"{fr(100*v[i]/v['ca'], 0)} % des ventes"
    f2 = lambda x: fr(x, 2)
    lab = {'op': ('l', [('Optique', 'n'), (f2(v['op']), 'v'), ('+18 %', 's')]),
           'ip': ('l', [('Routeurs IP', 'n'), (f2(v['ip']), 'v'), ('+43 %', 's')]),
           'fx': ('l', [('Fixe', 'n'), (f2(v['fx']), 'v'), ('−22 %', 's')]),
           'ni': ('b', [('Réseaux fixes', 'n'), (fr(v['ni']), 'v'), ('+15 %', 's')]),
           'mo': ('l', [('Antennes mobiles', 'n'), (fr(v['mo']), 'v'), ('+5 %', 's')]),
           'au': ('l', [('Brevets et autres', 'n'), (f2(v['au']), 'v')]),
           'ca': ('t', [("Chiffre d'affaires", 'n'), (fr(v['ca']), 'v'), ('+10 % sur 1 an', 's')]),
           'mb': ('t', [('Marge brute', 'n'), (fr(v['mb']), 'v'), (p('mb'), 's')]),
           'cr': ('b', [('Coût des ventes', 'n'), ('('+fr(v['cr'])+')', 'v')]),
           'ex': ('t', [("Résultat d'exploitation", 'n'), (f2(v['ex']), 'v'), (p('ex'), 's')]),
           'ch': ('b', [('Charges', 'n'), ('('+fr(v['ch'])+')', 'v'), ('dont 1,25 de recherche', 's')]),
           'rn': ('r', [('Résultat net', 'n'), (f2(v['rn']), 'v')]),
           'im': ('r', [('Impôts nets', 'n'), ('('+f2(v['im'])+')', 'v'), ('des produits financiers', 's')])}
    def m(i): return f"{fr(v[i], 3 if v[i] < 1 else 1)} Md€"
    T = {'op': ["Réseaux optiques", m('op'), p('op'), "+18 % sur un an à change constant. Infinera, rachetée en 2025, y est intégrée."],
         'ip': ["Routeurs IP", m('ip'), p('ip'), "+43 % sur un an à change constant."],
         'fx': ["Réseaux fixes (accès)", m('fx'), p('fx'), "−22 % sur un an à change constant."],
         'ni': ["Infrastructures réseau", m('ni'), p('ni'), "+15 % sur un an à change constant : optique, routeurs IP et réseaux fixes."],
         'mo': ["Infrastructures mobiles", m('mo'), p('mo'), "+5 % sur un an à change constant. Antennes 4G et 5G vendues aux opérateurs."],
         'au': ["Brevets et autres", m('au'), "Licences de brevets (Nokia Technologies) : 0,096 Md€ ; autres : −0,002 Md€."],
         'ca': ["Chiffre d'affaires du trimestre", m('ca'), "+10 % sur un an (publié), +9 % à change constant", "3e trimestre 2026, juillet à septembre."],
         'cr': ["Coût des ventes", m('cr'), p('cr')],
         'mb': ["Marge brute", m('mb'), p('mb'), "Ce qui reste une fois les équipements fabriqués."],
         'ch': ["Charges", m('ch'), p('ch'), "Recherche et développement (1,251 Md€), frais commerciaux et administratifs (0,733 Md€), autres produits (+0,004 Md€). Les coûts de restructuration du trimestre (0,357 Md€) sont répartis dans ces lignes."],
         'ex': ["Résultat d'exploitation", m('ex'), p('ex'), "11,7 % des ventes hors restructurations (résultat comparable : 0,605 Md€)."],
         'im': ["Impôts nets des produits financiers", m('im'), "Impôts de 0,080 Md€, moins un résultat financier de +0,051 Md€ et +0,009 Md€ des sociétés associées."],
         'rn': ["Résultat net", m('rn'), p('rn'), "Résultat des activités poursuivies, dont 0,152 Md€ pour les actionnaires de Nokia (part du groupe)."]}
    noms = dict(op='Optique', ip='Routeurs IP', fx='Fixe', ni='Réseaux fixes', mo='Antennes mobiles', au='Brevets et autres', ca="Chiffre d'affaires", mb='Marge brute',
                cr='Coût des ventes', ex="Résultat d'exploitation", ch='Charges', rn='Résultat net', im='Impôts nets')
    P = {'ch': ['flask-outline'], 'rn': ['cash-multiple']}
    return flux(N, L, v, 60, lab, "Compte de résultat de Nokia au 3e trimestre 2026 en rubans : du chiffre d'affaires au résultat net",
                H=620, tips={i: '\n'.join(x) for i, x in T.items()}, noms=noms, pictos=P)

SOURCES = [("Nokia, relations investisseurs : rapport intermédiaire du 3e trimestre 2026 (22/10/2026)", "https://www.nokia.com/about-us/investors/"),
           ("Nokia, rapports annuels 2021 à 2025", "https://www.nokia.com/about-us/investors/results-reports/"),
           ("Nokia, informations sur l'action", "https://www.nokia.com/about-us/investors/share-information/"),
           ("Nokia, actions autodétenues (09/11/2026)", "https://www.nokia.com/newsroom/changes-in-nokia-corporations-own-shares-895250/"),
           ("Nokia, dividende", "https://www.nokia.com/about-us/investors/share-information/dividend/"),
           ("Nvidia, relevés 13F (SEC)", "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001045810&type=13F"),
           ("Stock Analysis, bénéfice des 12 derniers mois de Nokia", "https://stockanalysis.com/stocks/nok/"),
           ("6ix, cours NOKIA (Nasdaq Helsinki)", "https://6ix.com/stock/aquiseu-1nokim/nokia-oyj-1"),
           ("Investing.com, historique du cours NOKIA", "https://www.investing.com/equities/nokia-finland-historical-data"),
           ("Ericsson, relations investisseurs (3e trimestre 2026)", "https://www.ericsson.com/en/investors"),
           ("Cisco, résultats du 1er trimestre de l'exercice 2027 (12/11/2026)", "https://investor.cisco.com/news/news-details/2026/CISCO-REPORTS-FIRST-QUARTER-EARNINGS/default.aspx"),
           ("Banque de France, taux de référence BCE du 07/12/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-12-07")]

def corps(R):
    m = META
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Chiffre d'affaires du trimestre juillet-septembre 2026",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/nokia.png" alt="Logo Nokia" style="height:34px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Ne fait plus de téléphones depuis 2014 (activité vendue à Microsoft, la marque est exploitée sous licence par HMD) : '
              'elle équipe les réseaux des opérateurs et les centres de données (fibre, routeurs).</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par activité</div>' + pbar('Antennes mobiles (5G…)', 56.3, TEAL) + pbar('Réseaux fixes et optiques', 41.9, LIME)
                + pbar('Brevets et autres', 1.9, GREY) + '</div>')
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par région</div>' + pbar('Europe, Moyen-Orient, Afrique', 41.8, '#7FB2EA') + pbar('Amériques', 35.6, '#9AA6B8')
                + pbar('Asie-Pacifique', 22.7, '#9AA6B8') + '</div>') + '</div>'
        + grille(tuile('neutre', 'Cotée à', 'Helsinki', 'plus à Paris depuis le 30/12/2025'), tuile('neutre', 'Capitalisation', f"≈ {fr(cap, 0)} Md€", "5,66 milliards d'actions"),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', f"{fr(CN['c'], 2)} €", fr_var(CN['var']) if CN['var'] is not None else '')),
        R, 'loupe', "Plus de la moitié des ventes vient encore des antennes 4G et 5G vendues aux opérateurs. Le reste, ce sont les réseaux en fibre et les routeurs, la partie qui profite de l'IA. Nokia a quitté la bourse de Paris fin 2025.",
        f"Source : Nokia, rapport du 3e trimestre 2026 (22/10/2026) ; cours de clôture NOKIA du {jj_mm_aaaa(CN['date'])} (Nasdaq Helsinki), recalculé chaque soir. "
        "Capitalisation ≈ cours × 5 661,9 millions d'actions en circulation (hors autodétention, 09/11/2026)."))
    S.append(section(2, 'LA', 'CROISSANCE', "Chiffre d'affaires annuel, en milliards d'euros",
        carte('<figure>' + barres(CA, [str(a) for a in AN], fr, LIME, "Chiffre d'affaires annuel de Nokia en milliards d'euros, de 2021 à 2025", H=380, ident='nc',
                                  tips=_tips_croissance(), nom_barres="Chiffre d'affaires (Md€)") + '</figure>')
        + grille(tuile('ko', 'Sur 4 ans', '−2,7 %/an', '2021 → 2025'), tuile('ok', 'Dernier trimestre', '+9 %', 'à change constant'), tuile('ok', 'Clients IA et cloud', '+123 %', 'ventes du trimestre, sur un an')),
        R, 'court', "Quatre ans de recul : les opérateurs ont freiné leurs achats d'antennes 5G. Depuis peu, ça repart grâce aux centres de données : les ventes aux clients de l'IA et du cloud ont plus que doublé sur un an au dernier trimestre.",
        "Source : Nokia, rapports annuels et rapport du 22/10/2026. Change constant = hors effet des variations de devises."))
    S.append(section(3, "D'OÙ VIENT", "L'ARGENT", "Juillet à septembre 2026, en milliards d'euros", carte('<figure>' + _flux() + '</figure>'), R, None, None,
        "Source : Nokia, rapport du 22/10/2026 (chiffres publiés ; croissance des activités à change constant). Mise en page inspirée de App Economy Insights (How They Make Money)."))
    S.append(section(4, 'LA', 'RENTABILITÉ', "Résultat net part du groupe (Md€) et marge nette, par année",
        carte('<figure>' + barres(RN, [str(a) for a in AN], lambda x: fr(x, 2), GREEN, "Résultat net part du groupe de Nokia par année en milliards d'euros et marge nette", MARGE, H=420, ident='nr',
                                  tips=[f"Exercice {a}\n{fr(rn, 3)} Md€ de résultat net part du groupe\nMarge nette : {fr(mg)} %" for a, rn, mg in zip(AN, RN, MARGE)]) + '</figure>')
        + grille(tuile('neutre', "Marge d'exploitation", '3,8 %', '11,7 % hors restructurations, 3e trimestre'), tuile('ok', '12 derniers mois', '782 M€', 'bénéfice net'),
                 tuile('ko', f'PER au {JOUR}', fr_per(PER_N), 'cours ÷ bénéfice des 12 derniers mois'), mn=260),
        R, 'sceptique', "Nokia garde 3 à 7 € de bénéfice pour 100 € de ventes. Le pic de 2022 est un effet comptable : 2,5 Md€ d'impôts futurs déductibles inscrits au bilan. En 2026, les plans de départs pèsent encore : 1,1 Md€ prévus sur l'année.",
        "Source : Nokia, rapports annuels ; Stock Analysis (bénéfice des 12 derniers mois : 782 M€). PER = cours ÷ (782 M€ ÷ actions en circulation)."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 30/09/2026",
        grille(tuile('ok', 'Trésorerie nette', '+2,6 Md€', 'plus de cash que de dettes (3,4 Md€ fin 2025)'), tuile('ok', 'Cash et placements', '5,0 Md€', 'au total'),
               tuile('ko', 'Flux de trésorerie libre', '−0,2 Md€', 'sur 9 mois'), tuile('ok', "Sur l'année 2025", '+1,5 Md€', 'flux de trésorerie libre'), mn=240)
        + carte('<div class="surtitre">Ce qui pèse en 2026</div><p style="margin:6px 0 0;font-size:18px">Charges de restructuration prévues sur l\'année : <b>environ 1,1 Md€</b> (départs, fermetures, intégration d\'Infinera).</p>'
                '<p class="gris" style="margin:10px 0 0">Trésorerie nette = cash − dettes. Flux de trésorerie libre = l\'argent qui reste après les investissements.</p>'),
        R, 'site_tirelire', "Pas de souci de dette : Nokia a plus de cash que d'emprunts. Mais sa réorganisation coûte cher cette année et le cash généré est négatif sur neuf mois.",
        "Source : Nokia, rapport du 22/10/2026 et rapport annuel 2025."))
    S.append(section(6, 'LE', 'DIVIDENDE', "Par action et par année de versement, en euros",
        carte('<figure>' + barres(DV, [str(a) for a in range(2021, 2027)], lambda x: fr(x, 2) if x else '0', GOLD,
                                  "Dividende de Nokia par action et par année de versement, en euros", H=320, ident='nd',
                                  tips=[f"{a}\n{fr(x, 2)} € par action" for a, x in zip(range(2021, 2027), DV)])
              + '<figcaption class="source">Versé en 4 fois par an. Suspendu fin 2019, repris en 2022.</figcaption></figure>')
        + grille(tuile('ok', 'Hausse depuis 2022', '0,06 → 0,14 €', 'par an'), tuile('neutre', f'Rendement au {JOUR}', f"{fr(100*DIV_AN/CN['c'])} %", '0,14 € par an'),
                 tuile('ko', 'Distribution', '> 100 %', 'du bénéfice 2025'), tuile('neutre', 'Prochain versement', 'Février 2027', '0,03 € au plus'), mn=240),
        R, 'reflechit', "Le dividende remonte depuis 2022, mais Nokia verse plus que son bénéfice de 2025 (environ 0,12 € par action) : il puise dans sa trésorerie. Action finlandaise : impôt retenu en Finlande, récupérable en partie.",
        "Source : Nokia, page dividende (0,14 € au plus pour l'exercice 2025, solde de 0,03 € au plus prévu début février 2027). BPA 2025 ≈ 651 M€ ÷ 5,6 milliards d'actions."))
    riv = [('Nokia', 'nokia.png', 5.154, '+9 %', '3,8 %*'), ('Ericsson', 'eric.png', 59.478/SEK, '+7 %', '14,9 %'), ('Cisco', 'csco.png', 18.517/USD, '+24 %', '30,2 %')]
    def _logo(n, lg):
        if lg == 'eric.png': return f'<span style="display:inline-flex;align-items:center;gap:6px"><img src="{R}assets/img/eric.png" alt="" style="height:24px;width:auto"><b style="color:#0082F0">ERICSSON</b></span>'
        return f'<img src="{R}assets/img/{lg}" alt="{n}" style="height:{16 if lg == "nokia.png" else 30}px;width:auto;max-width:130px">'
    rows = ''.join(f'<tr><td>{_logo(n, lg)}</td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{ca/17.1*70:.0f}%"></span><b>{fr(ca)} Md€</b></div></td>'
                   f'<td style="font-weight:700;color:{GREEN}">{g}</td><td style="font-weight:800;font-size:20px">{mo}</td></tr>' for n, lg, ca, g, mo in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_balance')(7, 'FACE À SES', 'RIVAUX', "Trimestre juillet-septembre 2026 (août-octobre pour Cisco)",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Chiffre d\'affaires du trimestre</th><th scope="col">Croissance sur un an</th><th scope="col">Marge d\'exploitation publiée</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'reflechit', "Face à Ericsson, son jumeau suédois, Nokia vend autant mais gagne beaucoup moins ce trimestre, plombé par ses restructurations. Cisco, déjà passé en fiche, est trois fois plus gros.",
        "Croissance à change constant (Nokia), organique (Ericsson), publiée (Cisco). * Nokia : 11,7 % de marge hors restructurations. "
        "Ericsson et Cisco convertis au taux BCE du 07/12/2026 : 1 € = 11,214 SEK ; 1 € = 1,0865 $. Sources : résultats publiés."))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Les commandes liées à l'IA", "1,5 Md€ de commandes IA et cloud au dernier trimestre."),
                                ("Les résultats annuels du 28 janvier", "Objectif 2026 : 2,1 à 2,6 Md€ de résultat d'exploitation (hors restructurations)."),
                                ("Les ventes d'actions de Nvidia", "Il lui en restait 72,9 millions fin septembre, contre 166,4 millions fin juin.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net part du groupe ÷ chiffre d\'affaires ; PER = cours ÷ bénéfice par action des 12 derniers mois ; '
             'rendement = dividende annuel ÷ cours. Comptes en euros (normes IFRS) ; Ericsson et Cisco convertis au taux de référence BCE du 07/12/2026. '
             'Cours, capitalisation, PER et rendement recalculés chaque soir avec le dernier cours de clôture. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', "D'où vient l'argent", 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    chute = 100*(CN['c']/RECORD-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/nokia.png" alt="Nokia" style="height:34px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>NOKIA ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours et PER au {jj_mm_aaaa(CN["date"])}</b>, {'recalculés chaque soir' if not FIGE else 'figés (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après les résultats du {m["prochains_txt"]}</span><span class="alerte">Je détiens des actions Nokia</span></div></div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ok', 'Dernier trimestre', '+9 %', 'à change constant'), tuile('ok', 'Clients IA et cloud', '+123 %', 'ventes du trimestre, sur un an'),
                     tuile('ko' if chute < 0 else 'ok', 'Depuis le record du 03/06', ('+' if chute >= 0 else '−') + fr(abs(chute), 0) + ' %', f"cours au {JOUR}"),
                     tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), '12 derniers mois'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
