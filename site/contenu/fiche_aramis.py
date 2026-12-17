"""Fiche entreprise Aramis Group (carrousel n°12, publié le 16/12/2026). Chiffres et sources : episodes/2026-12-10_fiche_aramis/textes.md (textes dans carrousel.py) et sources.md
(clôture du 15/12/2026 ; Carvana converti au taux BCE du 14/12/2026, 1 € = 1,0754 $). Exercices d'octobre à septembre. Pas de logo officiel : nom écrit en texte (arami.png), comme dans le carrousel."""
from composants import *

META = dict(slug='aramis-group', titre='Que vaut Aramis Group ?', nom='Aramis Group', date='2026-12-16', date_txt='16/12/2026', chiffres_au='15/12/2026',
            # comptes : à mettre à jour après chaque publication (site/outils/MAJ_FICHES.md)
            comptes="30/09/2026 (exercice 2025/26)", comptes_officiel="Résultats annuels 2026, publiés le 25/11/2026", comptes_publies='2026-11-25',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des derniers chiffres publiés, sert à l'historique
            prochains_resultats='2027-01-26', date_confirmee=True, prochains_txt='26 janvier 2027 (ventes du 1er trimestre 2026/27)', ticker='arami',
            description="Fiche entreprise Aramis Group : croissance, perte de l'exercice, solidité, dividende et rivaux (Autohero, Carvana), comptes de l'exercice 2025/26, cours recalculé chaque soir, sources en lien.",
            accroche="Le n°1 européen de la voiture d'occasion en ligne cote une fraction de son prix d'entrée en bourse (23 € en 2021). Ventes en recul, petite perte, pas de dividende : que disent vraiment ses comptes ?",
            detient=False, pose='loupe', logo='arami.png')
USD = 1.0754   # taux BCE du 14/12/2026, pour Carvana

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; actions : derniers comptes publiés ----
from cours import cours, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours gelé à la valeur ci-dessous
ACTIONS = 82.85        # millions d'actions (capital de 1 657 k€ au nominal de 0,02 €)
DEBUT_AN = 4.63        # cours du 31/12/2025 implicite (Zonebourse, sources.md)
P_IPO = 23.0           # prix d'introduction, 18/06/2021 (Euronext)
CN = cours('arami', 2.850, '2026-12-15', -0.70, fige=FIGE)
JOUR = jj_mm(CN['date'])

EX = ['2021/22', '2022/23', '2023/24', '2024/25', '2025/26']
CA = [1768.9, 1944.8, 2237.5, 2379.6, 2250.0]; VAR = [None, 9.9, 15.1, 6.3, -5.4]
RN = [-60.2, -32.3, 5.0, 19.9, -3.1]; MARGE = [-3.4, -1.7, 0.2, 0.8, -0.1]

def _sg(x, d=1): return ('+' if x > 0 else '−' if x < 0 else '') + fr(abs(x), d)

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {EX[i]}", f"{fr(x)} M€"]
        if VAR[i] is not None: l.append(f"{_sg(VAR[i])} % sur un an")
        t.append('\n'.join(l))
    return t

def _cascade():
    L = [("Chiffre d'affaires", 2250.0, '100 %', INK), ("Prix des voitures et remise en état (coût des ventes)", -1985.7, '', RED),
         ('Marge brute', 264.3, '11,7 %', GREEN), ('Frais de structure (salaires, publicité, sites, amortissements)', -255.8, '', RED),
         ('Résultat opérationnel', 8.5, '0,4 %', GREEN), ('Résultat financier', -7.2, '', RED), ('Impôt', -4.4, '', RED), ('Résultat net', -3.1, '', RED)]
    rows = ''.join(f'<tr><td>{"<b>" + n + "</b>" if c != RED or n == "Résultat net" else n}</td><td style="font-weight:800;color:{c}">{_sg(v) if c == RED else fr(v)}</td>'
                   f'<td class="gris">{p}</td></tr>' for n, v, p, c in L)
    return carte('<div class="tableau"><table><thead><tr><th scope="col">Exercice 2025/26, en millions d\'euros</th><th scope="col">Montant</th>'
                 f'<th scope="col">Part des ventes</th></tr></thead><tbody>{rows}</tbody></table></div>')

