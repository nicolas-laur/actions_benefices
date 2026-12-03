"""Fiche entreprise Cisco (carrousel n°3, publié le 03/12/2026). Chiffres et sources : episodes/2026-11-25_fiche_cisco/sources.md (mise à jour du 03/12 : clôture du 02/12/2026 ; comptes publiés en dollars, convertis au taux BCE du 02/12/2026, 1,0856)."""
from composants import *

META = dict(slug='cisco', titre='Que vaut Cisco ?', nom='Cisco', date='2026-12-03', date_txt='03/12/2026', chiffres_au='02/12/2026',
            # comptes : à mettre à jour après chaque publication trimestrielle (site/outils/MAJ_FICHES.md)
            comptes="1er trimestre de l'exercice 2027 (août à octobre 2026)", comptes_officiel="1er trimestre de l'exercice 2027, clos le 24/10/2026 (Cisco clôture fin juillet)", comptes_publies='2026-11-12',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des comptes, sert à l'historique
            prochains_resultats='2027-02-10', date_confirmee=False, prochains_txt="mi-février 2027 (2e trimestre de l'exercice 2027)", ticker='csco',
            description="Fiche entreprise Cisco : croissance, rentabilité, solidité, dividende et rivaux (Arista, HPE), comptes du trimestre clos le 24/10/2026, PER recalculé chaque soir, sources en lien.",
            accroche="Ses ventes viennent de bondir de 24 %, sa plus forte croissance depuis plus de 15 ans, et pourtant l'action reste sous son record du 4 juin. Que disent vraiment ses comptes ?",
            detient=True, devise='USD', pose='loupe', logo='csco.png')
EUR = 1.0856          # taux BCE du 02/12/2026, pour convertir les comptes (figés jusqu'au prochain trimestre), années passées comprises
def UNITE(): return dv('de dollars', "d'euros")
def e(x): return cv(x)   # montant publié → devise affichée (bouton $ / €, composants.devise)

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; BPA, dividende et actions : derniers comptes publiés ----
from cours import cours, taux, per, fr_per, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours et taux gelés aux valeurs ci-dessous
BPA12 = 3.75           # BPA dilué des 12 derniers mois, en $ : 3,33 − 0,72 + 1,14 (sources.md, section 4)
ACTIONS = 3.942448     # milliards d'actions en circulation au 12/11/2026 (page de garde du 10-Q)
DIV_AN = 1.68          # dividende annuel actuel, 4 × 0,42 $
RECORD = 130.00        # record de clôture des 12 derniers mois, 04/06/2026
CN = cours('csco', 101.44, '2026-12-02', None, fige=FIGE)
TX, TX_DATE = taux(1.0856, '2026-12-02', fige=FIGE)
JOUR = jj_mm(CN['date'])
PER_N = per(CN['c'], BPA12)

AN = list(range(2022, 2027))
CA = [51.557, 56.998, 53.803, 56.654, 63.325]; RN = [11.812, 12.613, 10.320, 10.180, 13.267]
MARGE = [22.9, 22.1, 19.2, 18.0, 21.0]; BPA = [2.82, 3.07, 2.54, 2.55, 3.33]
DV = [1.13, 1.28, 1.38, 1.43, 1.47, 1.51, 1.55, 1.59, 1.63, 1.67]   # dividende par action et par année civile de versement, en $ (2017 → 2026)

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {AN[i]} (clos fin juillet)", md(x)]
        if i: l.append(f"{'+' if x >= CA[i-1] else '−'}{fr(abs(100*(x/CA[i-1]-1)), 0)} % sur un an (en dollars)")
        t.append('\n'.join(l))
    return t

