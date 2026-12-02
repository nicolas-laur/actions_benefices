"""Fiche entreprise McDonald's (carrousel n°9, publié le 01/12/2026). Chiffres et sources : episodes/2026-11-29_fiche_mcdonalds/sources.md (clôture du 27/11/2026 ; comptes publiés en dollars, convertis au taux BCE du 27/11/2026, 1,0957)."""
from composants import *

META = dict(slug='mcdonalds', titre="Que vaut McDonald's ?", nom="McDonald's", date='2026-12-01', date_txt='01/12/2026', chiffres_au='27/11/2026',
            # comptes : à mettre à jour après chaque publication trimestrielle (site/outils/MAJ_FICHES.md)
            comptes="3e trimestre 2026", comptes_officiel="Comptes du 3e trimestre 2026, publiés le 04/11/2026 (en dollars)", comptes_publies='2026-11-04',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des comptes, sert à l'historique
            prochains_resultats='2027-02-10', date_confirmee=False, prochains_txt='début février 2027 (résultats annuels 2026)', ticker='mcd',
            description="Fiche entreprise McDonald's : croissance, rentabilité, solidité, dividende et rivaux (Yum! Brands, Restaurant Brands International), comptes du 3e trimestre 2026, PER recalculé chaque soir, sources en lien.",
            accroche="50 ans de dividende en hausse, et une action 17 % sous son plus haut de l'année. Les Américains vont un peu moins chez McDo : que disent vraiment ses comptes ?",
            detient=False, devise='USD', pose='loupe', logo='mcd.png')
EUR = 1.0957          # taux BCE du 27/11/2026, pour convertir les comptes (figés jusqu'au prochain trimestre), années passées comprises
def UNITE(): return dv('de dollars', "d'euros")
def e(x): return cv(x)   # montant publié → devise affichée (bouton $ / €, composants.devise)

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; BPA, dividende et actions : derniers comptes publiés ----
from cours import cours, taux, per, fr_per, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours et taux gelés aux valeurs ci-dessous
BPA12 = 12.64          # BPA dilué des 12 derniers mois, en $ : 9,61 (9 mois 2026) + 3,03 (4e trimestre 2025) (sources.md, section 4)
ACTIONS = 0.70578      # milliards d'actions (705,78 millions, sources.md, section 0)
DIV_AN = 7.72          # dividende annuel actuel, 4 × 1,93 $
HAUT = 341.75          # plus haut sur 52 semaines au 27/11/2026
CN = cours('mcd', 282.62, '2026-11-27', -0.31, fige=FIGE)
TX, TX_DATE = taux(1.0957, '2026-11-27', fige=FIGE)
JOUR = jj_mm(CN['date'])
PER_N = per(CN['c'], BPA12)

AN = list(range(2021, 2026))
CA = [23.223, 23.183, 25.494, 25.920, 26.885]; RN = [7.545, 6.177, 8.469, 8.223, 8.563]; MARGE = [32.5, 26.6, 33.2, 31.7, 31.9]
DV = [5.25, 5.66, 6.23, 6.78, 7.17, 7.51]   # dividende par action et par année de versement, en $ (2021 → 2026)

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {AN[i]}", md(x)]
        if i: l.append(f"{'+' if x >= CA[i-1] else '−'}{fr(abs(100*(x/CA[i-1]-1)), 0)} % sur un an (en dollars)")
        t.append('\n'.join(l))
    return t

