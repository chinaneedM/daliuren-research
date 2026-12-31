// Research-only geometric background control. BSC.json, stars.6.json and starnames.cn.json from pinned sources in SESSION-3051.
// Rotation matrices from local Swiss Ephemeris 2.10.03 swi_precess; see session note.
const M=[[1000,0.415641148904,0.747537317,0.607635073755,0.268267733496,-0.607772658111,0.788671629248,-0.092787161137,-0.267955883952,-0.093683927984,0.95886545766],[1500,0.416623795395,0.662462772841,0.684963425678,0.303262559646,-0.685212930154,0.71768007842,-0.124171435479,-0.302698389406,-0.125540473646,0.94478213072],[2000,0.417556875566,0.568006162641,0.752203650212,0.334003993703,-0.752618217048,0.638953344202,-0.159073703988,-0.333068789546,-0.161022646048,0.929051607227],[2500,0.418433948208,0.465564912878,0.808455504874,0.360068060978,-0.809099218895,0.553671718507,-0.196992594047,-0.358619249178,-0.199617947001,0.911890842894],[3000,0.419248851255,0.35663385983,0.852980720723,0.381098648775,-0.853927378112,0.463091832736,-0.237389947901,-0.378972720568,-0.240769276545,0.893537818191],[3500,0.419995738934,0.242783866971,0.88521009356,0.396811144247,-0.886541222691,0.368528748259,-0.279698448646,-0.393828204179,-0.28388316605,0.874248073276],[4000,0.420669117588,0.125640151629,0.904748323913,0.406995113822,-0.906550519676,0.271337995849,-0.323329317081,-0.402964896206,-0.328338487517,0.85429101016],[4500,0.42126388012,0.006860558286,0.911376689472,0.411516053911,-0.913738360117,0.17289774648,-0.367679994713,-0.406245174728,-0.373495514228,0.833946016755],[5000,0.421775338992,-0.111886020972,0.905053642426,0.41031624711,-0.908061300875,0.074591256613,-0.412141745387,-0.403616392339,-0.418705205088,0.813498469001],[5500,0.422199257733,-0.228940910914,0.885913422653,0.403414757878,-0.889647679824,-0.022210302789,-0.456107123638,-0.395111459076,-0.463318583713,0.79323566794],[6000,0.422531880865,-0.342676458982,0.854262767749,0.390906597665,-0.85879420197,-0.116164548947,-0.498977270255,-0.380848215334,-0.50669608367,0.773442768194],[6500,0.422769962168,-0.451516252089,0.810575785914,0.372961082942,-0.815960868539,-0.205974049175,-0.540169003257,-0.361027609903,-0.548216733014,0.754398753002],[7000,0.422910791175,-0.553954613977,0.75548704235,0.349819402684,-0.76176429523,-0.290401867299,-0.579121674592,-0.335930713342,-0.587287054438,0.736372508669],[7500,0.422952217748,-0.648575239698,0.689782899785,0.321791406993,-0.696969446274,-0.368286403409,-0.61530375915,-0.305914611306,-0.623349561826,0.719619048081],[8000,0.422892674605,-0.734068800676,0.614391154928,0.289251628554,-0.622479805266,-0.438555408484,-0.648219134032,-0.271407236289,-0.655890739709,0.704375929212],[8500,0.422731197583,-0.809249327155,0.530369029815,0.252634555658,-0.539326017589,-0.500239024074,-0.677412994742,-0.232901209211,-0.684448399009,0.690859910432],[9000,0.422467443464,-0.873069153925,0.438889611886,0.212429190656,-0.448653075081,-0.552481672747,-0.702477344473,-0.190946774481,-0.708618310416,0.679263880579]];
const R=Math.PI/180, HR=[2061,1713,1790,1852,1903,1948,2004];
function ck(x,m){if(!x)throw Error(m)}

function mod(x,n){return ((x%n)+n)%n}

function sex(s){const a=s.split(":").map(Number);return (s[0]==="-"?-1:1)*(Math.abs(a[0])+a[1]/60+a[2]/3600)}

function parseBSC(raw){const out=[];for(const x of raw){const a=15*sex(x.RA),d=sex(x.DEC),v=Number(x.MAG),u=Number(x["RA PM"]),w=Number(x["DEC PM"]);ck([a,d,v,u,w].every(Number.isFinite),"invalid catalog value");ck(a>=0&&a<360&&Math.abs(d)<=90&&String(x.MAG).trim()!==""&&String(x["RA PM"]).trim()!==""&&String(x["DEC PM"]).trim()!=="","range/empty");out.push({id:x["harvard_ref_#"],a,d,v,u,w})}ck(new Set(out.map(x=>x.id)).size===out.length,"duplicate HR");return out}

function parseD3(raw){return raw.features.map(x=>({id:x.id,a:mod(x.geometry.coordinates[0],360),d:x.geometry.coordinates[1],v:Number(x.properties.mag),u:0,w:0}))}

function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}

function norm(a){return Math.hypot(...a)}

