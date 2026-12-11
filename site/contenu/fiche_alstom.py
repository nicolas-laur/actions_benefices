"""Fiche entreprise Alstom (carrousel n°5, publié le 11/12/2026). Chiffres et sources : episodes/2026-11-25_fiche_alstom/textes.md et sources.md
(mise à jour du 08/12 : clôture du 07/12/2026 ; carnet de Stadler converti au taux BCE du 07/12/2026, 1 € = 0,9259 CHF). Exercices d'avril à mars."""
from composants import *

META = dict(slug='alstom', titre='Que vaut Alstom ?', nom='Alstom', date='2026-12-11', date_txt='11/12/2026', chiffres_au='07/12/2026',
            # comptes : à mettre à jour après chaque publication (site/outils/MAJ_FICHES.md)
            comptes="1er semestre 2026/27 (avril à septembre 2026)", comptes_officiel="Résultats du 1er semestre 2026/27, publiés le 17/11/2026", comptes_publies='2026-11-17',
            annee=2026, trimestre=3, version='2026-t3',   # trimestre civil des derniers chiffres publiés, sert à l'historique
            prochains_resultats='2027-05-12', date_confirmee=True, prochains_txt='12 mai 2027 (résultats annuels 2026/27)', ticker='alo',
            description="Fiche entreprise Alstom : croissance, perte du semestre, solidité, dividende et rivaux (Siemens Mobility, Stadler), comptes du 1er semestre 2026/27, cours recalculé chaque soir, sources en lien.",
            accroche="111 Md€ de commandes en attente, près de 6 ans de ventes… et pourtant l'action a perdu 63 % depuis janvier. Que disent vraiment ses comptes ?",
            detient=True, pose='loupe', logo='alo.png')
CHF = 0.9259   # taux BCE du 07/12/2026, pour Stadler

# ---- ce qui bouge chaque soir avec le cours (site/cours.py) ; actions : derniers comptes publiés ----
from cours import cours, fr_var, jj_mm, jj_mm_aaaa
FIGE = False   # True dans la copie archivée d'une version (site/outils/MAJ_FICHES.md) : cours gelé à la valeur ci-dessous
ACTIONS = 0.4626       # milliards d'actions (462,6 M, ABC Bourse)
DIV_AN = 0.0           # aucun dividende depuis 2023
DEBUT_AN = 25.17       # cours du 31/12/2025 implicite (Zonebourse, sources.md)
CN = cours('alo', 9.208, '2026-12-07', -1.14, fige=FIGE)
JOUR = jj_mm(CN['date'])

EX = ['2021/22', '2022/23', '2023/24', '2024/25', '2025/26']
CA = [15.471, 16.507, 17.619, 18.489, 19.171]; RN = [-581, -132, -309, 149, 324]; MARGE = [-3.8, -0.8, -1.8, 0.8, 1.7]
DV = [0.25, 0.25, 0.25, 0, 0, 0]   # par année de versement, 2021 → 2026

def _tips_croissance():
    t = []
    for i, x in enumerate(CA):
        l = [f"Exercice {EX[i]}", f"{fr(x)} Md€"]
        if i: l.append(f"+{fr(100*(x/CA[i-1]-1), 1)} % sur un an")
        t.append('\n'.join(l))
    return t

def _sg(x): return ('+' if x > 0 else '−') + fr(abs(x), 0)

def _avant_apres():
    L = [("Chiffre d'affaires", 9059, 9330, '+3 %', GREEN), ("Résultat d'exploitation ajusté", 580, -396, '−976 M€', RED), ('Résultat net part du groupe', 220, -954, '−1 174 M€', RED)]
    rows = ''.join(f'<tr><td><b>{n}</b></td><td>{_sg(a)}</td><td style="font-weight:800;color:{GREEN if b > 0 else RED}">{_sg(b)}</td>'
                   f'<td style="font-weight:800;color:{c}">{e}</td></tr>' for n, a, b, e, c in L)
    return carte('<div class="tableau"><table><thead><tr><th scope="col">En millions d\'euros</th><th scope="col">Avril-sept. 2025</th>'
                 f'<th scope="col">Avril-sept. 2026</th><th scope="col">Écart</th></tr></thead><tbody>{rows}</tbody></table></div>')

