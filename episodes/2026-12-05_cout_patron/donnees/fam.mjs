import Engine from 'publicodes'
import rules from 'modele-social'
const e = new Engine(rules, {logger:{log(){},warn(){},error(){}}})
const v = n => { try { return e.evaluate(n).nodeValue||0 } catch { return 0 } }
const F={retraite:['vieillesse','retraite complémentaire','CEG','CET'],sante:['maladie','CSA'],chomage:['chômage','AGS'],famille:['allocations familiales','FNAL'],atmp:['ATMP'],csg:['CSG-CRDS'],autres:['formation professionnelle',"taxe d'apprentissage",'contribution au dialogue social']}
const base={'salarié . contrat':"'CDI'",'date':"'01/12/2026'",'SMIC . horaire':'12.02 €/heure','salarié . contrat . statut cadre':'non','entreprise . salariés . effectif':'20','salarié . cotisations . prévoyances . santé . montant':'0 €/mois'}
for (const [l,s] of [['SMIC',{'salarié . contrat . salaire brut':'1897.35 €/mois'}],['MED',{'salarié . rémunération . net . à payer avant impôt':'2238 €/mois'}],['3000',{'salarié . rémunération . net . à payer avant impôt':'3000 €/mois'}]]){
 e.setSituation({...base,...s}); const net=v('salarié . rémunération . net . à payer avant impôt'),brut=v('salarié . contrat . salaire brut'),cout=v('salarié . coût total employeur'),rg=v('salarié . cotisations . exonérations . RGDU')
 let out=`${l} net ${net.toFixed(2)} brut ${brut.toFixed(2)} cout ${cout.toFixed(2)} | ecart ${(cout-net).toFixed(0)} | pour100 ${(100*cout/net).toFixed(1)} | brut/100 ${(100*brut/net).toFixed(1)} | RGDU ${rg.toFixed(0)}\n  `
 let s2=0; for (const [f,ks] of Object.entries(F)){const t=ks.reduce((a,k)=>a+v('salarié . cotisations . '+k),0); s2+=t; out+=`${f} ${t.toFixed(0)}  `}
 out+=`| somme ${s2.toFixed(0)} - RGDU = ${(s2-rg).toFixed(0)} vs ecart ${(cout-net).toFixed(0)}`; console.log(out)}
