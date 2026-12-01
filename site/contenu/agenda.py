"""Calendrier des publications (fiches entreprises, 01/12/2026).

Valeurs suivies : nos fiches publiées et les valeurs du fichier Google Sheets « Suivi Finance et Analyse de titres » de
Nicolas (docs/formats/fiche_entreprise.md), à mettre à jour quand le fichier change. SpaceX n'est pas cotée : absente.
On n'indique jamais sur le site quelles valeurs Nicolas détient (la feuille « actions détenues » reste privée).

Les dates de résultats et de dividende viennent de Yahoo Finance, relevées chaque nuit par site/outils/agenda.py
(donnees/agenda.json). Yahoo ne donne pas les assemblées générales : elles sont saisies ici, à la main, avec leur source,
dès que l'entreprise les annonce (AG ci-dessous).
"""

# (nom affiché, ticker Yahoo Finance, place de cotation)
VALEURS = [
    ('Nvidia', 'NVDA', 'Nasdaq'), ('Alphabet', 'GOOGL', 'Nasdaq'), ('Micron', 'MU', 'Nasdaq'),
    ('Schneider Electric', 'SU.PA', 'Paris'), ('TotalEnergies', 'TTE.PA', 'Paris'), ("McDonald's", 'MCD', 'New York'),
    ('Alstom', 'ALO.PA', 'Paris'), ('Cisco', 'CSCO', 'Nasdaq'), ('Nokia', 'NOKIA.HE', 'Helsinki'),
    ('EssilorLuxottica', 'EL.PA', 'Paris'), ('Capgemini', 'CAP.PA', 'Paris'), ('Porsche AG', 'P911.DE', 'Francfort'),
    ('GE Aerospace', 'GE', 'New York'), ("L'Oréal", 'OR.PA', 'Paris'), ('IBM', 'IBM', 'New York'),
    ('Publicis Groupe', 'PUB.PA', 'Paris'), ('Air Liquide', 'AI.PA', 'Paris'), ('Vinci', 'DG.PA', 'Paris'),
    ('Carrefour', 'CA.PA', 'Paris'), ('AXA', 'CS.PA', 'Paris'), ('Getlink', 'GET.PA', 'Paris'),
    ('GE HealthCare', 'GEHC', 'Nasdaq'), ('Engie', 'ENGI.PA', 'Paris'), ('Intercontinental Exchange', 'ICE', 'New York'),
    ('GE Vernova', 'GEV', 'New York'), ('Kyndryl', 'KD', 'New York'),
    ('Amazon', 'AMZN', 'Nasdaq'), ('Microsoft', 'MSFT', 'Nasdaq'), ('Apple', 'AAPL', 'Nasdaq'), ('Broadcom', 'AVGO', 'Nasdaq'),
    ('Visa', 'V', 'New York'), ('Coca-Cola', 'KO', 'New York'), ('ASML', 'ASML.AS', 'Amsterdam'), ('Tesla', 'TSLA', 'Nasdaq'),
    ('Novo Nordisk', 'NOVO-B.CO', 'Copenhague'), ('ExxonMobil', 'XOM', 'New York'), ('AstraZeneca', 'AZN.L', 'Londres'),
    ('Pfizer', 'PFE', 'New York'), ('Samsung Electronics', '005930.KS', 'Séoul'), ('Uber', 'UBER', 'New York'),
    ('Hermès', 'RMS.PA', 'Paris'), ('Spotify', 'SPOT', 'New York'), ('Nestlé', 'NESN.SW', 'Zurich'), ('AT&T', 'T', 'New York'),
    ('Airbus', 'AIR.PA', 'Paris'),
]

# assemblées générales annoncées : ticker → (date, source). Ajouter chaque date dès son annonce officielle.
AG = {
    'MU': ('2027-01-14', "Micron, communiqué du 05/11/2026 (assemblée « prévue le 14 janvier 2027 »)"),
    'TTE.PA': ('2027-05-21', "TotalEnergies, page Assemblées générales (vendredi 21 mai 2027)"),
}

def base(ticker):
    """ticker Yahoo → code court des fiches (META['ticker']) : 'TTE.PA' → 'tte', 'NVDA' → 'nvda'"""
    return ticker.split('.')[0].lower()
