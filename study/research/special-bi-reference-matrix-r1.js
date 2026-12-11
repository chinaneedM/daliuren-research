// Research only; candidate sets, no production rule changes.
function audit(){
 const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",L=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],G=[0,0,1,1,2,2,3,3,4,4],rank=[1,2,0,1,2,0,1,2,0,1,2,0];
 const six=[["甲戌",2,"辰","子"],["戊子",9,"寅","午"],["壬戌",5,"辰","申"],["庚子",10,"午","戌"],["甲辰",8,"戌","子"],["乙卯",10,"丑","亥"]];let rows=[];
 for(let i=0;i<60;i++)for(let d=1;d<12;d++){if(d===6)continue;const s=i%10,b=i%12,h=x=>(x+d)%12,lo=[L[s],h(L[s]),b,h(b)],u=lo.map(h),f=[G[s],E[lo[1]],E[b],E[lo[3]]],idx=[0,1,2,3],z=idx.filter(x=>(E[u[x]]-f[x]+5)%5===2),w=idx.filter(x=>(f[x]-E[u[x]]+5)%5===2),p=z.length?z:w,bi=p.filter(x=>(u[x]+s)%2===0),pool=[...new Set((bi.length?bi:p).map(x=>u[x]))];if(pool.length<2)continue;
 const v=pool.map(x=>{let l=(x-d+12)%12,hit=e=>z.length?(E[x]-e+5)%5===2:(e-E[x]+5)%5===2;const cells=t=>[[B[t],E[t]],...L.flatMap((v,j)=>v===t?[[S[j],G[j]]]:[])];let hits=[];for(let t=l;t!==x;t=(t+1)%12)hits.push(...cells(t).filter(y=>hit(y[1])).map(y=>y[0]));let terminal=cells(x).filter(y=>hit(y[1])).map(y=>y[0]);let independent=0;for(let t=0;t<12;t++)if((t-l+12)%12<d)independent+=cells(t).filter(y=>hit(y[1])).length;if(independent!==hits.length)throw Error("walk mismatch");return {v:B[x],l:B[l],n:hits.length,ni:hits.length+terminal.length,hits:hits.join(""),terminal:terminal.join(""),g:rank[l],c:rank[x],p:(E[x]+1)%5===G[s]}});
 const pick=(key,max=false)=>v.filter(x=>x[key]===(max?Math.max:Math.min)(...v.map(y=>y[key]))).map(x=>x.v).sort().join("");rows.push({day:S[s]+B[b],d,bi:!!bi.length,v,A:pick("n",true),Ai:pick("ni",true),B:pick("g"),C:pick("c"),P:v.filter(x=>x.p).map(x=>x.v).join("")});}
 const count=xs=>({n:xs.length,AneqB:xs.filter(x=>x.A!==x.B).length,AneqC:xs.filter(x=>x.A!==x.C).length,BneqC:xs.filter(x=>x.B!==x.C).length,AneqAi:xs.filter(x=>x.A!==x.Ai).length,PneqA:xs.filter(x=>x.P&&x.P!==x.A).length,PneqB:xs.filter(x=>x.P&&x.P!==x.B).length,PneqC:xs.filter(x=>x.P&&x.P!==x.C).length});
 const selected=six.map(([day,d,j,q])=>({...rows.find(x=>x.day===day&&x.d===d),j,q})),all=count(rows),parent=count(rows.filter(x=>x.P)),endChanges=rows.filter(x=>x.A!==x.Ai),terminalDepthChanges=rows.filter(x=>x.v.some(y=>y.n!==y.ni)).length;
 if(JSON.stringify(Object.values(all))!==JSON.stringify([76,35,40,55,1,20,16,24])||JSON.stringify(Object.values(parent))!==JSON.stringify([36,16,23,28,0,20,16,24])||selected.some(x=>x.B!==x.j||x.P!==x.q)||endChanges.length!==1||endChanges[0].day!=="丁卯"||endChanges[0].d!==1)throw Error("audit mismatch");
 return {selected,all,parent,endChanges,terminalDepthChanges,rows};
}
const result=audit();
console.log(JSON.stringify(result,null,2));