SOURCES = [("Alstom, résultats du 1er semestre 2026/27 (17/11/2026)", "https://www.alstom.com/sites/alstom.com/files/2026/11/17/20261117_PR_H1_2026-27_EN.pdf"),
           ("Alstom, résultats préliminaires du semestre (02/11/2026)", "https://www.alstom.com/sites/alstom.com/files/2026/11/02/20261102_PR_H1_Preliminary_Results_EN.pdf"),
           ("Alstom, résultats annuels 2025/26 (13/05/2026)", "https://www.alstom.com/sites/alstom.com/files/2026/05/12/20260513_PR_FY202526_Annual_Results_FR.pdf"),
           ("Alstom, contrat Southeastern (03/12/2026)", "https://ml-eu.globenewswire.com/Resource/Download/321c1ccb-46fd-46c1-9e53-afef5ce4b549"),
           ("Alstom, finance", "https://www.alstom.com/finance"),
           ("ABC Bourse, comptes 2021/22 à 2023/24", "https://www.abcbourse.com/analyses/chiffres/ALOp"),
           ("BFM Bourse, cours ALO", "https://www.tradingsat.com/alstom-FR0010220475/"),
           ("Zonebourse, cours ALO", "https://www.zonebourse.com/cours/action/ALSTOM-4607/"),
           ("Idéal Investisseur, plus bas de cinq ans", "https://www.ideal-investisseur.fr/actions-b/laction-alstom-enfonce-son-plus-bas-de-cinq-ans-a-827-rsi-a-16/30197.html"),
           ("L'Essentiel de l'Éco, la perte et l'Allemagne", "https://lessentieldeleco.fr/9499-alstom-pres-dun-milliard-de-perte-a-cause-de-lallemagne/"),
           ("AMF, dernier dividende (11/07/2023)", "https://echanges.dila.gouv.fr/OPENDATA/AMF/MKW/2023/07/FCMKW139522_20230711.pdf"),
           ("Railway Journal, Siemens Mobility (exercice clos le 30/09/2026)", "https://www.railjournal.com/financial/siemens-mobility-orders-rise-56-as-backlog-reaches-e65bn/"),
           ("Stadler, résultats du 1er semestre 2026", "https://a.storyblok.com/f/269997/x/2b82900cca/presentation-half-year-results-2026-en.pdf"),
           ("Banque de France, taux de référence BCE du 07/12/2026", "https://www.banque-france.fr/fr/statistiques/taux-et-cours/taux-de-change-parites-quotidiennes-2026-12-07")]

