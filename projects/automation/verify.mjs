import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const dir=new URL('./',import.meta.url);
const wf=JSON.parse(fs.readFileSync(new URL('n8n_advanced_workflow.json',dir)));
const args=process.argv.slice(2);
let data;
if(args[0]){
 const raw=JSON.parse(fs.readFileSync(args[0]));
 const runData=raw.data?.resultData?.runData??raw.resultData?.runData??raw.runData;
 if(!runData)throw Error('Cannot locate native runData');
 data=runData['Reconcile and apply gate'].at(-1).data.main[0];
 console.log('Source: native n8n run data');
}else{
 data=[{json:{}}];
 for(const n of wf.nodes.slice(1)) data=vm.runInNewContext('(function(){'+n.parameters.jsCode+'})()',{$input:{all:()=>data}});
 console.log('Source: JavaScript code-node harness (not native n8n execution)');
}
data=JSON.parse(JSON.stringify(data));
const batches=Object.fromEntries(data.map(x=>[x.json.batch_id,x.json]));
let passed=0;
const eq=(a,b,label)=>{assert.deepEqual(a,b,label);console.log('PASS '+label);passed++;};
const m=batches.mixed,c=batches.clean;
eq(Object.keys(batches).sort(),['clean','mixed'],'both batches present');
eq(m.raw_rows,19,'mixed source row count');eq(m.unique_ids,16,'unique ids');
eq(m.duplicate_extra,1,'identical repeat deduplicated');eq(m.superseded,1,'old revision superseded');
const expected={READY_FOR_HUMAN_SIGNOFF:['Q01','Q06','Q08','Q13'],EDIT:['Q02','Q09'],ESCALATE:['Q03','Q04','Q10','Q12'],QUARANTINE:['Q05','Q07','Q11','Q14','Q15','Q16']};
for(const [k,ids] of Object.entries(expected))eq(m.queues[k].map(x=>x.review_id),ids,k+' exact membership');
eq(m.counts,{READY_FOR_HUMAN_SIGNOFF:4,EDIT:2,ESCALATE:4,QUARANTINE:6},'mixed counts');
eq(m.queues.QUARANTINE.find(x=>x.review_id==='Q07').reason,'conflicting_latest_revision','conflict fail closed');
eq(m.queues.READY_FOR_HUMAN_SIGNOFF.find(x=>x.review_id==='Q08').total,7,'latest revision used');
eq(m.queues.ESCALATE.find(x=>x.review_id==='Q12').reason,'major_or_critical','severity precedence');
eq(m.gate,'HOLD','mixed batch hold');
eq(c.raw_rows,3,'clean source count');
eq(c.counts,{READY_FOR_HUMAN_SIGNOFF:3,EDIT:0,ESCALATE:0,QUARANTINE:0},'clean routing');
eq(c.gate,'AWAIT_HUMAN_SIGNOFF','clean batch awaits human');
for(const b of [m,c]){eq(b.reconciled,true,b.batch_id+' reconciliation');eq(b.approval_authorized,false,b.batch_id+' no autonomous approval');eq(b.external_actions,0,b.batch_id+' no external side effects');eq(JSON.stringify(b).includes('raw_response'),false,b.batch_id+' no raw response published');}
console.log(passed+' assertions passed');
fs.writeFileSync(new URL(args[0]?'native-results.json':'harness-results.json',dir),JSON.stringify(batches,null,2)+'\n');