def _flux():
    d = dict(re=11.132, se=2.120, co=1.136, ob=0.279, pr=14.667, sv=3.850, ca=18.517, mb=11.788, cr=6.729, ex=5.598, ch=6.190, rn=4.552, im=1.046)
    v = {i: e(x) for i, x in d.items()}
    N = {'re': (170, 70, LIME), 'se': (170, 300, LIME), 'co': (170, 380, LIME), 'ob': (170, 450, LIME),
         'pr': (340, 120, LIME), 'sv': (340, 420, TEAL), 'ca': (500, 170, INK),
         'mb': (670, 130, GREEN), 'cr': (670, 420, RED), 'ex': (840, 90, GREEN), 'ch': (840, 300, RED),
         'rn': (990, 70, GREEN), 'im': (990, 230, RED)}
    L = [('re', 'pr', v['re'], LIME_R), ('se', 'pr', v['se'], LIME_R), ('co', 'pr', v['co'], LIME_R), ('ob', 'pr', v['ob'], LIME_R),
         ('pr', 'ca', v['pr'], LIME_R), ('sv', 'ca', v['sv'], TEAL_R),
         ('ca', 'mb', v['mb'], GREEN_R), ('ca', 'cr', v['cr'], RED_R), ('mb', 'ex', v['ex'], GREEN_R), ('mb', 'ch', v['ch'], RED_R),
         ('ex', 'rn', v['rn'], GREEN_R), ('ex', 'im', v['im'], RED_R)]
    def p(i): return f"{fr(100*d[i]/d['ca'], 0)} % des ventes"
    f2 = lambda x: fr(x, 2) if x < 1 else fr(x)
    lab = {'re': ('l', [('Réseau', 'n'), (fr(v['re']), 'v'), ('+43 % sur 1 an', 's')]),
           'se': ('l', [('Sécurité', 'n'), (fr(v['se']), 'v')]),
           'co': ('l', [('Collaboration', 'n'), (fr(v['co']), 'v')]),
           'ob': ('l', [('Observabilité', 'n'), (f2(v['ob']), 'v')]),
           'pr': ('t', [('Produits', 'n'), (fr(v['pr']), 'v'), ('+32 % sur 1 an', 's')]),
           'sv': ('b', [('Services', 'n'), (fr(v['sv']), 'v'), ('+1 % sur 1 an', 's')]),
           'ca': ('t', [("Chiffre d'affaires", 'n'), (fr(v['ca']), 'v'), ('+24 % sur 1 an', 's')]),
           'mb': ('t', [('Marge brute', 'n'), (fr(v['mb']), 'v'), (p('mb'), 's')]),
           'cr': ('b', [('Coût des ventes', 'n'), ('('+fr(v['cr'])+')', 'v')]),
           'ex': ('t', [("Résultat d'exploitation", 'n'), (fr(v['ex']), 'v'), ('30 % des ventes, +66 %', 's')]),
           'ch': ('b', [('Charges', 'n'), ('('+fr(v['ch'])+')', 'v'), (f"dont {fr(e(2.423))} de recherche", 's')]),
           'rn': ('r', [('Résultat net', 'n'), (fr(v['rn']), 'v'), (p('rn'), 's')]),
           'im': ('r', [('Impôts et intérêts', 'n'), ('('+fr(v['im'])+')', 'v')])}
    def m(i): return md(d[i])
    T = {'re': ["Équipements réseau", m('re'), p('re'), "+43 % sur un an. Routeurs, commutateurs, Wi-Fi."],
         'se': ["Cybersécurité", m('se'), p('se'), "+7 % sur un an."],
         'co': ["Collaboration (Webex)", m('co'), p('co'), "+8 % sur un an."],
         'ob': ["Observabilité (Splunk)", m('ob'), p('ob'), "+2 % sur un an."],
         'pr': ["Produits", m('pr'), p('pr'), "+32 % sur un an."],
         'sv': ["Services (maintenance…)", m('sv'), p('sv'), "+1 % sur un an."],
         'ca': ["Chiffre d'affaires du trimestre", m('ca'), "+24 % sur un an", "1er trimestre de l'exercice 2027, clos le 24/10/2026 (août à octobre 2026)."],
         'cr': ["Coût des ventes", m('cr'), p('cr')],
         'mb': ["Marge brute", m('mb'), p('mb')],
         'ch': ["Charges", m('ch'), p('ch'), f"Dont {fr(e(2.423))} Md{SYM()} de recherche, {fr(e(2.831))} Md{SYM()} de ventes et marketing, {fr(e(0.717))} Md{SYM()} de frais généraux, amortissement des incorporels et restructuration."],
         'ex': ["Résultat d'exploitation", m('ex'), p('ex'), "+66 % sur un an. Ce que rapporte l'activité elle-même, avant intérêts et impôts."],
         'im': ["Impôts et intérêts", m('im'), f"Impôts de {fr(e(0.943))} Md{SYM()}, intérêts et divers nets de {fr(e(0.103))} Md{SYM()}."],
         'rn': ["Résultat net", m('rn'), p('rn'), "Le bénéfice du trimestre."]}
    noms = dict(re='Réseau', se='Sécurité', co='Collaboration', ob='Observabilité', pr='Produits', sv='Services', ca="Chiffre d'affaires", mb='Marge brute',
                cr='Coût des ventes', ex="Résultat d'exploitation", ch='Charges', rn='Résultat net', im='Impôts et intérêts')
    P = {'re': ['server'], 'ch': ['flask-outline'], 'rn': ['cash-multiple']}
    return flux(N, L, v, 17, lab, "Compte de résultat de Cisco au 1er trimestre de l'exercice 2027 en rubans : du chiffre d'affaires au résultat net",
                H=620, tips={i: '\n'.join(x) for i, x in T.items()}, noms=noms, pictos=P)

