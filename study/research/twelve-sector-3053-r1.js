// B03 fixed-epoch pilot, not glyph matching. Node.js. Pass pinned BSC.json file as argv[2].
const M=[["age3500",-1474,0.416575785638,0.666950470524,0.681328450275,0.301610034173,-0.681571190821,0.721422806343,-0.122514678021,-0.301061092986,-0.123857488003,0.945527123332],["age4500",-2474,0.418391521103,0.470853877964,0.805915958145,0.358881727055,-0.806546536059,0.558072345865,-0.195033181668,-0.35746232078,-0.197622683891,0.912779252631],["age4600",-2574,0.418560293585,0.449601346262,0.815897709871,0.363551312014,-0.816581946047,0.540390935924,-0.202907766638,-0.36201181587,-0.205641832804,0.909207832],["4600BP1950",-2650,0.418686875349,0.433281174764,0.82316745633,0.366964252257,-0.823894482697,0.526815838357,-0.208956822903,-0.365329036592,-0.211802765079,0.906462510933],["age4700",-2674,0.418726542337,0.428098241817,0.825405999239,0.368017434062,-0.826146904377,0.522505176168,-0.21087824275,-0.366351180892,-0.213759858948,0.905590158384],["age5000",-2974,0.419209674244,0.362210551496,0.851042453175,0.380171355152,-0.851972081641,0.467726553229,-0.235319874872,-0.378083441173,-0.238660039174,0.894479903191],["age6500",-4474,0.421236083267,0.012812620135,0.911353238115,0.411425706711,-0.9136848487,0.177828059678,-0.365454755678,-0.406221410098,-0.371231001626,0.834968088857],["age9000",-6974,0.422906094985,-0.549006999262,0.758500723622,0.351095381664,-0.764732770632,-0.286326563074,-0.577235557463,-0.337305654093,-0.585400505246,0.737245647104]];
const R=Math.PI/180,Z='子丑寅卯辰巳午未申酉戌亥';
function mod(x,n){return ((x%n)+n)%n}

function ck(x,m){if(!x)throw Error(m)}

function sex(s){let x=s.split(":").map(Number);return(s[0]==="-"?-1:1)*(Math.abs(x[0])+x[1]/60+x[2]/3600)}

function parse(raw){let v=raw.map(x=>({id:x["harvard_ref_#"],ra:15*sex(x.RA),dec:sex(x.DEC),mag:Number(x.MAG),pmra:Number(x["RA PM"]),pmdec:Number(x["DEC PM"])}));ck(v.length===9096&&new Set(v.map(x=>x.id)).size===v.length,"catalog");return v}

function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}

function vec(x,year,pm){let a=x.ra*R,d=x.dec*R,c=Math.cos(d),q=Math.sin(d),A=Math.cos(a),B=Math.sin(a);let u=[c*A,c*B,q],e=[-B,A,0],n=[-q*A,-q*B,c],v=u.map((z,i)=>z+(pm?(year-2000)*R/3600*(x.pmra*e[i]+x.pmdec*n[i]):0));let l=Math.hypot(...v);return v.map(z=>z/l)}

function rot(v,m){return [0,1,2].map(i=>dot(v,m.slice(3+3*i,6+3*i)))}

function eq(l,e){return [Math.cos(l),Math.sin(l)*Math.cos(e),Math.sin(l)*Math.sin(e)]}

function horizon(v,lst,lat){let c=Math.cos(lst),s=Math.sin(lst),p=lat*R,e=-s*v[0]+c*v[1],n=-Math.sin(p)*(c*v[0]+s*v[1])+Math.cos(p)*v[2],u=Math.cos(p)*(c*v[0]+s*v[1])+Math.sin(p)*v[2];return [mod(Math.atan2(e,n)/R,360),Math.asin(Math.max(-1,Math.min(1,u)))/R]}

function sector(m,cat,pm=true,lat=35,band=10){
 let e=m[2], c=Math.cos(e),s=Math.sin(e);
 let rows=Array.from({length:12},(_,i)=>{let L=i*30*R,u=eq(L,e),lst=Math.atan2(u[1],u[0])+Math.PI,opp=u.map(x=>-x),h=horizon(opp,lst,lat);ck(Math.abs(h[0]-180)<1e-8,"south opposition");return {i,branch:Z[i],monthBuild:Z[(i+3)%12],general:Z[mod(10-i,12)],alt:h[1],lst,ids:[]}})
 for(let x of cat){if(x.mag>6)continue;let v=rot(vec(x,m[1],pm),m),Y=c*v[1]+s*v[2],zz=-s*v[1]+c*v[2],l=mod(Math.atan2(Y,v[0])/R,360),b=Math.asin(Math.max(-1,Math.min(1,zz)))/R;if(Math.abs(b)>band)continue;let i=Math.floor(mod(l-180+15,360)/30),a=horizon(v,rows[i].lst,lat)[1];if(a>=10)rows[i].ids.push([x.id,x.mag]);}
 return rows.map(({i,branch,monthBuild,general,alt,ids})=>({i,branch,monthBuild,general,alt,counts:[3,4,5,6].map(k=>ids.filter(x=>x[1]<=k).length),ids3:ids.filter(x=>x[1]<=3).map(x=>x[0]),ids4:ids.filter(x=>x[1]<=4).map(x=>x[0]),ids5:ids.filter(x=>x[1]<=5).map(x=>x[0])}))
}

function jaccard(a,b){let A=new Set(a),B=new Set(b),I=[...A].filter(x=>B.has(x)).length,U=new Set([...A,...B]).size;return U?I/U:1}

function localArc(theta,w=15){return theta-Math.asin(Math.sin(theta*R)*Math.cos(w*R))/R}

function main(raw){
 let cat=parse(raw);
 for(let m of M)for(let i=0;i<3;i++)for(let j=0;j<3;j++)ck(Math.abs(dot(m.slice(3+i*3,6+i*3),m.slice(3+j*3,6+j*3))-(i===j))<1e-8,"rotation");
 let epochs=M.map(m=>({name:m[0],year:m[1],rows:sector(m,cat)})),target=epochs.find(x=>x.name==="age4600");
 let comparison=epochs.map(x=>({name:x.name,sum:[0,1,2,3].map(k=>x.rows.reduce((s,r)=>s+r.counts[k],0)),meanJaccard:[3,4,5].map(k=>x.rows.reduce((s,r,i)=>s+jaccard(r["ids"+k],target.rows[i]["ids"+k]),0)/12),allBrightMin:Math.min(...x.rows.map(r=>r.counts[0])),allBrightMax:Math.max(...x.rows.map(r=>r.counts[0]))}));
 let settings=[];let m=M.find(x=>x[0]==="age4600");
 for(let lat of [25,35,45])for(let band of [5,10,15])for(let pm of [true,false]){let rows=sector(m,cat,pm,lat,band);settings.push({lat,band,pm,sum:[0,1,2,3].map(k=>rows.reduce((s,r)=>s+r.counts[k],0))})}
 ck(target.rows.every(x=>x.branch!==x.monthBuild),"month phase");ck(target.rows.filter(x=>x.branch===x.general).length===2,"general phase");
 let arcs=[46.94,72.64,33.45,81.55].map(theta=>({theta,drop15:localArc(theta),drop30:localArc(theta,30)}));
 return {model:"mean sky; Julian epoch; fixed opposition sectors 30deg and ecliptic latitude +-10deg; >=10deg altitude; 35N; geometric only; no glyph scoring",epochs,comparison,settings,arcs}
}
console.log(JSON.stringify(main(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))),null,2));