SOURCES = [("Aramis Group, résultats annuels 2026 (25/11/2026)", "https://www.webdisclosure.com/press-release/aramis-group-2026-annual-results-5xBuzwVxvwA"),
           ("Euronext, introduction en bourse d'Aramis Group (18/06/2021)", "https://www.euronext.com/fr/about/media/euronext-press-releases/aramis-group-sintroduit-en-bourse-sur-euronext-paris"),
           ("Zonebourse, cours ARAMI", "https://www.zonebourse.com/cours/action/ARAMIS-GROUP-128506364/secteur/"),
           ("Auto1 Group, résultats du 3e trimestre 2026", "https://www.webdisclosure.com/press-release/auto1-group-reports-record-q3-2026-profitability-with-adjusted-ebitda-up-46-FdFuOqx6r8C"),
           ("Carvana, résultats du 3e trimestre 2026", "https://finviz.com/news/410551/carvana-announces-record-third-quarter-2026-results"),
           ("BCE, taux de référence euro / dollar", "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html")]

def corps(R):
    m = META
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Exercice d'octobre 2025 à septembre 2026 (2,25 Md€ de ventes)",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/arami.png" alt="Aramis Group" style="height:30px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Français, il rachète, remet en état et vend en ligne des voitures d\'occasion, dans 6 pays d\'Europe.</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par activité</div>' + pbar('Voitures reconditionnées', 65.8, TEAL) + pbar('Voitures pré-immatriculées', 22.8, TEAL)
                + pbar('Ventes aux pros', 6.0, LIME) + pbar('Services', 5.4, GREY) + '</div>')
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par pays</div>' + pbar('France', 47.9, '#7FB2EA') + pbar('Royaume-Uni', 17.6, '#9AA6B8')
                + pbar('Espagne', 14.1, '#9AA6B8') + pbar('Belgique', 12.1, '#9AA6B8') + pbar('Autriche', 6.6, '#9AA6B8') + pbar('Italie', 1.7, '#9AA6B8') + '</div>') + '</div>'
        + grille(tuile('neutre', 'Cotée à', 'Paris', 'éligible au PEA'), tuile('neutre', 'Capitalisation', f"≈ {fr(cap, 0)} M€", "82,85 millions d'actions"),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', f"{fr(CN['c'], 3)} €", fr_var(CN['var']) if CN['var'] is not None else '')),
        R, 'loupe', "Deux tiers des ventes viennent des voitures reconditionnées dans ses ateliers. Le constructeur Stellantis (Peugeot, Fiat, Jeep…) détient 60,5 % du capital.",
        f"Source : Aramis Group, résultats annuels 2026 (25/11/2026) ; cours de clôture ARAMI du {jj_mm_aaaa(CN['date'])} (Euronext Paris), recalculé chaque soir. "
        "Capitalisation ≈ cours × 82,85 millions d'actions (capital de 1 657 k€ au nominal de 0,02 €)."))
    S.append(section(2, 'LA', 'CROISSANCE', "Chiffre d'affaires par exercice (clos fin septembre), en milliards d'euros",
        carte('<figure>' + barres([x/1000 for x in CA], EX, lambda x: fr(x, 2), LIME, "Chiffre d'affaires annuel d'Aramis Group en milliards d'euros, exercices 2021/22 à 2025/26", H=380, ident='gc',
                                  tips=_tips_croissance(), nom_barres="Chiffre d'affaires (Md€)") + '</figure>')
        + grille(tuile('ok', 'Sur 4 ans', '+6,2 %/an', '2021/22 → 2025/26'), tuile('ko', 'Voitures (particuliers)', '114 074', '−4,2 % sur un an'), tuile('ok', 'Juillet-sept. 2026', '+0,6 %', 'voitures vendues')),
        R, 'court', "Après trois ans de hausse, les ventes reculent de 5 % : moins de voitures neuves pré-immatriculées (guerre au Moyen-Orient, selon le groupe) et réorganisations au Royaume-Uni et en Autriche.",
        "Source : Aramis Group, résultats annuels ; ABC Bourse (exercices 2021/22 à 2023/24). Exercice 2025/26 = octobre 2025 à septembre 2026. Voitures vendues aux particuliers (B2C)."))
    S.append(section(3, "D'OÙ VIENT", "L'ARGENT", "Octobre 2025 à septembre 2026, en millions d'euros", _cascade(), R, 'reflechit',
        "Le prix des voitures et leur remise en état absorbent l'essentiel des ventes : il reste une marge brute de 12 % des ventes, que les frais de structure avalent presque entièrement. Après frais financiers (7,2 M€) et impôts (4,4 M€) : perte nette de 3,1 M€.",
        "Source : Aramis Group, résultats annuels 2026 (publiés le 25/11/2026). Exercice clos le 30/09/2026. Coût des ventes = chiffre d'affaires − marge brute ; frais de structure = marge brute − résultat opérationnel."))
    S.append(section(4, 'LA', 'RENTABILITÉ', "Résultat net (M€) et marge nette, par exercice",
        carte('<figure>' + barres(RN, EX, lambda x: _sg(x), GREEN, "Résultat net d'Aramis Group par exercice en millions d'euros et marge nette", MARGE, H=420, ident='gr',
                                  tips=[f"Exercice {e}\n{_sg(rn)} M€ de résultat net\nMarge nette : {_sg(mg)} %" for e, rn, mg in zip(EX, RN, MARGE)],
                                  nom_barres='Résultat net (M€)') + '</figure>')
        + grille(tuile('ko', 'EBITDA ajusté', '43,1 M€', '67,8 M€ un an plus tôt'), tuile('neutre', 'Marge par voiture', '2 316 €', 'marge brute, particuliers'),
                 tuile('ko', 'Exercice 2025/26', '−3,1 M€', 'perte nette'), mn=260),
        R, 'sceptique', "Aramis gagne environ 2 300 € sur chaque voiture vendue, mais ses frais avalent presque tout. Résultat : un bénéfice deux exercices sur cinq, et une petite perte cette année.",
        "Source : Aramis Group, communiqués ; ABC Bourse (exercices 2021/22 à 2023/24). Résultat net consolidé. Marge nette = résultat net ÷ chiffre d'affaires."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 30/09/2026, flux de l'exercice",
        grille(tuile('ko', 'Dette nette', '33,6 M€', '6,1 M€ un an plus tôt'), tuile('ok', 'Dette ÷ EBITDA ajusté', '0,8 an', "moins d'un an de résultat"),
               tuile('ok', "Cash de l'activité", '23,0 M€', '85,3 M€ un an plus tôt'), tuile('neutre', 'Investissements', '15,2 M€', 'ateliers, sites, outils'), mn=240)
        + carte('<div class="surtitre">Ce qui a pesé</div><p style="margin:6px 0 0;font-size:18px">Le solde du rachat de <b>Motordepot</b> (Autriche) : <b>34 M€</b> de complément de prix versé.</p>'
                '<p class="gris" style="margin:10px 0 0">Dette nette = dettes − trésorerie. Cash de l\'activité = l\'argent encaissé par le métier, avant investissements. '
                'Stock de voitures à vendre : 209,7 M€.</p>'),
        R, 'site_tirelire', "La dette a augmenté avec le solde du rachat autrichien, mais elle reste faible : moins d'une année d'EBITDA. L'activité continue de dégager du cash, quatre fois moins qu'il y a un an.",
        "Source : Aramis Group, résultats annuels 2026 (25/11/2026)."))
    S.append(section(6, 'LE', 'DIVIDENDE', "Depuis l'entrée en bourse, en juin 2021",
        carte('<div style="text-align:center"><div style="font-size:72px;font-weight:900;color:' + GOLD + '">0 €</div>'
              '<p style="margin:6px 0 0;font-size:20px;font-weight:700">Aucun dividende versé depuis l\'entrée en bourse.</p>'
              '<p class="gris" style="margin:8px 0 0">Le groupe réinvestit dans ses ateliers et ses stocks, et a soldé cette année le rachat de Motordepot.</p></div>')
        + grille(tuile('ko', f'Rendement au {JOUR}', '0 %', ''), tuile('neutre', 'Exercice 2025/26', '−3,1 M€', 'pas de bénéfice à partager'),
                 tuile('ok', 'Action française', 'PEA', 'éligible'), tuile('neutre', 'Actionnaire principal', 'Stellantis', '60,5 % du capital'), mn=240),
        R, 'site_parapluie', "Pas de dividende : Aramis réinvestit tout ce qu'il gagne. Sa priorité 2027 : réunir ses six pays sur un même système et une même marque.",
        "Source : Rendement Bourse, TipRanks, Investing (aucun versement depuis l'introduction) ; Aramis Group, communiqués du 09/04/2026 et du 25/11/2026."))
    riv = [('Aramis Group', 'arami.png', 556.6, '29 054', '+0,6 %', '1,9 %*'), ('Auto1 (Autohero)', 'ag1.png', 2345.6, '31 356', '+16 %', '3,2 %'),
           ('Carvana', 'cvna.png', 8040/USD, '217 385', '+39 %', '10,0 %')]
    rows = ''.join(f'<tr><td><img src="{R}assets/img/{lg}" alt="{n}" style="height:24px;width:auto;max-width:130px"></td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{max(ca/7476*70, 3):.0f}%"></span><b>{fr(ca, 0)} M€</b></div></td>'
                   f'<td>{vo}</td><td style="font-weight:700;color:{GREEN}">{g}</td><td style="font-weight:800;font-size:20px">{mo}</td></tr>' for n, lg, ca, vo, g, mo in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_balance')(7, 'FACE À SES', 'RIVAUX', "Trimestre juillet-septembre 2026",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Chiffre d\'affaires du trimestre</th><th scope="col">Voitures vendues aux particuliers</th>'
              f'<th scope="col">Sur un an</th><th scope="col">Marge d\'EBITDA ajusté</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'site_longue_vue', "L'allemand Autohero (Auto1) a vendu plus de voitures qu'Aramis aux particuliers ce trimestre, l'américain Carvana sept fois plus, avec une marge cinq fois plus forte.",
        "Auto1 : groupe entier, ventes aux particuliers = Autohero. * Marge d'Aramis sur l'exercice 2025/26. Chiffre d'affaires d'Aramis du trimestre = exercice − 1er semestre − 3e trimestre. "
        "Carvana (États-Unis) : 8,04 Md$ convertis au taux BCE du 14/12/2026 (1 € = 1,0754 $)."))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Les ventes du trimestre, le 26 janvier", "Objectif 2026/27 : 110 000 à 120 000 voitures."),
                                ("Les rachats de voitures aux particuliers", "31 % des achats du groupe, contre 25 % un an avant."),
                                ("Un seul système pour les 6 pays", "La convergence visée en 2027, 25 à 50 M€ d'EBITDA.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net ÷ chiffre d\'affaires ; dette nette = dettes − trésorerie ; '
             'exercices 2021/22 à 2023/24 tirés d\'ABC Bourse. Comptes en euros, exercices d\'octobre à septembre ; Carvana converti au taux de référence BCE du 14/12/2026. '
             'Cours, capitalisation et variations recalculés chaque soir avec le dernier cours de clôture. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', "D'où vient l'argent", 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    an = 100*(CN['c']/DEBUT_AN-1); ipo = 100*(CN['c']/P_IPO-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/arami.png" alt="Aramis Group" style="height:30px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>ARAMIS GROUP ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours au {jj_mm_aaaa(CN["date"])}</b>, {'recalculé chaque soir' if not FIGE else 'figé (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après la publication du {m["prochains_txt"]}</span></div></div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ko', "Chiffre d'affaires 2025/26", '2,25 Md€', '−5,4 % sur un an'), tuile('ko', 'Exercice 2025/26', '−3,1 M€', 'perte nette'),
                     tuile('ko' if an < 0 else 'ok', 'Depuis le 1er janvier', _sg(an, 0) + ' %', f"cours au {JOUR}"),
                     tuile('ko' if ipo < 0 else 'ok', "Depuis l'entrée en bourse", _sg(ipo, 0) + ' %', 'à 23 € en juin 2021'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
