// Independent arithmetic controls, not a calendar engine or divination model.
function mod(x,n){return ((x%n)+n)%n}
function check(v,m){if(!v)throw Error(m)}
const G="甲乙丙丁戊己庚辛壬癸",Z="子丑寅卯辰巳午未申酉戌亥";
function pillar(n){return G[mod(n,10)]+Z[mod(n,12)]}

function hour(n,h){return mod(12*n+h,60)}

function month(n,m){return mod(12*n+m+2,60)}

function recover(z,q,offset=0){const t=mod(q-offset,60),h=t%12,r=(t-h)/12;return {parent:mod(25*z+36*r,60),child:h}}

function xun(n,x){const a=mod(n,10),z=mod(n,12),s=mod(z-a,12),k=mod(x-s,12);return k<10?k:null}

function wuzi(n,x){return mod(2*mod(n,10)+x,10)}

function tally(o,k){o[k]=(o[k]??0)+1}

function main(){
 const stemBranch=new Set();let legal=0;
 for(let g=0;g<10;g++)for(let z=0;z<12;z++){if(g%2!==z%2)continue;legal++;const n=mod(6*g-5*z,60);check(n%10===g&&n%12===z,"stem branch reverse");stemBranch.add(n)}
 check(legal===60&&stemBranch.size===60,"sexagenary");
 const hc={},mc={},byBranch={},out={same:0,different:0,void:0},diff={},dayHist={},allMatch=[],literal={},mismatch={past:0,next:0},invSet=new Set(),invMSet=new Set();
 for(let n=0;n<60;n++){
  let matched=0;
  for(let h=0;h<12;h++){
   const q=hour(n,h),p=month(n,h);
   check(q%10===wuzi(n,h)&&q%12===h,"hour formula");
   check(p%10===mod(2*(n%10)+2+h,10)&&p%12===mod(h+2,12),"month formula");
   check(mod(p-q,60)===2,"offset");
   const r=recover(n%12,q),s=recover(n%12,p,2);
   check(r.parent===n&&r.child===h&&s.parent===n&&s.child===h,"inverse");
   invSet.add((n%12)+","+q);invMSet.add((n%12)+","+p);
   tally(hc,q);tally(mc,p);
   check(hour(h===11?n+1:n,(h+1)%12)===mod(q+1,60),"hour rollover");
   check(month(h===11?n+1:n,(h+1)%12)===mod(p+1,60),"month rollover");
   for(const shift of [-1,1]){const rr=recover(n%12,hour(n+shift,h));check(rr.parent!==n&&rr.child===h,"wrong source differs from known truth");tally(mismatch,shift===-1?"past":"next")}
   const m=mod(h-2,12),p2=month(n,m),equal=(p2===q);
   check(equal===(h>=2),"same literal branch comparison");tally(literal,equal?"same":"different");
   const X=xun(n,h),W=wuzi(n,h);
   if(X===null){out.void++;tally(byBranch,h+":void");continue}
   const k=mod(W-X,10);check(k%2===0,"parity");tally(diff,k);
   const a=k===0?"same":"different";out[a]++;tally(byBranch,h+":"+a);matched+=+(k===0);
  }
  tally(dayHist,matched);if(matched===10)allMatch.push(pillar(n));
 }
 check(invSet.size===720&&invMSet.size===720,"bijection");
 check(Object.keys(hc).length===60&&Object.values(hc).every(n=>n===12)&&Object.values(mc).every(n=>n===12),"fibers");
 check(out.same===120&&out.different===480&&out.void===120,"xun counts");
 check(Object.keys(diff).length===5&&Object.values(diff).every(n=>n===120),"even differences uniform");
 for(let h=0;h<12;h++)check(byBranch[h+":same"]===10&&byBranch[h+":different"]===40&&byBranch[h+":void"]===10,"per branch counts");
 check(allMatch.join(",")==="甲子,己巳,戊午,癸亥","all match");
 check(literal.same===600&&literal.different===120,"literal branch");
 const joint=new Set();for(let t=0;t<120;t++)joint.add((t%60)+","+(t%24));
 check(joint.size===120,"joint count");let good=0;for(let a=0;a<60;a++)for(let b=0;b<24;b++){const yes=joint.has(a+","+b);check(yes===(a%12===b%12),"joint compatibility");good+=+yes}
 check(good===120,"joint compatibility count");
 return {legalStemBranch:legal,nominalHourPairs:720,nominalMonthPairs:720,uniqueHourPillars:Object.keys(hc).length,eachChildPreimages:12,inverseHourPairs:invSet.size,inverseMonthPairs:invMSet.size,literalBranch:literal,wrongDayStemSource:mismatch,wrongSourceExample:{day:pillar(0),observedHour:pillar(hour(1,0)),decodedDay:pillar(recover(0,hour(1,0)).parent)},xun:{...out,defined:600,byDifference:diff,dayMatchHistogram:dayHist,fullMatchDays:allMatch},joint:{period:120,compatible:good,allPairLabels:60*24,sexagenaryTo24Choices:2,mod24ToSexagenaryChoices:5,example:[0,60].map(t=>({t,gz:pillar(t),r8:t%8,r6:t%6,r24:t%24}))}}
}
console.log(JSON.stringify(main(),null,2));
