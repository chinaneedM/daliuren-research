// Frontier mathematics screening 001: research-only, no production or divination rules.
const W=[["迟丙辰",12,11,13,"酉"],["宋代戊午",14,17,19,"酉"],["仇指南",15,7,9,"申"],["宋己未",15,7,9,"酉"],["熊癸亥",19,11,13,"酉"],["迟丙子",32,17,19,"酉"]],V=[["迟丙辰",12,11,13,"酉"],["宋代戊午",14,17,19,"酉"],["仇粹言",15,9,11,"酉"],["宋己未",15,7,9,"酉"],["熊癸亥",19,11,13,"酉"],["迟丙子",32,17,19,"酉"]];
function assert(x,m){if(!x)throw Error(m)}

function conflicts(rows){
 const limits=rows.map(([name,d,a,b,g])=>({name,L:24*d+a,R:24*d+b,g}));
 const edges=[...new Set(limits.flatMap(x=>[x.L,x.R]))].sort((a,b)=>a-b);
 const probes=[edges[0]-1,edges.at(-1)+1,...edges,...edges.slice(1).map((v,i)=>(v+edges[i])/2)];
 const domain=(1<<rows.length)-1, all=[];
 for(let mask=0;mask<=domain;mask++){
  const a=limits.filter((_,i)=>mask&(1<<i));
  const lower=Math.max(-Infinity,...a.filter(x=>x.g==="酉").map(x=>x.L));
  const upper=Math.min(Infinity,...a.filter(x=>x.g==="申").map(x=>x.R));
  const feasible=lower<upper;
  const witness=probes.find(t=>a.every(x=>x.g==="酉"?x.L<t:t<x.R));
  assert(feasible===(witness!==undefined),"interval vs grid equivalence");
  all.push({mask,feasible,witness:feasible?witness:null,names:a.map(x=>x.name)});
 }
 const cores=all.filter(x=>!x.feasible&&limits.every((_,i)=>!(x.mask&(1<<i))||all[x.mask^(1<<i)].feasible));
 const deletions=all.filter(x=>all[domain^x.mask].feasible&&limits.every((_,i)=>!(x.mask&(1<<i))||!all[domain^(x.mask^(1<<i))].feasible));
 for(const x of all)assert(x.feasible===cores.every(c=>(x.mask&c.mask)!==c.mask),"core certificate");
 return {subsets:all.length,satisfiable:all.filter(x=>x.feasible).length,unsatisfiable:all.filter(x=>!x.feasible).length,minimalConflicts:cores.map(x=>x.names),minimalDeletions:deletions.map(x=>x.names),all};
}

function perms(a){return a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(w=>[v,...w]))}

function signature(start,word){
 let state=Array.from({length:6},(_,i)=>(start>>i)&1),a=Array(6).fill(0),b=Array(36).fill(0);
 for(const k of word){
  const d=state[k]?-1:1;
  for(let i=0;i<6;i++)b[6*i+k]+=2*a[i]*d;
  b[6*k+k]+=d*d;a[k]+=d;state[k]^=1;
 }
 return {a,b,end:state.reduce((s,x,i)=>s+(x<<i),0)};
}

function pathTest(){
 const pp=perms([0,1,2,3,4,5]);let n=0;
 for(let x=0;x<64;x++){
  const ends=new Set(),first=new Set(),second=new Set();
  for(const w of pp){
   const v=signature(x,w);ends.add(v.end);first.add(v.a.join(","));second.add(v.b.join(","));
   assert(v.end===(x^63),"endpoint");
   for(let i=0;i<6;i++)for(let j=0;j<6;j++){
    const expected=i===j?1:(w.indexOf(i)<w.indexOf(j)?2*v.a[i]*v.a[j]:0);
    assert(v.b[6*i+j]===expected,"pair order certificate");
   }
   n++;
  }
  assert(ends.size===1&&first.size===1&&second.size===720,"separate all orders");
  assert(JSON.stringify(signature(x,[0,0,1]))===JSON.stringify(signature(x,[1])),"backtracking");
 }
 const p=signature(0,[0,1]),q=signature(0,[1,0]);
 assert(p.a.join()===q.a.join()&&p.end===q.end&&p.b.join()!==q.b.join(),"two-step order");
 return {starts:64,orders:720,paths:n,endpointClassesPerStart:1,firstLevelClassesPerStart:1,secondLevelClassesPerStart:720,backtrackingCounterexamples:64,twoStep:{firstThenSecond:[p.b[1],p.b[6]],secondThenFirst:[q.b[1],q.b[6]],note:"Entries are twice second-level integrals"}};
}

function main(){const original=conflicts(W),variant=conflicts(V),paths=pathTest();assert(original.minimalConflicts.length===2&&variant.minimalConflicts.length===0,"historical candidate results");return {original,variant,paths}}
console.log(JSON.stringify(main(),null,2));
