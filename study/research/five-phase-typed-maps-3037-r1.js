// Finite-domain comparison only. No divination or production rule changes.
function mod(x,n){return ((x%n)+n)%n}
function ck(x,m){if(!x)throw Error(m)}
const E="木火土金水",G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const elem=g=>Math.floor(g/2),H=g=>mod(g+5,10),P=g=>g%2?H(g):g,C=g=>mod(g+2,5);
const yangHome=[2,5,5,8,11],oldD=[2,8,5,11,5,11,8,10,11,5];
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}

function main(){
 const ids=[0,1,2,3,4],ps=perms(ids),rows=[];let pairMatch=0;
 const matches=ps.filter(p=>ids.every(q=>p[q]===mod(q+2,5)));
 ck(matches.length===1,"unique control matching");
 for(let q=0;q<5;q++){let g=2*q,h=H(g);ck(elem(h)===mod(q+2,5)&&h%2===1&&P(h)===g,"pair and virtue");ck(C(g)===C(h),"pair target");pairMatch+=+(C(g)===q);rows.push({pair:G[g]+G[h],yangPhase:E[q],yinPhase:E[elem(h)],pairedDay:E[q],hua:E[C(g)],de:B[yangHome[q]],chenStem:G[mod(2*g+4,10)]})}
 ck(pairMatch===1,"only one phase agrees");
 const full=Array.from({length:10},(_,g)=>yangHome[elem(P(g))]);
 ck(full.join(",")==="2,8,5,11,5,2,8,5,11,5","day virtue");
 const variant=full.map((v,i)=>v!==oldD[i]?G[i]:null).filter(Boolean);
 ck(variant.join(",")==="己,辛","variant");
 const anchorMatches=[],phaseMatches=[];
 for(let x=0;x<12;x++){
  if(ids.every(g=>elem(mod(2*g+x,10))===C(g)))phaseMatches.push(B[x]);
  if(ids.every(g=>mod(2*g+x,10)===2*C(g)))anchorMatches.push(B[x]);
 }
 ck(phaseMatches.join(",")==="辰,巳"&&anchorMatches.join(",")==="辰","anchor discrimination");
 const autos=ps.filter(p=>ids.every(q=>p[mod(q+1,5)]===mod(p[q]+1,5)&&p[mod(q+2,5)]===mod(p[q]+2,5)));
 const autoC=autos.filter(p=>ids.every(q=>p[mod(2*q+2,5)]===mod(2*p[q]+2,5)));
 ck(autos.length===5&&autoC.length===1,"automorphisms");
 const lift={order5:0,order10:0};const squares=new Set();
 for(let mask=0;mask<32;mask++){
  const f=g=>2*mod(elem(g)+1,5)+((g%2)^((mask>>elem(g))&1));
  let a=0,k=0;do{a=f(a);k++;ck(k<=10,"lift cycle")}while(a!==0);
  lift["order"+k]++;
  squares.add(Array.from({length:10},(_,g)=>f(f(g))).join(","));
 }
 ck(lift.order5===16&&lift.order10===16&&squares.size===16,"lift underdetermination");
 const face=["相","旺","废","囚","死"],rest=["王","相","死","囚","休"];
 let same=0;for(let a=0;a<5;a++)for(let b=0;b<5;b++)same+=+(face[mod(b-a,5)]===rest[mod(b-a,5)]);
 ck(same===5,"role labels");
 const counts=[0,0,0,0,0],seqs=new Set(),per=ids.map(()=>new Set());
 for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<5;c++){let u=mod(b-a,5),v=mod(c-b,5),w=mod(c-a,5);ck(mod(u+v,5)===w,"composition");counts[w]++;seqs.add(u+","+v);per[w].add(u+","+v)}
 ck(counts.every(n=>n===25)&&seqs.size===25&&per.every(s=>s.size===5),"two-step information loss");
 const hnum=[[3,8],[7,2],[5,10],[9,4],[1,6]],mapped=Array.from({length:10},(_,g)=>hnum[elem(g)][g%2]);
 ck(new Set(mapped).size===10,"phase parity crosswalk");
 const hPairs=ids.map(q=>[mapped[2*q],mapped[H(2*q)]]);
 ck(hPairs.every(([a,b])=>mod(a-b,10)!==5),"different pairing");
 return {rows,dayVirtue:full.map(x=>B[x]),variantDiff:variant,matchingCandidates:ps.length,matchingSolutions:matches.length,pairedDayHuaMatch:pairMatch,phaseMatches,anchorMatches,automorphisms:autos.length,autoWithC:autoC.length,lift,distinctSquares:squares.size,restFaceSame:same,compositionCounts:counts,compositionSequenceCount:seqs.size,perEndpointSequences:per.map(x=>x.size),hetuMap:mapped,hetuHepairs:hPairs};
}
console.log(JSON.stringify(main(),null,2));