SOURCES = [("Cisco, résultats du 1er trimestre de l'exercice 2027 (12/11/2026)", "https://investor.cisco.com/news/news-details/2026/CISCO-REPORTS-FIRST-QUARTER-EARNINGS/default.aspx"),
           ("Cisco, rapport trimestriel 10-Q du 1er trimestre de l'exercice 2027", "https://s21.q4cdn.com/812015656/files/doc_financials/2027/q1/8fe74d4a-f316-4685-b427-2d969b770083.pdf"),
           ("Cisco, résultats du 4e trimestre et de l'exercice 2026 (12/08/2026)", "https://s21.q4cdn.com/812015656/files/doc_news/CISCO-REPORTS-FOURTH-QUARTER-AND-FISCAL-YEAR-2026-EARNINGS-2026.pdf"),
           ("Cisco, rapport annuel 10-K de l'exercice 2024 (SEC)", "https://www.sec.gov/Archives/edgar/data/858877/000085887724000017/csco-20240727.htm"),
           ("Cisco, rapport annuel 2024 aux actionnaires (SEC)", "https://www.sec.gov/Archives/edgar/data/858877/000110465924109864/tm2414474d4_ars.pdf"),
           ("Cisco, résultats du 4e trimestre et de l'exercice 2024", "https://investor.cisco.com/files/doc_news/CISCO-REPORTS-FOURTH-QUARTER-AND-FISCAL-YEAR-2024-EARNINGS-2024.pdf"),
           ("Cisco, introduction en bourse de 1990 (site patrimoine)", "https://heritage.cisco.com/1990_ipo/"),
           ("Cisco, cours de l'action", "https://investor.cisco.com/stock-info/stock-quote/default.aspx"),
           ("Trefis, record de clôture du 04/06/2026", "https://www.trefis.com/stock/csco/articles/625275/what-is-behind-the-move-in-cisco-stock/2026-11-16"),
           ("Stock Analysis, historique des dividendes de Cisco", "https://stockanalysis.com/stocks/csco/dividend/"),
           ("Digrin, historique des dividendes de Cisco", "https://www.digrin.com/stocks/detail/CSCO/"),
           ("Arista Networks, résultats du 3e trimestre 2026 (SEC)", "https://www.sec.gov/Archives/edgar/data/0001596532/000159653226000252/ex991q326-earningsrelease.htm"),
           ("Arista Networks, résultats du 4e trimestre 2025 (SEC)", "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000010/ex991q425-earningsrelease.htm"),
           ("HPE, résultats du 3e trimestre de l'exercice 2026 (SEC)", "https://www.sec.gov/Archives/edgar/data/0001645590/000164559026000078/ex-991x922026x8k.htm"),
           ("Constellation Research, résultats de HPE de l'exercice 2025", "https://www.constellationr.com/insights/news/hpe-delivers-solid-q4-results-server-sales-fall"),
           ("Banque de France, taux de référence BCE du 02/12/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-12-02")]

