// Research only: no production rule change. Enumerate 600 day/offset configurations.
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",L=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],G=[0,0,1,1,2,2,3,3,4,4];
const rows=[];
for(let i=0;i<60;i++)for(let d=1;d<12;d++){
 if(d===6)continue;
 const s=i%10,b=i%12,lo=[L[s],(L[s]+d)%12,b,(b+d)%12],u=lo.map(x=>(x+d)%12),f=[G[s],E[lo[1]],E[b],E[lo[3]]],idx=[0,1,2,3];
 const z=idx.filter(x=>(E[u[x]]-f[x]+5)%5===2),w=idx.filter(x=>(f[x]-E[u[x]]+5)%5===2),p=z.length?z:w,bi=p.filter(x=>(u[x]+s)%2===0),pool=[...new Set((bi.length?bi:p).map(x=>u[x]))];
 if(pool.length<2)continue;
 const vals=pool.map(v=>{const l=(v-d+12)%12;let n=0,walk=0;
 const hit=e=>z.length?(E[v]-e+5)%5===2:(e-E[v]+5)%5===2;
 for(let t=0;t<12;t++)if((t-l+12)%12<d)n+=[E[t],...G.filter((_,j)=>L[j]===t)].filter(hit).length;
 for(let t=l;t!==v;t=(t+1)%12)walk+=[E[t],...G.filter((_,j)=>L[j]===t)].filter(hit).length;
 if(n!==walk)throw Error("depth disagreement");
 return {v:B[v],n,par:(E[v]+1)%5===G[s]};});
 const par=vals.filter(x=>x.par),mx=Math.max(...vals.map(x=>x.n));
 if(par.length>1)throw Error("unexpected multiple parent candidates");
 rows.push({day:S[s]+B[b],d,bi:bi.length>0,vals,relation:par.length!==1?"none":par[0].n<mx?"lower":vals.filter(x=>x.n===mx).length>1?"tie":"unique-max"});
}
const counts={};for(const x of rows){const k=(x.bi?"俱比":"俱不比")+"/"+x.relation;counts[k]=(counts[k]||0)+1;}
const expected={"俱不比/none":5,"俱比/none":35,"俱比/tie":6,"俱比/lower":14,"俱比/unique-max":16};
if(rows.length!==76||Object.entries(expected).some(([k,v])=>counts[k]!==v)||Object.keys(counts).length!==5)throw Error("domain mismatch");
console.log(JSON.stringify({counts,rows},null,2));