def _flux():
    d = dict(fr=4.487, pr=2.480, au=0.189, ca=7.157, mr=4.215, cr=2.942, ro=3.595, fg=0.620, rn=2.486, im=1.109)
    v = {i: e(x) for i, x in d.items()}
    N = {'fr': (170, 90, TEAL), 'pr': (170, 330, LIME), 'au': (170, 480, GREY),
         'ca': (420, 150, INK), 'mr': (640, 110, GREEN), 'cr': (640, 390, RED), 'ro': (840, 90, GREEN), 'fg': (840, 330, RED),
         'rn': (990, 80, GREEN), 'im': (990, 290, RED)}
    L = [('fr', 'ca', v['fr'], TEAL_R), ('pr', 'ca', v['pr'], LIME_R), ('au', 'ca', v['au'], 'rgba(154,166,184,.30)'),
         ('ca', 'mr', v['mr'], GREEN_R), ('ca', 'cr', v['cr'], RED_R), ('mr', 'ro', v['ro'], GREEN_R), ('mr', 'fg', v['fg'], RED_R),
         ('ro', 'rn', v['rn'], GREEN_R), ('ro', 'im', v['im'], RED_R)]
    lab = {'fr': ('l', [('Loyers et redevances', 'n'), (fr(v['fr']), 'v'), ('des franchisés', 's')]),
           'pr': ('l', [('Ses propres restaurants', 'n'), (fr(v['pr']), 'v')]),
           'au': ('l', [('Autres', 'n'), (fr(v['au']), 'v')]),
           'ca': ('t', [("Chiffre d'affaires", 'n'), (fr(v['ca']), 'v'), ('+1 % sur 1 an', 's')]),
           'mr': ('t', [('Marge des restaurants', 'n'), (fr(v['mr']), 'v')]),
           'cr': ('b', [('Coûts des restaurants', 'n'), ('('+fr(v['cr'])+')', 'v'), ('nourriture, salaires, loyers', 's')]),
           'ro': ('t', [("Résultat d'exploitation", 'n'), (fr(v['ro']), 'v'), ('50 % du CA', 's')]),
           'fg': ('b', [('Frais généraux', 'n'), ('('+fr(v['fg'])+')', 'v'), ('nets', 's')]),
           'rn': ('r', [('Résultat net', 'n'), (fr(v['rn']), 'v'), ('35 % du CA', 's')]),
           'im': ('r', [('Impôts et intérêts', 'n'), ('('+fr(v['im'])+')', 'v')])}
    def m(i): return md(d[i])
    T = {'fr': ["Revenus des restaurants franchisés", m('fr'), "62,7 % du chiffre d'affaires", "Loyers et redevances payés par les franchisés."],
         'pr': ["Ventes des restaurants en propre", m('pr'), "34,7 % du chiffre d'affaires", "Restaurants exploités par McDonald's lui-même."],
         'au': ["Autres revenus", m('au'), "2,6 % du chiffre d'affaires"],
         'ca': ["Chiffre d'affaires du trimestre", m('ca'), "+1 % sur un an", "3e trimestre 2026 (juillet à septembre)."],
         'cr': ["Coûts des restaurants", m('cr'), f"Charges des restaurants en propre ({fr(e(2.088))} Md{SYM()}), loyers des restaurants franchisés ({fr(e(0.687))} Md{SYM()}) et autres charges de restaurants ({fr(e(0.167))} Md{SYM()})."],
         'mr': ["Marge des restaurants", m('mr'), "Chiffre d'affaires moins les coûts des restaurants."],
         'fg': ["Frais généraux nets", m('fg'), f"Frais généraux de {fr(e(0.759))} Md{SYM()} (dont {fr(e(0.118))} Md{SYM()} d'amortissements), moins {fr(e(0.139))} Md{SYM()} d'autres produits d'exploitation nets."],
         'ro': ["Résultat d'exploitation", m('ro'), "50,2 % du chiffre d'affaires", "Ce que rapporte l'activité elle-même, avant intérêts et impôts."],
         'im': ["Impôts et intérêts", m('im'), f"Impôts de {fr(e(0.702))} Md{SYM()} et intérêts de {fr(e(0.408))} Md{SYM()}, autres éléments non opérationnels compris."],
         'rn': ["Résultat net", m('rn'), "34,7 % du chiffre d'affaires", "Le bénéfice du trimestre."]}
    noms = dict(fr='Loyers et redevances', pr='Propres restaurants', au='Autres', ca="Chiffre d'affaires", mr='Marge des restaurants',
                cr='Coûts des restaurants', ro="Résultat d'exploitation", fg='Frais généraux', rn='Résultat net', im='Impôts et intérêts')
    P = {'fr': ['domain'], 'rn': ['cash-multiple']}
    return flux(N, L, v, 42, lab, "Compte de résultat de McDonald's au 3e trimestre 2026 en rubans : du chiffre d'affaires au résultat net",
                H=600, tips={i: '\n'.join(x) for i, x in T.items()}, noms=noms, pictos=P)

