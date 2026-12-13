// Research-only replay. No production imports or side effects.
// Usage from any directory: node scripts/research_tanyuan_720_audit.mjs [--details]
// Inputs are accumulated historical transcriptions, NOT independently re-read scans.
// The second witness output is a derived sensitivity test, not a second full dataset.
import {readFileSync} from 'node:fs';
const paths=[
  "study/SESSION-2071-TANYUAN-TWELVE-DAY-CLOSURE-AND-ZIMAO-ORDER-R1.md",
  "study/SESSION-2072-TANYUAN-FOUR-DAYS-AND-MAOXING-SIXTEEN-AUDIT-R1.md",
  "study/SESSION-2073-TANYUAN-TWENTY-DAYS-AND-1946-FIFTH-EDITION-R1.md",
  "study/SESSION-2074-TANYUAN-TWENTY-FOUR-DAYS-AND-RANK-ENCODING-R1.md",
  "study/SESSION-2075-TANYUAN-TWENTY-EIGHT-DAYS-AND-RANK-REGRESSION-R1.md",
  "study/SESSION-2076-TANYUAN-THIRTY-SIX-DAYS-AND-DINGYOU-VARIANT-R1.md",
  "study/SESSION-2077-TANYUAN-FORTY-DAYS-AND-SECOND-WITNESS-BACKFILL-R1.md",
  "study/SESSION-2078-TANYUAN-FORTY-FOUR-DAYS-AND-BAZHUAN-SIXTEEN-R1.md",
  "study/SESSION-2079-TANYUAN-FORTY-EIGHT-DAYS-AND-MAOXING-WITNESS-CLOSURE-R1.md",
  "study/SESSION-2080-TANYUAN-FIFTY-TWO-DAYS-AND-RANK-POLARITY-R1.md",
  "study/SESSION-2081-TANYUAN-720-CHART-WITNESS-AND-DOMAIN-CLOSURE-R1.md"
];
const labelPath="study/data/tanyuan-1946-h76-fine-labels-r1.txt";
function audit(sources,labels){
 const B="子丑寅卯辰巳午未申酉戌亥",G="甲乙丙丁戊己庚辛壬癸",L=[2,4,5,7,5,7,8,10,11,1],be=[4,2,0,0,2,1,1,2,3,3,2,4],ge=[0,0,1,1,2,2,3,3,4,4],pun=[3,10,5,0,4,8,6,1,2,9,7,11],m=x=>(x%12+12)%12,k=(a,b)=>(a+2)%5===b,uniq=a=>[...new Set(a)],rank=[1,2,0];
 const days=Array.from({length:60},(_,i)=>G[i%10]+B[i%12]);const rows=new Map();let duplicates=0;for(const source of sources)for(const l of source.split("\n")){const v=l.trim().split(/\s+/);if(v.length!==13||!days.includes(v[0])||!v.slice(1).every(x=>/^[MBSRVFKYHJEAX][子丑寅卯辰巳午未申酉戌亥]{3}$/.test(x)))continue;if(rows.has(v[0])){if(rows.get(v[0]).join(" ")!==v.slice(1).join(" "))throw Error("conflicting primary transcription: "+v[0]);duplicates++;}else rows.set(v[0],v.slice(1))}
 if(rows.size!==60||days.some(d=>!rows.has(d)))throw Error("missing day");
 const fine=new Map();for(const l of labels.trim().split("\n")){const [day,v]=l.split(" ");for(const a of v.matchAll(/([子丑寅卯辰巳午未申酉戌亥])([HCJWZ])/g)){const key=day+a[1];if(fine.has(key))throw Error("duplicate fine label "+key);fine.set(key,a[2])}}
 function calc(g,b,u,cycleBreak){
  const a=L[g],d=m(u-a),h=x=>m(x+d),up=[u,h(u),h(b),h(h(b))],lo=[ge[g],be[u],be[b],be[h(b)]],low=up.filter((x,i)=>k(lo[i],be[x])),high=up.filter((x,i)=>k(be[x],lo[i])),c=uniq(low.length?low:high),p=c.filter(x=>x%2===g%2),cs=p.length?p:c;
  const dep=x=>{let n=0;for(let j=m(x-d);j!==x;j=m(j+1)){for(const e of [be[j],...ge.filter((_,i)=>L[i]===j)])n+=+(low.length?k(e,be[x]):k(be[x],e));}return n;};
  const order=x=>g%2===0?(up.slice(0,2).includes(x)?0:1):(up.slice(2).includes(x)?0:1),choose=(rr=rank)=>cs.slice().sort((x,y)=>dep(y)-dep(x)||rr[m(x-d)%3]-rr[m(y-d)%3]||order(x)-order(y)||up.indexOf(x)-up.indexOf(y))[0];
  const s=(cat,...v)=>cat+v.map(i=>B[i]).join(""),chain=(cat,x)=>s(cat,x,h(x),h(h(x)));
  let out,tie=null;
  if(d===0){const x=c.length?choose():(g%2?b:a);let y=pun[x];if(y===x)y=x===a?b:a;let z=pun[y];if(z===y||(cycleBreak&&z===x))z=m(y+6);out=s("V",x,y,z)}
  else if(d===6)out=c.length?chain("F",choose()):s("F",[2,11,8,5][b%4],h(b),u);
  else if(c.length){const type=c.length===1?(low.length?(low.length===1&&!high.length?"S":"R"):"M"):p.length===1?(low.length?"B":"K"):"H";out=chain(type,choose());if(type==="H"){const max=Math.max(...cs.map(dep)),eq=cs.filter(x=>dep(x)===max);if(eq.length>1)tie={candidates:eq.map(x=>[B[x],dep(x),B[m(x-d)]]),chosen:B[choose()],wrongMinRank:B[choose([1,0,2])],maxRankEquivalent:B[choose([-1,0,-2])]};}}
  else if(a===b)out=s("X",g%2?m(up[3]-2):m(u+2),u,u);
  else {for(const [type,fn] of [["Y",x=>k(be[x],ge[g])],["E",x=>k(ge[g],be[x])]]){const cc=uniq(up.filter(fn)),pp=cc.filter(x=>x%2===g%2);if(cc.length){out=chain(type,(pp.length?pp:cc)[0]);break}}if(!out)out=uniq(up).length===4?(g%2?s("A",m(9-d),u,h(b)):s("A",h(9),h(b),u)):s("J",g%2?m(b+4):h(L[(g+5)%10]),u,u)}
  return {out,tie};
 }
 const counts={},fineCounts={},baselineDiff=[],candidateDiff=[],changed=[],ties=[];let maoxing=0,bazhuan=0,seenFine=0,secondTrans=0,secondBoth=0;
 for(let i=0;i<60;i++){const g=i%10,b=i%12,day=days[i];for(let u=0;u<12;u++){const key=day+B[u],v=rows.get(day)[u],a=calc(g,b,u,false),c=calc(g,b,u,true),second=key==="丁酉亥"?"M亥卯未":v;counts[v[0]]=(counts[v[0]]||0)+1;if(v!==a.out)baselineDiff.push([key,v,a.out]);if(v!==c.out)candidateDiff.push([key,v,c.out]);if(a.out!==c.out)changed.push(key);maoxing+=+((v[0]==="A")===(c.out[0]==="A"));bazhuan+=+((v[0]==="X")===(c.out[0]==="X"));secondTrans+=+(second.slice(1)===c.out.slice(1));secondBoth+=+(second===c.out);if(v[0]==="H"){const fl=fine.get(key);if(!fl)throw Error("missing fine label "+key);seenFine++;fineCounts[fl]=(fineCounts[fl]||0)+1;}else if(fine.has(key))throw Error("non-H fine label "+key);if(c.tie)ties.push({key,fine:fine.get(key),...c.tie,source:v});}}
 if(seenFine!==fine.size)throw Error("extra fine labels");
 const metrics=diff=>({trans:720-diff.filter(x=>x[1].slice(1)!==x[2].slice(1)).length,both:720-diff.length,diff});
 return {days:rows.size,duplicates,counts,fineCounts,baseline:metrics(baselineDiff),candidate:metrics(candidateDiff),secondWitnessDerived:{trans:secondTrans,both:secondBoth,scope:"primary transcription with one documented override; not independent second transcription"},changed,maoxing,bazhuan,ties};
}
const load = path => readFileSync(new URL('../'+path, import.meta.url),'utf8');
const result = audit(paths.map(load),load(labelPath));
const expected={days:60,baselineTrans:716,baselineBoth:715,candidateTrans:719,candidateBoth:718,maoxing:720,bazhuan:720,ties:13};
const observed={days:result.days,baselineTrans:result.baseline.trans,baselineBoth:result.baseline.both,candidateTrans:result.candidate.trans,candidateBoth:result.candidate.both,maoxing:result.maoxing,bazhuan:result.bazhuan,ties:result.ties.length};
if(Object.entries(expected).some(([k,v])=>observed[k]!==v)||result.ties.some(x=>x.chosen!==x.maxRankEquivalent)||JSON.stringify(result.changed)!==JSON.stringify(['丁卯未','己卯未','辛卯戌'])||result.fineCounts.H!==40||result.fineCounts.C!==24||result.fineCounts.J!==9||result.fineCounts.W!==2||result.fineCounts.Z!==1)throw Error('research baseline changed; inspect source evidence before updating expectations');
const output=process.argv.includes('--details')?result:{...result,ties:result.ties.map(t=>({key:t.key,fine:t.fine,chosen:t.chosen,wrongMinRank:t.wrongMinRank}))};
console.log(JSON.stringify(output,null,2));
