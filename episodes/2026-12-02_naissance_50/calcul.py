"""50 EUR/mois depuis la naissance, MSCI World net (EUR), source MSCI.
Versement le 1er jour de bourse de chaque mois, investi au niveau de cloture du mois precedent.
Frais ETF 0,20 %/an preleves chaque mois. Valeur au 30/11/2026.
Prelevements sociaux PEA 18,6 % sur la plus-value. Rente = valeur nette x 1,54 % / 12."""
import csv, sys
rows=[(d,float(v)) for d,v in list(csv.reader(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'donnees','msci_world_netr_eur.csv')),delimiter=';'))[1:]]
dates=[d for d,_ in rows]; lv=[v for _,v in rows]
TER=float(sys.argv[1]) if len(sys.argv)>1 else 0.0020
PS=0.186; RDT=0.0154; M=50.0
fm=(1-TER)**(1/12)
def sim(annee, ter=True):
    # indice du niveau de fin de mois precedant janvier annee
    i0=dates.index(next(d for d in dates if d.startswith(str(annee-1)+'12')))
    parts=0.0; verse=0.0
    for i in range(i0,len(lv)-1):   # achat a lv[i], dernier achat fin oct 2026
        parts+=M/lv[i]; verse+=M
        if ter: parts*=fm             # frais du mois ecoule
    brut=parts*lv[-1]
    pv=brut-verse
    net=brut-PS*max(pv,0)
    return verse,brut,net,net*RDT/12, (len(lv)-1-i0)
print("annee;mois;verse;valeur_frais_deduits;valeur_nette_PS;rente_mensuelle_nette;multiple_net;valeur_sans_frais")
for a in range(2001,2022):
    v,b,n,r,nm=sim(a)
    v2,b2,_,_,_=sim(a,False)
    print(f"{a};{nm};{v:.0f};{b:.2f};{n:.2f};{r:.2f};{n/v:.2f};{b2:.2f}")
