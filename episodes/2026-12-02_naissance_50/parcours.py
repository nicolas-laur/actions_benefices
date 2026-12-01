"""Parcours d'une personne née en janvier 2001 : valeur du bocal à chaque fin d'année (et au creux de février 2009).
Même méthode que calcul.py. Sortie : donnees/parcours_2001.csv"""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
rows = [(d, float(v)) for d, v in list(csv.reader(open(f'{D}/donnees/msci_world_netr_eur.csv'), delimiter=';'))[1:]]
fm = (1-0.0020)**(1/12); PS = .186; parts = verse = 0
out = ['date;age;verse;valeur_frais_deduits;valeur_nette_si_retrait']
for i in range(len(rows)-1):
    parts += 50/rows[i][1]; verse += 50; parts *= fm
    d = rows[i+1][0]; b = parts*rows[i+1][1]
    if d[4:6] == '12' or d in ('20090227', '20261130'):
        age = int(d[:4])-2001+(1 if d[4:6] == '12' else 0)
        out.append(f'{d};{age};{verse:.0f};{b:.2f};{b-PS*max(b-verse, 0):.2f}')
open(f'{D}/donnees/parcours_2001.csv', 'w').write('\n'.join(out)+'\n'); print('\n'.join(out))
