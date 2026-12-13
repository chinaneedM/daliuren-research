// Research-only: witness H76 comparison and F60 depth replay, no production imports.
import {readFileSync} from 'node:fs';
function audit(first,second){
const B="子丑寅卯辰巳午未申酉戌亥",G="甲乙丙丁戊己庚辛壬癸",L=[2,4,5,7,5,7,8,10,11,1],be=[4,2,0,0,2,1,1,2,3,3,2,4],ge=[0,0,1,1,2,2,3,3,4,4],m=x=>(x%12+12)%12,k=(a,b)=>(a+2)%5===b,uniq=a=>[...new Set(a)];
const a=new Map(),b=new Map();for(const l of first.trim().split("\n")){const [day,v]=l.split(" ");if(!/^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]$/.test(day)||!/^([子丑寅卯辰巳午未申酉戌亥][HCJWZ])+$/.test(v))throw Error("bad first row");for(const x of v.matchAll(/(.)([HCJWZ])/g)){const key=day+x[1];if(a.has(key))throw Error("duplicate first");a.set(key,x[2])}}
for(const l of second.trim().split("\n")){const [page,...items]=l.split(" ");if(+page<30||+page>46||!items.length)throw Error("bad page");for(const item of items){if(!/^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]{2}[HCJWZ]$/.test(item))throw Error("bad second key");const key=item.slice(0,3);if(b.has(key))throw Error("duplicate second");b.set(key,item[3])}}
if(a.size!==76||b.size!==76||[...a].some(([key,value])=>b.get(key)!==value))throw Error("H76 fine labels differ");
const counts={};for(const x of b.values())counts[x]=(counts[x]||0)+1;
let multi=[];for(let i=0;i<60;i++){const g=i%10,b=i%12,d=6,u=m(L[g]+6),h=x=>m(x+d),up=[u,h(u),h(b),h(h(b))],lo=[ge[g],be[u],be[b],be[h(b)]],low=up.filter((x,j)=>k(lo[j],be[x])),high=up.filter((x,j)=>k(be[x],lo[j])),c=uniq(low.length?low:high),p=c.filter(x=>x%2===g%2),cs=p.length?p:c;
const dep=x=>{let n=0;for(let j=m(x-d);j!==x;j=m(j+1))for(const e of [be[j],...ge.filter((_,i)=>L[i]===j)])n+=+(low.length?k(e,be[x]):k(be[x],e));return n};
if(cs.length>1){const max=Math.max(...cs.map(dep)),eq=cs.filter(x=>dep(x)===max),rank=[1,2,0],order=x=>g%2===0?(up.slice(0,2).includes(x)?0:1):(up.slice(2).includes(x)?0:1),chosen=eq.slice().sort((x,y)=>rank[m(x-d)%3]-rank[m(y-d)%3]||order(x)-order(y)||up.indexOf(x)-up.indexOf(y))[0];multi.push({key:G[g]+B[b]+B[u],candidates:cs.map(x=>[B[x],dep(x),B[m(x-d)]]),tie:eq.length>1,trans:[chosen,h(chosen),h(h(chosen))].map(x=>B[x]).join("")})}}
const expected={"甲子申":"寅申寅","戊辰亥":"亥巳亥","庚午寅":"寅申寅","甲午申":"寅申寅","戊戌亥":"亥巳亥","庚子寅":"寅申寅"};
if(multi.length!==6||multi.some(x=>expected[x.key]!==x.trans)||JSON.stringify(multi.filter(x=>x.tie).map(x=>x.key))!==JSON.stringify(["戊辰亥","戊戌亥"]))throw Error("F60 depth baseline changed");
return {first:a.size,second:b.size,counts,fanyinDomain:60,multi};
}
const load=path=>readFileSync(new URL('../'+path,import.meta.url),'utf8');
console.log(JSON.stringify(audit(load('study/data/tanyuan-1946-h76-fine-labels-r1.txt'),load('study/data/tanyuan-158-h76-fine-labels-r1.txt')),null,2));
