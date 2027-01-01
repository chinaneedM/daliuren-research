// Independent finite checks. Node, no dependencies, no Python import.
'use strict';
const {readFileSync}=require('node:fs'), assert=require('node:assert/strict');
const read=name=>JSON.parse(readFileSync(__dirname+'/../data/'+name+'.json','utf8'));
const r=read('frontier-math-20270101-r2'), book=read('tanyuan-transmissions-2845-r1');
const range=n=>Array.from({length:n},(_,i)=>i), eq=assert.deepStrictEqual;
function clocks(){
 for(const alt of [false,true]) for(const all of [false,true]){
  const a=r.clocks[(alt?'variant':'original')+(all?'_all':'_exists')];
  const L=[299,353,alt?369:367,367,467,785];
  function cover(t){
   return L.reduce((mask,h,i)=>{
    const duration=Math.min(120,Math.max(0,t-h*60));
    const old=(i!==2||alt), length=old?duration:120-duration;
    return mask + ((all?length===120:length>0)?1<<i:0);
   },0);
  }
  const seen=new Set();
  for(let t=298*60;t<=788*60;t++)seen.add(cover(t));
  const sat=m=>[...seen].some(x=>(m&x)===m);
  const subsets=range(64);
  for(const m of subsets){
   eq(sat(m),Object.hasOwn(a.witness_min_by_mask,m));
   if(sat(m))eq(cover(a.witness_min_by_mask[m])&m,m);
  }
  const min=pred=>subsets.filter(m=>pred(m)&&!subsets.some(k=>k!==m&&(k&m)===k&&pred(k)));
  eq(min(m=>!sat(m)),a.cores);
  eq(min(m=>sat(63^m)),a.repairs);
  eq(subsets.filter(sat).length,a.count);
 }
 for (const [n,weak,strong] of r.clocks.trace_n_weak_strong){
  const words=range(2**n).map(x=>x.toString(2).padStart(n,'0'));
  eq(words.filter(w=>!w.includes('10')).length,weak);
  eq(words.filter(w=>!(w+'0').includes('10')).length,strong);
 }
}
function paths(){
 const names=['木','火','土','金','水'], branches=['寅卯','巳午','丑辰未戌','申酉','亥子'];
 for(const e of book.edits){
  const x=[e.before[0],book.cells.find(c=>c.key===e.key).seq[0],e.small_initial];
  const pairs=[3,5,6].filter(m=>new Set(x.filter((_,i)=>m>>i&1)).size>1);
  eq([x.join(''),pairs],r.voices[e.key]);
 }
 function summary(W){
  const sets=range(4).map(()=>new Map());
  for(const w of W){
   function integral(time){
    const [x,y,z]=w.map((k,i)=>[...range(5).map(j=>+(j===k)),i*time]);
    // Twice integral (X_i-X_i(0)) dX_j by endpoint trapezoids.
    return [w[0],...range(36).map(k=>{
     const i=k%6,j=Math.floor(k/6);
     return (y[i]-x[i])*(y[j]-x[j])+(z[i]+y[i]-2*x[i])*(z[j]-y[j]);
    })];
   }
   [w[0]+','+w[2],integral(0).join(),integral(1).join(),w.join()].forEach((key,i)=>{
     const m=sets[i];m.set(key,1+(m.get(key)||0));
   });
  }
  return sets.map(m=>[m.size,Math.max(...m.values()),[...m.values()].reduce((s,x)=>s+x*(x-1)/2,0)]);
 }
 eq(summary(range(125).map(i=>[i%5,Math.floor(i/5)%5,Math.floor(i/25)])),r.paths.phase_125);
 eq(summary(book.cells.map(x=>[...x.seq].map(c=>branches.findIndex(b=>b.includes(c))))),r.paths.table_179);
 eq(new Set(book.cells.map(x=>x.seq)).size,r.paths.branch_sequences);
}
function flips(){
 for(let n=1;n<=6;n++){
  const seen=range(4).map(()=>new Set());
  for(let i=0;i<6**n;i++){
   let bits=0;
   const events=range(n).map(j=>{
    const k=Math.floor(i/6**j)%6;
    bits^=1<<k;
    return [k,bits>>k&1?1:-1,j];
   });
   const a=range(36).fill(0),b=range(6).fill(0),c=range(6).fill(0);
   for(const [k,d,j] of events){
    for(const [l,e,h] of events) if(h<j){a[6*l+k]+=d*e;a[6*k+l]-=d*e;}
    b[k]+=d*(2*j+1);c[k]+=d*(3*j*j+3*j+1);
   }
   let key='';
   [bits,a,b,c].forEach((part,t)=>seen[t].add(key+='|'+part));
  }
  eq(seen.map(x=>x.size),r.flips.counts[n]);
 }
}
function others(){
 const pairs=range(3).map(()=>[0,0,0]);
 for(let h=1;h<=12;h++)for(let k=1;k<=12;k++){
  let hits=[0,0,0];
  for(let n=1;n<=24;n++){
   const raw=n+h,small=1+(n-1)%8+k;
   if(raw%8===small%8&&raw%6===small%6)hits[Math.floor((n-1)/8)]++;
  }
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)pairs[i][j]+=hits[i]*hits[j];
 }
 eq(pairs,r.meihua.paired_same_hour);
 for(const n of [4,6,12]){
  const masks=range(1<<(n-1)).map(i=>range(n).filter(k=>(2*i+1)>>k&1));
  const ct={};
  for(const a of masks)for(const b of masks)if(a.length*b.length===n){
   const dif=x=>new Set(x.flatMap(i=>x.filter(j=>j!==i).map(j=>(i-j+n)%n)));
   if(![...dif(a)].some(x=>dif(b).has(x)))ct[a.length]=(ct[a.length]||0)+1;
  }
  eq(ct,r.finite.normalized_factors[n]);
 }
 // Forward dictionary, velocities and masses unknown. No polynomial inversion.
 const keys=new Set();
 for(let x=1;x<=5;x++)for(let y=x+1;y<=5;y++)
 for(let a=1;a<=3;a++)for(let b=1;b<=3;b++)
 for(let u=-1;u<=1;u++)for(let v=-1;v<=1;v++){
  let key=[3,4,5,6].map(k=>a*(60/x)**k+b*(60/y)**k);
  for(const k of [4,5])key.push(a*u*(60/x)**k+b*v*(60/y)**k);
  assert(key.every(Number.isSafeInteger));
  keys.add(key.join());
 }
 eq(keys.size,r.tides.tests);
}
clocks();paths();flips();others();
console.log('OK: clocks, readings, signatures, paired hours, direct sums, axial moments');