SOURCES = [("McDonald's, résultats du 3e trimestre 2026 (04/11/2026, SEC)", "https://www.sec.gov/Archives/edgar/data/0000063908/000006390826000080/exhibit991-9302026.htm"),
           ("McDonald's, résultats du 4e trimestre et de l'année 2025 (11/02/2026)", "https://finviz.com/news/308054/mcdonalds-reports-fourth-quarter-and-full-year-2025-results"),
           ("McDonald's, 50e année de hausse du dividende (17/09/2026)", "https://finviz.com/news/393398/mcdonalds-marks-50-consecutive-years-of-dividend-increases-joining-the-ranks-of-dividend-kings"),
           ("Stock Analysis, historique du cours de McDonald's", "https://stockanalysis.com/stocks/mcd/history/"),
           ("Yum! Brands, résultats du 3e trimestre 2026", "https://seekingalpha.com/pr/20710432"),
           ("Restaurant Brands International, résultats du 3e trimestre 2026 (SEC)", "https://www.sec.gov/Archives/edgar/data/0001618756/000161875626000051/qsr_2026930xpressrelease.htm"),
           ("Banque de France, taux de référence BCE du 27/11/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-11-27")]

def corps(R):
    m = META; devise(META['devise'], EUR)
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    comp = ''.join(f'<div><b style="font-size:26px;color:{c}">{a}</b><div class="gris">{b}</div></div>' for a, b, c in
                   [("−0,2 %", "États-Unis (moins de clients, ticket moyen en hausse)", RED), ("+1,4 %", "marchés internationaux exploités (Allemagne, Australie…)", GREEN),
                    ("+4,2 %", "pays sous licence (Japon…)", GREEN)])
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Chiffre d'affaires du trimestre juillet-septembre 2026",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/mcd.png" alt="Logo McDonald\'s" style="height:56px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Plus de 45 000 restaurants dans plus de 100 pays, tenus à environ 95 % par des franchisés : McDonald\'s touche surtout des loyers et des redevances.</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">D\'où vient le chiffre d\'affaires</div>' + pbar('Loyers et redevances des franchisés', 62.7, TEAL)
                + pbar('Ventes de ses propres restaurants', 34.7, LIME) + pbar('Autres', 2.6, GREY) + '</div>')
        + carte(f'<div class="pile" style="gap:14px"><div class="surtitre">Ventes comparables sur un an</div>{comp}</div>') + '</div>'
        + grille(tuile('neutre', 'Cotée à', 'New York', 'NYSE, compte-titres'), tuile('neutre', 'Capitalisation', *dv((f"≈ {fr(cap, 0)} Md$", f"≈ {fr(cap/TX, 0)} Md€"), (f"≈ {fr(cap/TX, 0)} Md€", f"≈ {fr(cap, 0)} Md$"))),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', dv(f"{fr(CN['c'], 2)} $", f"{fr(CN['c']/TX, 2)} €"), dv(f"{fr(CN['c']/TX, 2)} €", f"{fr(CN['c'], 2)} $") + (', ' + fr_var(CN['var']) if CN['var'] is not None else ''))),
        R, 'loupe', "McDonald's est surtout un propriétaire : il loue les murs et touche une part des ventes de ses franchisés. Aux États-Unis, les clients sont un peu moins nombreux ; ailleurs, ça progresse.",
        f"Source : McDonald's, résultats du 3e trimestre 2026 (04/11/2026). Ventes comparables : restaurants ouverts depuis plus d'un an ; total +1,5 %. Cours de clôture MCD du {jj_mm_aaaa(CN['date'])} (NYSE, via Yahoo Finance), recalculé chaque soir ; "
        f"1 € = {fr(TX, 4)} $ (BCE, {jj_mm_aaaa(TX_DATE)}). Capitalisation ≈ cours × 705,8 millions d'actions."))
    S.append(section(2, 'LA', 'CROISSANCE', f"Chiffre d'affaires annuel, en milliards {UNITE()}",
        carte('<figure>' + barres([e(x) for x in CA], [str(a) for a in AN], fr, LIME, f"Chiffre d'affaires annuel de McDonald's en milliards {UNITE()}, de 2021 à 2025", H=380, ident='dc',
                                  tips=_tips_croissance(), nom_barres=f"Chiffre d'affaires (Md{SYM()})") + '</figure>')
        + grille(tuile('ok', 'Sur 4 ans', '+3,7 %/an', '2021 → 2025'), tuile('ok', '9 mois 2026', '+5 %', 'sur un an'), tuile('neutre', '3e trimestre 2026', '+1 %', 'sur un an')),
        R, 'court', "Une croissance lente mais régulière : +3,7 % par an. Au dernier trimestre, ça ralentit : les Américains serrent leur budget et McDo relance ses menus à petit prix.",
        f"Source : McDonald's, comptes annuels et trimestriels (publiés en dollars ; variations calculées en dollars). " + dv("", f"1 € = {fr(EUR, 4)} $ (BCE, 27/11/2026), taux appliqué à toutes les années.")))
    S.append(section(3, "D'OÙ VIENT", "L'ARGENT", f"3e trimestre 2026 (juillet à septembre), en milliards {UNITE()}", carte('<figure>' + _flux() + '</figure>'), R, None, None,
        "Source : McDonald's, comptes du 3e trimestre 2026" + dv("", " (CA 7,16 Md$), convertis au taux BCE du 27/11/2026") + ". Mise en page inspirée de App Economy Insights (How They Make Money)."))
    S.append(section(4, 'LA', 'RENTABILITÉ', f"Résultat net (Md{SYM()}) et marge nette, par année",
        carte('<figure>' + barres([e(x) for x in RN], [str(a) for a in AN], fr, GREEN, f"Résultat net de McDonald's par année en milliards {UNITE()} et marge nette", MARGE, H=420, ident='dr',
                                  tips=[f"Exercice {a}\n{md(rn)} de résultat net\nMarge nette : {fr(mg)} %" + ("\nCharge de 1,3 Md$ liée à la vente des restaurants en Russie" if a == 2022 else '')
                                        for a, rn, mg in zip(AN, RN, MARGE)]) + '</figure>')
        + grille(tuile('ok', "Marge d'exploitation", '50 %', '3e trimestre 2026'),
                 tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), 'cours ÷ bénéfice par action, 12 mois'), mn=300),
        R, 'reflechit', "Une rentabilité hors norme : environ " + dv("32 $ de bénéfice pour 100 $", "32 € de bénéfice pour 100 €") + " de chiffre d'affaires. C'est le modèle de la franchise : les franchisés paient les frais des restaurants, McDo encaisse les loyers.",
        "Source : McDonald's, comptes annuels et trimestriels. 2022 : charge de 1,3 Md$ liée à la vente des restaurants en Russie. PER sur le bénéfice par action dilué des 12 derniers mois (12,64 $ : 9 mois 2026 et 4e trimestre 2025)."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 31/12/2025 et cash généré",
        grille(tuile('ko', 'Dette financière', f"{fr(e(39.973))} Md{SYM()}", 'à long terme'), tuile('ko', 'Capitaux propres', f"−{fr(e(1.791))} Md{SYM()}", 'négatifs'),
               tuile('ok', 'Cash-flow libre 2025', f"≈ {fr(e(7.19))} Md{SYM()}", '84 % du bénéfice'), tuile('ok', "Cash de l'activité", f"{fr(e(8.254))} Md{SYM()}", '9 mois 2026'), mn=240)
        + grille(tuile('ok', 'Intérêts couverts', '8,8 fois', "résultat d'exploitation ÷ intérêts, 3e trimestre 2026"), mn=300)
        + carte('<div class="surtitre">Des capitaux propres négatifs</div><p style="margin:6px 0 0;font-size:18px">Les rachats d\'actions et les dividendes cumulés dépassent les bénéfices gardés. '
                'Ce n\'est pas une faillite, mais une dette élevée assumée, couverte par des loyers stables.</p>'),
        R, 'sceptique', "Le bilan fait peur au premier coup d'œil : plus de dettes que de biens comptables. Mais McDo génère " + dv("plus de 7 Md$", "plus de 6 Md€") + " de cash par an et paie largement ses intérêts.",
        "Sources : McDonald's, rapport annuel 2025 (10-K, repris par Barchart et Yahoo Finance), conférence du 11/02/2026 (cash-flow libre = 84 % du bénéfice 2025) et 10-Q du 3e trimestre 2026. "
        + dv("", "Dollars convertis au taux BCE du 27/11/2026.")))
    S.append(section(6, 'LE', 'DIVIDENDE', f"Par action et par année de versement, en {dv('dollars', 'euros')}",
        carte('<figure>' + barres([e(x) for x in DV], [str(a) for a in range(2021, 2027)], lambda x: fr(x, 2), GOLD,
                                  f"Dividende de McDonald's par action et par année de versement, en {dv('dollars', 'euros')}", H=320, ident='dd',
                                  tips=[f"{a}\n{fr(cv(x), 2)} {SYM()} par action ({fr(cv_autre(x), 2)} {SYM_AUTRE()})" + ("\nDont 1,93 $ versé le 15/12/2026" if a == 2026 else '') for a, x in zip(range(2021, 2027), DV)])
              + '<figcaption class="source">Versé en 4 fois. 50e hausse annuelle d\'affilée en septembre 2026 (1,93 $ par trimestre).</figcaption></figure>')
        + grille(tuile('ok', 'Hausse sur 5 ans', '+43 %', '5,25 → 7,51 $'), tuile('neutre', f'Rendement au {JOUR}', f"{fr(100*DIV_AN/CN['c'])} %", '7,72 $ par an'),
                 tuile('neutre', 'Distribution', '60 %', 'du bénéfice 2025'), tuile('neutre', 'Prochain versement', '15/12/2026', '1,93 $'), mn=240),
        R, 'site_trophee', "McDonald's fait partie des « rois du dividende » : 50 ans de hausse sans interruption. Versé en dollars : 15 % retenus aux États-Unis, sous réserve du formulaire W-8BEN. Action américaine : compte-titres, pas de PEA.",
        "Source : McDonald's, communiqués sur le dividende (22/10/2025 et 17/09/2026) ; versements précédents recoupés. Distribution = 7,17 $ versés en 2025 ÷ 11,95 $ de bénéfice par action 2025."))
    riv = [("McDonald's", 'mcd.png', "McDonald's", 7.157, '+1,5 %', GREEN, '+11 %', GREEN), ('Yum! Brands', 'kfc.png', 'Yum! (KFC, Taco Bell)', 2.054, '0 %', GREY, '−1 %', RED),
           ('Restaurant Brands International', 'bk.png', 'RBI (Burger King…)', 2.525, '+3,8 %', GREEN, '+7 %', GREEN)]
    rows = ''.join(f'<tr><td><img src="{R}assets/img/{lg}" alt="{n}" style="height:{22 if lg == "kfc.png" else 34}px;width:auto;max-width:130px"><div class="gris petit">{sn}</div></td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{ca/7.157*70:.0f}%"></span><b>{fr(e(ca))} Md{SYM()}</b></div></td>'
                   f'<td style="font-weight:700;color:{c1}">{vc}</td><td style="font-weight:800;font-size:20px;color:{c2}">{bp}</td></tr>' for n, lg, sn, ca, vc, c1, bp, c2 in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_balance')(7, 'FACE À SES', 'RIVAUX', "Trimestre juillet-septembre 2026",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Chiffre d\'affaires du trimestre</th><th scope="col">Ventes comparables sur un an</th><th scope="col">Bénéfice par action ajusté, sur un an</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'haussement', "McDonald's fait plus de chiffre d'affaires que les maisons mères de KFC et de Burger King réunies. Mais ce trimestre, Burger King a vendu plus vite que lui (+8,4 % aux États-Unis).",
        "Yum! : ventes comparables hors Pizza Hut, cédé en août et septembre 2026. Ajusté = hors éléments exceptionnels (définitions propres à chaque groupe). Sources : résultats publiés par McDonald's, Yum! Brands et Restaurant Brands International. "
        + dv("", " Taux BCE du 27/11/2026 : 1 € = 1,0957 $.")))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Les menus à petit prix aux États-Unis", "Pour faire revenir les clients : les ventes comparables américaines sont redevenues positives en septembre."),
                                ("Les ouvertures de restaurants", "Environ 2 600 prévues en 2026, dont environ 1 000 en Chine."),
                                ("Les résultats annuels, début février 2027", "Pour voir si les menus à petit prix pèsent sur les marges.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net ÷ chiffre d\'affaires ; PER = cours ÷ bénéfice par action des 12 derniers mois ; '
             'part du bénéfice versée = dividende ÷ bénéfice par action. Comptes publiés en dollars, convertis en euros (bouton $ / € en haut de la fiche) au taux de référence BCE du 27/11/2026 (1 € = 1,0957 $), y compris les années passées ; '
             'cours, capitalisation, PER et rendement recalculés chaque soir avec le dernier cours de clôture et le dernier taux BCE. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', "D'où vient l'argent", 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    ecart = 100*(CN['c']/HAUT-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/mcd.png" alt="McDonald\'s" style="height:56px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>McDONALD\'S ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours et PER au {jj_mm_aaaa(CN["date"])}</b>, {'recalculés chaque soir' if not FIGE else 'figés (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après les résultats de {m["prochains_txt"]}</span></div>{choix_devise()}</div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ok', 'Dividende', '50 ans', 'de hausse d\'affilée'), tuile('ok', 'Marge nette', '32 %', '2025'),
                     tuile('ko' if ecart < 0 else 'ok', 'Depuis le plus haut sur 52 semaines', ('+' if ecart >= 0 else '−') + fr(abs(ecart), 0) + ' %', f"cours au {JOUR}"),
                     tuile('neutre', f'PER au {JOUR}', fr_per(PER_N), '12 derniers mois'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