def corps(R):
    m = META
    S = []
    cap = CN['c']*ACTIONS
    var = CN['var'] or 0
    S.append(section(1, 'CARTE', "D'IDENTITÉ", "Chiffre d'affaires du semestre avril-septembre 2026",
        carte(f'<div style="display:flex;gap:22px;align-items:center;flex-wrap:wrap"><img src="{R}assets/img/alo.png" alt="Logo Alstom" style="height:30px;width:auto">'
              '<p style="margin:0;flex:1 1 360px;font-size:18px">Construit TGV, métros, tramways et trains régionaux, les entretient et installe leur signalisation.</p></div>')
        + '<div class="grille" style="--min:320px">'
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par activité</div>' + pbar('Trains et métros', 51.6, TEAL) + pbar('Services (maintenance…)', 25.9, TEAL)
                + pbar('Signalisation', 13.6, LIME) + pbar('Systèmes clés en main', 8.9, GREY) + '</div>')
        + carte('<div class="pile" style="gap:14px"><div class="surtitre">Par région</div>' + pbar('Europe', 62.3, '#7FB2EA') + pbar('Amériques', 15.1, '#9AA6B8')
                + pbar('Asie-Pacifique', 13.0, '#9AA6B8') + pbar('Afrique, Moyen-Orient, Asie centrale', 9.6, '#9AA6B8') + '</div>') + '</div>'
        + grille(tuile('neutre', 'Salariés', '87 800', '61 pays'), tuile('neutre', 'Capitalisation', f"≈ {fr(cap, 1)} Md€", "462,6 millions d'actions"),
                 tuile('ok' if var > 0 else 'ko' if var < 0 else 'neutre', f'Cours au {JOUR}', f"{fr(CN['c'], 2)} €", fr_var(CN['var']) if CN['var'] is not None else '')),
        R, 'loupe', "Un peu plus de la moitié des ventes vient de la fabrication de trains, un quart de leur entretien. Six euros sur dix sont réalisés en Europe. Ses clients : surtout des États et des opérateurs publics.",
        f"Source : Alstom, résultats semestriels du 17/11/2026 ; cours de clôture ALO du {jj_mm_aaaa(CN['date'])} (Euronext Paris), recalculé chaque soir. "
        "Capitalisation ≈ cours × 462,6 millions d'actions (ABC Bourse)."))
    S.append(section(2, 'LA', 'CROISSANCE', "Chiffre d'affaires par exercice (clos fin mars), en milliards d'euros",
        carte('<figure>' + barres(CA, EX, fr, LIME, "Chiffre d'affaires annuel d'Alstom en milliards d'euros, exercices 2021/22 à 2025/26", H=380, ident='ac',
                                  tips=_tips_croissance(), nom_barres="Chiffre d'affaires (Md€)") + '</figure>')
        + grille(tuile('ok', 'Sur 4 ans', '+5,5 %/an', '2021/22 → 2025/26'), tuile('neutre', 'Dernier semestre', '+3 %', 'avril-septembre 2026'), tuile('ok', 'Carnet de commandes', '111 Md€', '≈ 6 ans de ventes')),
        R, 'reflechit', "Les ventes montent chaque année et les commandes en attente représentent près de 6 ans de chiffre d'affaires. Le problème d'Alstom n'est pas de vendre : c'est de livrer à temps et au bon coût.",
        "Source : Alstom, communiqués annuels et semestriels ; ABC Bourse (exercices 2021/22 à 2023/24). Exercice 2025/26 = avril 2025 à mars 2026. Carnet au 30/09/2026."))
    S.append(section(3, 'AVANT /', 'APRÈS', "Avril à septembre : 2025 contre 2026, en millions d'euros", _avant_apres()
        + grille(tuile('ko', 'Coradia Max', 'Marges revues', 'trains régionaux, Allemagne'), tuile('ko', 'Production', 'Arrêtée', 'au 1er trimestre'), tuile('ko', 'Impôts', '−100 M€', 'impôts différés dépréciés')),
        R, 'sueur', "Les ventes progressent encore, mais les profits s'effondrent : en Allemagne, les trains régionaux Coradia Max accumulent les retards de fabrication et d'homologation, et Alstom a revu à la baisse la marge de ces contrats.",
        "Source : Alstom, résultats préliminaires du 02/11/2026 et résultats du 17/11/2026. Résultat d'exploitation ajusté ; résultat net part du groupe."))
    S.append(section(4, 'LA', 'RENTABILITÉ', "Résultat net part du groupe (M€) et marge nette, par exercice",
        carte('<figure>' + barres(RN, EX, lambda x: ('+' if x > 0 else '−') + fr(abs(x), 0), GREEN, "Résultat net part du groupe d'Alstom par exercice en millions d'euros et marge nette", MARGE, H=420, ident='ar',
                                  tips=[f"Exercice {e}\n{_sg(rn)} M€ de résultat net part du groupe\nMarge nette : {('−' if mg < 0 else '')}{fr(abs(mg))} %" for e, rn, mg in zip(EX, RN, MARGE)],
                                  nom_barres='Résultat net (M€)') + '</figure>')
        + grille(tuile('ko', 'Semestre avril-sept. 2026', '−954 M€', 'perte nette'), tuile('ko', "Marge d'exploitation", '−4,2 %', 'contre +6,4 % un an plus tôt'),
                 tuile('ok', 'Deux derniers exercices', '+473 M€', 'de bénéfices cumulés'), mn=260),
        R, 'sceptique', "Même dans ses bonnes années, Alstom garde moins de 2 € de bénéfice pour 100 € de ventes. Le semestre d'avril à septembre efface deux fois les bénéfices des deux derniers exercices (473 M€).",
        "Source : Alstom, communiqués ; ABC Bourse (exercices 2021/22 à 2023/24). Marge nette = résultat net part du groupe ÷ chiffre d'affaires."))
    S.append(section(5, 'LA', 'SOLIDITÉ', "Bilan au 30/09/2026, flux du semestre",
        grille(tuile('ko', 'Dette nette', '1,1 Md€', '0,4 Md€ fin mars'), tuile('ok', 'Lignes de crédit', '6,25 Md€', 'non utilisées'),
               tuile('ko', 'Flux de trésorerie libre', '−1,2 Md€', 'en 6 mois'), tuile('ko', "Objectif sur l'exercice", '−1,5 Md€', 'flux de trésorerie libre'), mn=240)
        + carte('<div class="surtitre">Le plan</div><p style="margin:6px 0 0;font-size:18px">Réduire la dette <b>d\'environ 2 Md€ d\'ici septembre 2027</b> : cessions, levée de capitaux à l\'étude.</p>'
                '<p class="gris" style="margin:10px 0 0">Dette nette = dettes − cash. Flux de trésorerie libre = l\'argent qui reste après les investissements. '
                'Note Baa3 (Moody\'s, confirmée le 09/11/2026) : le dernier cran de la « bonne » catégorie.</p>'),
        R, 'site_tirelire', "Alstom brûle du cash : 1,2 Md€ en six mois. Sa dette reste modeste, mais il veut la réduire de 2 Md€ pour garder sa note, quitte à vendre des activités ou à lever de l'argent auprès des actionnaires.",
        "Source : Alstom, résultats du 17/11/2026 ; note confirmée par Moody's le 09/11/2026 (L'Essentiel de l'Éco)."))
    S.append(section(6, 'LE', 'DIVIDENDE', "Par action et par année de versement, en euros",
        carte('<figure>' + barres(DV, [str(a) for a in range(2021, 2027)], lambda x: fr(x, 2) if x else '0', GOLD,
                                  "Dividende d'Alstom par action et par année de versement, en euros", H=320, ident='ad',
                                  tips=[f"{a}\n{fr(x, 2)} € par action" for a, x in zip(range(2021, 2027), DV)], nom_barres='Dividende (€)')
              + '<figcaption class="source">Payé en espèces ou en actions, au choix de l\'actionnaire.</figcaption></figure>')
        + grille(tuile('ko', 'Dernier dividende', '0,25 €', 'juillet 2023'), tuile('ko', 'Exercice 2025/26', 'Aucun', 'dividende'),
                 tuile('neutre', f'Rendement au {JOUR}', '0 %', ''), tuile('ok', 'Action française', 'PEA', 'éligible'), mn=240),
        R, 'site_parapluie', "Plus de dividende depuis 2023 : Alstom garde son cash pour réduire sa dette. Une levée d'argent auprès des actionnaires fait partie des pistes étudiées : elle diviserait le bénéfice entre plus d'actions.",
        "Source : communiqué du 11/07/2023 (dernier dividende, détaché le 17/07/2023) ; assemblée du 09/07/2026 (résultat 2025/26 mis en réserve)."))
    riv = [('Alstom', 'alo.png', 111, '+3 %', '−4,2 %', RED), ('Siemens Mobility', 'sie.png', 65, '+4 %', '8,5 %', INK), ('Stadler', 'srail.png', 33.3/CHF, '+40 %', '4,0 %', INK)]
    rows = ''.join(f'<tr><td><img src="{R}assets/img/{lg}" alt="{n}" style="height:{22 if lg == "srail.png" else 26}px;width:auto;max-width:130px"></td>'
                   f'<td><div style="display:flex;align-items:center;gap:10px"><span style="display:block;height:14px;border-radius:7px;background:{GOLD};width:{ca/111*70:.0f}%"></span><b>{fr(ca, 0)} Md€</b></div></td>'
                   f'<td style="font-weight:700;color:{GREEN}">{g}</td><td style="font-weight:800;font-size:20px;color:{cm}">{mo}</td></tr>' for n, lg, ca, g, mo, cm in riv)
    _illus = lambda coin: (lambda *a, **k: section(*a, coin=coin, **k))   # section avec Mister Coin illustré à droite du titre
    S.append(_illus('site_balance')(7, 'FACE À SES', 'RIVAUX', "Dernières périodes publiées par chacun",
        carte(f'<div class="tableau"><table><thead><tr><th scope="col">Entreprise</th><th scope="col">Carnet de commandes</th><th scope="col">Croissance des ventes</th><th scope="col">Marge d\'exploitation</th></tr></thead><tbody>{rows}</tbody></table></div>'),
        R, 'site_longue_vue', "Alstom a le plus gros carnet de commandes des trois, mais c'est le seul des trois à perdre de l'argent ce semestre. Siemens Mobility gagne 8,50 € pour 100 € de ventes.",
        "Alstom : semestre avril-sept. 2026 (marge d'exploitation ajustée) ; Siemens Mobility : exercice clos le 30/09/2026 ; Stadler : 1er semestre 2026 (marge EBIT). "
        "Stadler : 33,3 Md CHF convertis au taux BCE du 07/12/2026 (1 € = 0,9259 CHF). Comparaison limitée à ces trois constructeurs européens."))
    surv = ''.join(f'<li style="display:flex;flex-direction:column;padding:14px 0;border-top:1px solid {LINE}"><b style="font-size:18px">{a}</b><span class="gris">{b}</span></li>'
                   for a, b in [("Les décisions d'ici fin 2026", "Organisation, ventes d'activités, levée d'argent ?"),
                                ("Le 19 janvier", "Commandes du trimestre, dont 1,2 Md€ le 23/11 et 1,9 Md€ le 03/12."),
                                ("Le 12 mai", "Résultats annuels : objectif de marge d'environ 1 %.")])
    S.append(_illus('site_longue_vue')(8, "CE QU'IL FAUT", 'SURVEILLER', "Trois rendez-vous", R=R, corps=f'<ul class="carte" style="list-style:none;margin:0;padding:4px 24px">{surv}</ul>'))
    src = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in SOURCES)
    S.append(f'<section class="section" id="sources"><h3 style="font-size:22px">Sources et méthode</h3><ul style="margin:0;padding-left:20px;line-height:1.9;font-size:15px">{src}</ul>'
             '<p class="gris petit" style="margin:0">Ratios calculés par Actions Bénéfices : marge nette = résultat net part du groupe ÷ chiffre d\'affaires ; dette nette = dettes − trésorerie. '
             'Comptes en euros (normes IFRS), exercices d\'avril à mars ; carnet de Stadler converti au taux de référence BCE du 07/12/2026. '
             'Cours, capitalisation et variation depuis janvier recalculés chaque soir avec le dernier cours de clôture. Le détail de chaque chiffre est dans le fichier de sources de l\'épisode.</p></section>')
    toc = ''.join(f'<a href="#s{i}">{x}</a>' for i, x in enumerate(['Identité', 'Croissance', 'Avant / après', 'Rentabilité', 'Solidité', 'Dividende', 'Rivaux', 'À surveiller'], 1)) + '<a href="#historique">Historique</a>'
    an = 100*(CN['c']/DEBUT_AN-1)
    tete = (f'<p class="fil"><a href="{R}fiches/">Fiches entreprises</a> › {m["nom"]}</p><div class="hero"><div>'
            f'<img src="{R}assets/img/alo.png" alt="Alstom" style="height:30px;width:auto;align-self:flex-start">'
            f'<h1>QUE VAUT <em>ALSTOM ?</em></h1><p class="chapo">{m["accroche"]}</p>'
            f'<div class="pastilles"><span title="{m['comptes_officiel']}"><b>Comptes du {m["comptes"]}</b>, publiés le {jj_mm_aaaa(m["comptes_publies"])}</span><span><b>Cours au {jj_mm_aaaa(CN["date"])}</b>, {'recalculé chaque soir' if not FIGE else 'figé (version archivée)'}</span>'
            f'<span>Prochaine mise à jour des comptes : après les résultats du {m["prochains_txt"]}</span><span class="alerte">Je détiens des actions Alstom</span></div></div>'
            f'<img src="{R}assets/img/loupe.webp" alt="Mister Coin examine les comptes à la loupe"></div>'
            + grille(tuile('ok', 'Carnet de commandes', '111 Md€', '≈ 6 ans de ventes'), tuile('ko', 'Semestre avril-sept. 2026', '−954 M€', 'perte nette'),
                     tuile('ko' if an < 0 else 'ok', 'Depuis le 1er janvier', ('+' if an >= 0 else '−') + fr(abs(an), 0) + ' %', f"cours au {JOUR}"),
                     tuile('ko', 'Plus bas de 5 ans', '8,27 €', 'fin novembre'))
            + f'<nav class="sommaire" aria-label="Sommaire de la fiche">{toc}</nav>')
    return tete + ''.join(S)
