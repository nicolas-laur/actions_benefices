import Engine from 'publicodes'
import rules from 'modele-social'
const e = new Engine(rules, {logger:{log(){},warn(){},error(){}}})
const v = n => { try { return e.evaluate(n).nodeValue } catch { return undefined } }
const parts = ['vieillesse','retraite complémentaire','CEG','CET','maladie','allocations familiales','chômage','AGS','ATMP','CSA','FNAL','formation professionnelle',"taxe d'apprentissage",'contribution au dialogue social','PEEC','versement mobilité','prévoyances','CSG-CRDS','autres employeur','forfait social','APEC','exonérations']
function run(label, sit, detail=false){
  e.setSituation(sit)
  const r2 = x=> x===undefined?'-':Math.round(x*100)/100
  const brut=v('salarié . contrat . salaire brut'), net=v('salarié . rémunération . net . à payer avant impôt'), cout=v('salarié . coût total employeur')
  console.log(`\n== ${label}: brut ${r2(brut)} | net ${r2(net)} | coût ${r2(cout)} | cot.sal ${r2(v('salarié . cotisations . salarié'))} | cot.emp ${r2(v('salarié . cotisations . employeur'))} | RGDU ${r2(v('salarié . cotisations . exonérations . RGDU'))} | coef ${v('salarié . cotisations . exonérations . RGDU . coefficient')} | SMIC ${r2(v('SMIC'))} | ATMP ${r2(v('salarié . cotisations . ATMP . taux'))}`)
  if(detail) for (const p of parts){ const b='salarié . cotisations . '+p; const em=v(b+' . employeur'), sa=v(b+' . salarié'), t=v(b); console.log(`   ${p.padEnd(32)} emp ${r2(em)}  sal ${r2(sa)}  tot ${r2(t)}`)}
  return {brut,net,cout}
}
const base = {'salarié . contrat': "'CDI'", 'date': "'01/12/2026'", 'SMIC . horaire':process.env.SMICH+' €/heure', 'salarié . contrat . statut cadre':'non'}
for (const eff of [5,20,100]) for (const mut of ['0 €/mois','40 €/mois']) {
  const b={...base,'entreprise . salariés . effectif':String(eff),'salarié . cotisations . prévoyances . santé . montant':mut}
  const d = eff==20 && mut=='0 €/mois'
  run(`SMIC eff${eff} mut ${mut}`, {...b,'salarié . contrat . salaire brut':'1897.35 €/mois'}, d)
  run(`MED eff${eff} mut ${mut}`, {...b,'salarié . rémunération . net . à payer avant impôt':'2238 €/mois'}, d)
  run(`3000 eff${eff} mut ${mut}`, {...b,'salarié . rémunération . net . à payer avant impôt':'3000 €/mois'}, d)
}