def corps(R):
    m = META; devise(META['devise'], EUR)
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Chiffre d'affaires du trimestre clos le 24/10/2026",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/csco.png" alt="Logo Cisco" style="height:56px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Fabrique ce qui relie les ordinateurs : routeurs, commutateurs, Wi-Fi. Vend aussi cybersécurité et logiciels.</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">D\'où vient l\'argent</div>' + pbar('Équipements réseau', 60.1, TEAL) + pbar('Services (maintenance…)', 20.8, TEAL)
                + pbar('Cybersécurité', 11.4, LIME) + pbar('Collaboration (Webex)', 6.1, LIME) + pbar('Observabilité (Splunk)', 1.5, GREY) + '</div>')
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par région</div>' + pbar('Amériques', 62.1, '#7FB2EA') + pbar('Europe, Moyen-Orient, Afrique', 24.1, '#9AA6B8')
                + pbar('Asie-Pacifique', 13.8, '#9AA6B8') + '</div>') + '</div>'
        + grille(tuile('neutre', 'En bourse depuis', '1990', 'Nasdaq, compte-titres'), tuile('neutre', 'Capitalisation', *dv((f"≈ {fr(cap, 0)} Md$", f"≈ {fr(cap/TX, 0)} Md€"), (f"≈ {fr(cap/TX, 0)} Md€", f"≈ {fr(cap, 0)} Md$"))),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', dv(f"{fr(CN['c'], 2)} $", f"{fr(CN['c']/TX, 2)} €"), dv(f"{fr(CN['c']/TX, 2)} €", f"{fr(CN['c'], 2)} $") + (', ' + fr_var(CN['var']) if CN['var'] is not None else ''))),
        R, 'loupe', dv("6 dollars sur 10", "6 euros sur 10") + " viennent encore du matériel réseau. Le rachat de Splunk en 2024 (28 Md$, le plus gros de son histoire) a ajouté logiciels et cybersécurité. Plus de 6 ventes sur 10 se font sur le continent américain.",
        f"Source : Cisco, communiqué du 12/11/2026 ; cours de clôture CSCO du {jj_mm_aaaa(CN['date'])} (Nasdaq), recalculé chaque soir ; 1 € = {fr(TX, 4)} $ (BCE, {jj_mm_aaaa(TX_DATE)}). "
        "Capitalisation ≈ cours × 3,94 milliards d'actions."))
    S.append(section(2, 'LA', 'CROISSANCE', f"Chiffre d'affaires par exercice (clos fin juillet), en milliards {UNITE()}",
        carte('<figure>' + barres([e(x) for x in CA], [str(a) for a in AN], fr, LIME, f"Chiffre d'affaires annuel de Cisco en milliards {UNITE()}, exercices 2022 à 2026", H=380, ident='cc',
                                  tips=_tips_croissance(), nom_barres=f"Chiffre d'affaires (Md{SYM()})") + '</figure>')
        + grille(tuile('ok', 'Sur 4 ans', '+5,3 %/an', '2022 → 2026'), tuile('ok', 'Dernier trimestre', '+24 %', 'sur un an'), tuile('ok', '12 derniers mois', f"{fr(e(66.959))} Md{SYM()}", "chiffre d'affaires")),
        R, 'court', "Croissance lente pendant 4 ans, avec un recul en 2024 : les clients finissaient d'installer le matériel déjà commandé. Puis +24 % au dernier trimestre, du jamais vu depuis plus de 15 ans, grâce à l'IA.",
        "Source : Cisco, 10-K et communiqués (variations calculées en dollars). Exercice 2026 = août 2025 à juillet 2026. " + dv("", f"1 € = {fr(EUR, 4)} $ (BCE, 02/12/2026), taux appliqué à toutes les années.")))
    S.append(section(3, "D'OÙ VIENT", "L'ARGENT", f"Août à octobre 2026 (1er trimestre de l'exercice 2027), en milliards {UNITE()}", carte('<figure>' + _flux() + '</figure>'), R, None, None,
        "Source : Cisco, résultats du 12/11/2026" + dv("", " (CA 18,5 Md$), convertis au taux BCE du 02/12/2026") + ". Mise en page inspirée de App Economy Insights (How They Make Money)."))
    S.append(section(4, 'LA', 'RENTABILITÉ', f"Résultat net (Md{SYM()}) et marge nette, par exercice",
        carte('<figure>' + barres([e(x) for x in RN], [str(a) for a in AN], fr, GREEN, f"Résultat net de Cisco par exercice en milliards {UNITE()} et marge nette", MARGE, H=420, ident='cn',
                                  tips=[f"Exercice {a}\n{md(rn)} de résultat net\nMarge nette : {fr(mg)} %\nBPA : {fr(cv(b), 2)} {SYM()} ({fr(cv_autre(b), 2)} {SYM_AUTRE()})"
                                        for a, rn, mg, b in zip(AN, RN, MARGE, BPA)]) + '</figure>')
        + grille(tuile('ok', 'BPA 2026', f"{fr(e(3.33), 2)} {SYM()}", dv('exercice 2026', '3,33 $')), tuile('ok', 'Marge nette', '22,3 %', '12 derniers mois'),
                 tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), 'cours ÷ bénéfice par action, 12 mois'), mn=240),
        R, 'reflechit', dv("Sur 100 $ de ventes, Cisco garde 21 $", "Sur 100 € de ventes, Cisco garde 21 €") + " de bénéfice net. Le creux de 2024-2025 : des ventes en recul, puis le coût du rachat de Splunk (amortissements, intérêts de la dette).",
        "Source : Cisco, 10-K et communiqués. BPA = bénéfice par action dilué. PER = cours ÷ bénéfice par action des 12 derniers mois (3,75 $)."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 24/10/2026, flux sur 12 mois",
        grille(tuile('ko', 'Dette', f"{fr(e(29.799))} Md{SYM()}", 'surtout pour Splunk'), tuile('ok', 'Trésorerie', f"{fr(e(15.845))} Md{SYM()}", 'cash et placements'),
               tuile('ok', 'Flux de trésorerie libre', f"{fr(e(13.733))} Md{SYM()}", 'sur 12 mois'), tuile('neutre', 'Dette nette', f"{fr(e(13.954))} Md{SYM()}", '≈ 1 an de flux libre'), mn=240)
        + carte(f'<div class="surtitre">Rendu aux actionnaires</div><p style="margin:6px 0 0;font-size:18px">Exercice 2026 : <b>{fr(e(12.659))} Md{SYM()}</b>, soit 99 % du flux de trésorerie libre '
                f'({fr(e(6.553))} Md{SYM()} de dividendes, {fr(e(6.106))} Md{SYM()} de rachats d\'actions).</p>'
                '<p class="gris" style="margin:10px 0 0">Dette nette = dettes − cash. Flux de trésorerie libre = l\'argent qui reste après les investissements. Rachat d\'actions = chaque action restante pèse un peu plus.</p>'),
        R, 'site_tirelire', "Cisco s'est endettée pour racheter Splunk, mais un an de flux de trésorerie libre suffirait à rembourser sa dette nette. En attendant, elle rend presque tout ce qu'elle gagne à ses actionnaires.",
        "Source : Cisco, communiqués du 12/08 et du 12/11/2026 ; 10-Q du 1er trimestre. Flux de trésorerie libre = flux d'exploitation − investissements matériels. " + dv("", "Dollars convertis au taux BCE du 02/12/2026.")))
    S.append(section(6, 'LE', 'DIVIDENDE', f"Par action et par année de versement, en {dv('dollars', 'euros')}",
        carte('<figure>' + barres([e(x) for x in DV], [str(a) for a in range(2017, 2027)], lambda x: fr(x, 2), GOLD,
                                  f"Dividende de Cisco par action et par année de versement, en {dv('dollars', 'euros')}", H=320, ident='cd',
                                  tips=[f"{a}\n{fr(cv(x), 2)} {SYM()} par action ({fr(cv_autre(x), 2)} {SYM_AUTRE()})" for a, x in zip(range(2017, 2027), DV)])
              + '<figcaption class="source">Années 2017 à 2026, somme des 4 versements. Premier dividende en 2011.</figcaption></figure>')
        + grille(tuile('ok', "15 hausses d'affilée", '0,42 $', 'par trimestre'), tuile('neutre', f'Rendement au {JOUR}', f"{fr(100*DIV_AN/CN['c'])} %", '1,68 $ par an'),
                 tuile('neutre', 'Distribution', f"{fr(100*DIV_AN/BPA12, 0)} %", 'du bénéfice'), tuile('neutre', 'Prochain versement', '20/01/2027', 'détachement le 04/01'), mn=240),
        R, 'site_trophee', "Cisco relève son dividende chaque année depuis 2012 : +48 % depuis 2017. Il reste moins de la moitié de son bénéfice, le reste part surtout en rachats d'actions. Action américaine : compte-titres, pas de PEA.",
        "Source : Cisco, communiqué du 12/11/2026 ; historique des versements (Digrin, Stock Analysis). Distribution = 1,68 $ ÷ 3,75 $ de bénéfice par action des 12 derniers mois."))
    riv = [('Cisco', 'csco.png', 22.3, '+24 %', 66.959), ('Arista', 'anet.png', 40.0, '+58 %', 11.890), ('HPE', 'hpe.png', 6.4, '+34 %', 41.870)]
    rows = ''.join(f'<tr><td><img src="{R}assets/img/{lg}" alt="{n}" style="height:{34 if lg == "csco.png" else 22}px;width:auto;max-width:130px"></td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{pm/40*70:.0f}%"></span><b>{fr(pm, 0)} {SYM()}</b></div></td>'
                   f'<td style="font-weight:700;color:{GREEN}">{g}</td><td style="font-weight:800;font-size:20px">{fr(e(ca), 0)} Md{SYM()}</td></tr>' for n, lg, pm, g, ca in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_balance')(7, 'FACE À SES', 'RIVAUX', "Douze derniers mois publiés par chacun",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Bénéfice net pour 100 {SYM()} de ventes</th><th scope="col">Croissance du dernier trimestre</th><th scope="col">Chiffre d\'affaires sur 12 mois</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'haussement', "Arista, spécialiste des réseaux de centres de données, grandit plus vite et garde " + dv("40 $ pour 100 $", "40 € pour 100 €") + " de ventes. Cisco reste le géant : six fois les ventes d'Arista.",
        "Derniers trimestres clos fin octobre (Cisco), fin septembre (Arista), fin juillet (HPE). HPE (serveurs, stockage, réseau) a racheté Juniper en 2025. Sources : résultats publiés par Cisco, Arista et HPE."
        + dv("", " Taux BCE du 02/12/2026 : 1 € = 1,0856 $.")))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Le dividende du 20 janvier", "0,42 $ par action, détachement le 4 janvier."),
                                ("Les résultats de mi-février", "Prévision de Cisco : 18,0 à 18,2 Md$ de ventes au trimestre."),
                                ("Les commandes liées à l'IA", "9 Md$ de ventes visées sur l'exercice, 2 fois plus qu'en 2026.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net ÷ chiffre d\'affaires ; PER = cours ÷ bénéfice par action des 12 derniers mois ; '
             'flux de trésorerie libre = flux d\'exploitation − investissements matériels ; dette nette = dettes financières − trésorerie et placements ; part du bénéfice versée = dividende ÷ bénéfice par action. '
             'Chiffres comptables publiés par Cisco en dollars (normes américaines, exercices clos fin juillet), convertis en euros (bouton $ / € en haut de la fiche) au taux de référence BCE du 02/12/2026 (1 € = 1,0856 $), y compris les années passées ; '
             'cours, capitalisation, PER et rendement recalculés chaque soir avec le dernier cours de clôture et le dernier taux BCE. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', "D'où vient l'argent", 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    chute = 100*(CN['c']/RECORD-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/csco.png" alt="Cisco" style="height:56px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>CISCO ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours et PER au {jj_mm_aaaa(CN["date"])}</b>, {'recalculés chaque soir' if not FIGE else 'figés (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après les résultats de {m["prochains_txt"]}</span><span class="alerte">Je détiens des actions Cisco</span></div>{choix_devise()}</div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ok', 'Ventes du dernier trimestre', '+24 %', 'sur un an'), tuile('ok', 'Marge nette', '22,3 %', '12 derniers mois'),
                     tuile('ko' if chute < 0 else 'ok', 'Depuis le record du 04/06', ('+' if chute >= 0 else '−') + fr(abs(chute), 0) + ' %', f"cours au {JOUR}"),
                     tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), '12 derniers mois'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
