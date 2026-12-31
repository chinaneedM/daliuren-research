// Research-only idealized solar geometry. No qi meter, weather or divination predictions.
const names=["春分","清明","谷雨","立夏","小满","芒种","夏至","小暑","大暑","立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒","立春","雨水","惊蛰"];
const epsilon=23.43928*Math.PI/180, solarConstant=1361;
function mod(x,n){return ((x%n)+n)%n}

function ck(x,m){if(!x)throw Error(m)}

function delta(j){return Math.asin(Math.sin(epsilon)*Math.sin(j*Math.PI/12))}

function direction(j){j=mod(j,24);return j===6||j===18?0:Math.cos(j*Math.PI/12)>0?1:-1}

function geo(j,lat){
 const d=delta(j),p=lat*Math.PI/180,H=Math.acos(Math.max(-1,Math.min(1,-Math.tan(p)*Math.tan(d))));
 return {delta:d*180/Math.PI,noon:90-Math.abs(lat-d*180/Math.PI),day:24*H/Math.PI,mean:solarConstant/Math.PI*(H*Math.sin(p)*Math.sin(d)+Math.cos(p)*Math.cos(d)*Math.sin(H))};
}

function bins(rows,fields){
 const m=new Map();for(const a of rows){const k=fields.map(f=>Math.round(a[f]*1e8)).join(",");const x=m.get(k)||[];x.push(a.name);m.set(k,x)}
 return [...m.values()];
}

function main(){
 const report=[];let inverseError=0;
 for(let j=0;j<24;j++){
  const s=Math.sin(delta(j))/Math.sin(epsilon),c=Math.cos(j*Math.PI/12),l=mod(Math.atan2(s,c)*180/Math.PI,360);
  inverseError=Math.max(inverseError,Math.abs(mod(l-j*15+180,360)-180));
 }
 ck(inverseError<1e-9,"phase inverse");
 for(const lat of [35,-35,0]){
  const a=names.map((name,j)=>({name,j,direction:direction(j),...geo(j,lat)}));
  const signed=bins(a,["delta"]),local=bins(a,["noon","day"]),absFlux=bins(a,["noon","day","mean"]),withDirection=bins(a,["delta","direction"]);
  ck(signed.length===13&&signed.filter(b=>b.length===2).length===11,"signed declination classes");
  ck(local.length===(lat===0?7:13)&&absFlux.length===local.length,"local geometric classes");
  ck(withDirection.length===24,"trend resolves distinct terms");
  for(let j=0;j<24;j++){
   const k=mod(12-j,24),x=a[j],y=a[k];for(const f of ["delta","noon","day","mean"])ck(Math.abs(x[f]-y[f])<1e-9,"same instantaneous geometry");
   ck(x.direction===-y.direction,"opposite trend");
   if(lat===0)ck(Math.abs(x.day-12)<1e-9,"equatorial day");
  }
  report.push({latitude:lat,signedDeclinationClasses:signed.length,noonDayClasses:local.length,includingIdealizedFluxClasses:absFlux.length,phaseWithTrendClasses:withDirection.length,collisionGroups:local,examples:a.filter(x=>x.j%3===0)});
 }
 for(let j=0;j<24;j++){const a=geo(j,35),b=geo(j,-35),c=geo(j+12,-35);ck(Math.abs(a.day+b.day-24)<1e-9,"geometric complementary day");for(const k of ["noon","day","mean"])ck(Math.abs(a[k]-c[k])<1e-9,"half-phase and hemisphere symmetry")}
 return {model:"fixed obliquity, circular-orbit illustrative geometry, no refraction, constant irradiance",terms:24,inverseError,report};
}
console.log(JSON.stringify(main(),null,2));