function vector(x,years,pm){const a=x.a*R,d=x.d*R,c=Math.cos(d),q=Math.sin(d),A=Math.cos(a),B=Math.sin(a);const u=[c*A,c*B,q],east=[-B,A,0],north=[-q*A,-q*B,c];const v=u.map((z,i)=>z+(pm?years*R/3600*(x.u*east[i]+x.w*north[i]):0));return v.map(z=>z/norm(v))}

function rotate(v,m){return [dot(v,m.slice(2,5)),dot(v,m.slice(5,8)),dot(v,m.slice(8,11))]}

function horizon(v,lst,p){const e=-Math.sin(lst)*v[0]+Math.cos(lst)*v[1],n=-Math.sin(p)*(Math.cos(lst)*v[0]+Math.sin(lst)*v[1])+Math.cos(p)*v[2],h=Math.cos(p)*(Math.cos(lst)*v[0]+Math.sin(lst)*v[1])+Math.sin(p)*v[2];return [mod(Math.atan2(e,n)/R,360),Math.asin(Math.max(-1,Math.min(1,h)))/R]}

function sky(cat,m,lat=35,sun=-6,pm=true){const p=lat*R,d=-m[1],H=Math.acos((Math.sin(sun*R)-Math.sin(p)*Math.sin(d))/(Math.cos(p)*Math.cos(d))),lst=270*R+H;const years=1-m[0]-2000;return cat.map(x=>{const v=rotate(vector(x,years,pm),m),[az,alt]=horizon(v,lst,p);return {id:x.id,mag:x.v,az,alt,v}})}

function dist(a,b){return Math.abs(mod(a-b+180,360)-180)}

function gate(x,center,mag){return x.mag<=mag&&x.alt>=10&&dist(x.az,center)<=30}

function choose(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return n<k?"0":z.toString()}

function main(bsc,d3,names){
 const b=parseBSC(bsc),d=parseD3(d3),thresholds=[3,4,5,6],dirs=[90,180,270,0];ck(b.length===9096&&d.length===5044,"source sizes");
 for(const m of M){const cols=[m.slice(2,5),m.slice(5,8),m.slice(8,11)];for(let i=0;i<3;i++)for(let j=0;j<3;j++)ck(Math.abs(dot(cols[i],cols[j])-+(i===j))<1e-8,"matrix rotation")}
 const rows=M.map(m=>{const sk=sky(b,m),seven=HR.map(id=>sk.find(x=>x.id===id));ck(seven.every(Boolean),"Orion HR");return {bce:m[0],counts:thresholds.map(l=>dirs.map(c=>sk.filter(x=>gate(x,c,l)).length)),maxSouth:Math.max(...seven.map(x=>dist(x.az,180))),minAlt:Math.min(...seven.map(x=>x.alt)),all7:seven.every(x=>gate(x,180,6))}});
 const m=M.find(m=>m[0]===5000),bp=sky(b,m),bz=sky(b,m,35,-6,false),dz=sky(d,m,35,-6,false);
 const center=bp.find(x=>x.id===1903);const cone=bp.filter(x=>x.alt>=10&&Math.acos(Math.max(-1,Math.min(1,dot(x.v,center.v))))/R<=15);
 const orion=HR.map(id=>{const x=bp.find(x=>x.id===id),raw=b.find(x=>x.id===id);return {id,ra:raw.a,dec:raw.d,mag:x.mag,az:x.az,alt:x.alt}});
 const groups={south:/^(参宿|觜宿)(?:一|二|三|四|五|六|七)$/,east:/^(西上将|西次将|西次相|西上相|右执法|明堂[一二三])$/,west:/^(奎宿|天大将军)(?!增)/};
 const grouped=Object.entries(groups).map(([k,p])=>{const ids=Object.entries(names).filter(([id,v])=>p.test(v.name)).map(([id,v])=>[Number(id),v.name]);const present=ids.map(([id,name])=>{const x=dz.find(x=>x.id===id);return x?{id,name,az:x.az,alt:x.alt,mag:x.mag}:null}).filter(Boolean);return {group:k,names:ids,available:present.length,counts:dirs.map(c=>present.filter(x=>gate(x,c,6)).length),points:present}});
 return {catalog:{bsc:b.length,d3:d.length,bscLE:thresholds.map(l=>b.filter(x=>x.v<=l).length),d3LE:thresholds.map(l=>d.filter(x=>x.v<=l).length)},rows,target:{bscPM:thresholds.map(l=>dirs.map(c=>bp.filter(x=>gate(x,c,l)).length)),bscZeroPM:thresholds.map(l=>dirs.map(c=>bz.filter(x=>gate(x,c,l)).length)),d3ZeroPM:thresholds.map(l=>dirs.map(c=>dz.filter(x=>gate(x,c,l)).length)),cone:thresholds.map(l=>cone.filter(x=>x.mag<=l).length),orion,groups:grouped,combinations:thresholds.map(l=>choose(bp.filter(x=>gate(x,180,l)).length,7))}};
}
const fs=require('node:fs'); const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));console.log(JSON.stringify(main(...process.argv.slice(2,5).map(read)),null,2));
