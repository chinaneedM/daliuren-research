// Research-only conditional model, not a product algorithm.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
function parse(s){let l=s.trim().split("\n"),ks=l.shift().split(",");return l.map(x=>Object.fromEntries(x.split(",").map((v,i)=>[ks[i],v])))}
function replay(a){
 const U=7290,half=3645,A=2662626,B=215278,N=28613495n,M=N*BigInt(A)/BigInt(B)*BigInt(B),T=2008730990n,C=198377.088,mid=C/2,H=182.6218,Q=91.3109,k=119/1811,q=A/(24*U),er=[7060,5920,4717,3451,2122,730,730,2122,3451,4717,5920,7060],acc0=[0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060];
 const mod=(x,y)=>(x%y+y)%y, i=+a.i,m=M+BigInt(i)*BigInt(B),S=+a.solar,L=+a.lunar,c=S+L,mean=+a.mean_remainder,turn0=Number(m*10000n%T)/10000;
 function rate(v){v=mod(v,Number(T)/10000);const b=Math.floor(v/U)+1,f=mod(v,U);const rates=[714,654,573,464,338,196,0,-88,-229,-360,-490,-595,-670,0,703,643,551,431,305,164,0,-120,-256,-388,-512,-611,-687,0];let sign=b<=13?-1:1,n=rates[b-1],den=U,segment="full";
 if(b===7){[n,den,segment]=f<=6478?[60,6478,"initial"]:[-5,812,"final"]}
 if(b===14){[n,den,segment,sign]=f<=5666?[-562,5666,"initial",-1]:[164,1624,"final",1]}
 if(b===21){[n,den,segment]=f<=4854?[38,4854,"initial"]:[-16,2436,"final"]}
 if(b===28){[n,den,segment]=[-409,4043,"initial"]}
 return {b,n,den,sign,segment,multiplier:1+sign*n/den}}
 const rt=rate(turn0+c),raw=mean+c*rt.multiplier,dayShift=Math.floor(raw/U),F=mod(raw,U),f=F-half,E=F+(f>=0?f*(half-f)/U:-F*(half-F)/10935),dayOffset=dayShift*U+E-mean;
 const t=mod(Number((m-N*BigInt(A))%BigInt(A))/U+dayOffset/U,A/U),g=Math.min(23,Math.floor(t/q)),z=t-g*q,j=Math.floor(z),frac=z-j,b=g%12,p=er[b]*k,D=Math.abs(er[b]-er[b%6===5?b-1:b+1])*k,d=D*k,inc=b>=6,ar=p+(inc?-1:1)*(D-d)/2,acc=j*ar+(inc?1:-1)*d*j*(j-1)/2+frac*(ar+(inc?1:-1)*j*d),x=mod(t+(g<12?1:-1)*(acc0[b]+(inc?-1:1)*acc)/10000,2*H),after=x>=H,xh=mod(x,H),w=Math.min(xh,H-xh),inner=x>=Q&&x<H+Q,v=Q-(w+w*(Q-w)/(inner?400:517)),delta=v*(H-v)*1000/348856,sunrise=U/4+(inner?-1:1)*delta*3630/239,halfday=half-sunrise,sunset=U-sunrise,af=Math.abs(E-half),G=(2430-100*w*w/343)*(1-af/halfday),K0=100*xh*(H-xh)/343,Kraw=2*K0*af/half,K=Kraw>=K0?2*K0-Kraw:Kraw;
 const Jmean=Number(m*10000n%1983770880n)/10000,common=mod(Jmean+S,C),signG=inner?-1:1,signK=(after===(E>=half))?1:-1;
 const use=rate(turn0+dayOffset);
 function branch(which){const J=mod(common+(which==="start"?1:-1)*(signG*G+signK*K)+(which==="start"?3100:-3000),C),dist=Math.min(J,Math.abs(J-mid),C-J),yang=J<=mid,limit=yang?3400:4300,within=dist<=limit;const mag=within?(limit-dist)/(yang?340:430):null,duration=within?(583-dist*dist/(100*(yang?198:317)))*use.multiplier:null,first=within?E-duration:null,last=within?E+duration:null;return {J,dist,limit,within,mag,first,last,daylight:within?last>sunrise&&first<sunset:null}}
 const start=branch("start"),middle=branch("middle"),node=Math.min(common,C-common)<=Math.abs(common-mid)?"start":"middle",near=node==="start"?start:middle,commonDay=Math.floor(common/U);
 return {i,solar:S,lunar:L,true_remainder:+a.true_remainder,true_day_shift:+a.shift,turn_day:rt.b,turn_segment:rt.segment,turn_multiplier:rt.multiplier,raw,F,E,dayShift,solar_days:x,sunrise,sunset,common,commonDay,node,G,K,start_J:start.J,start_dist:start.dist,start_limit:start.limit,start_in_limit:start.within,middle_J:middle.J,middle_dist:middle.dist,middle_limit:middle.limit,middle_in_limit:middle.within,nearest_dist:near.dist,nearest_limit:near.limit,nearest_in_limit:near.within,nearest_magnitude:near.mag,nearest_first:near.first,nearest_last:near.last,nearest_daylight:near.daylight,nearest_before_sunset:near.first===null?null:near.first<sunset,branch_disagreement:start.within!==middle.within}
}
const dir=path.dirname(fileURLToPath(import.meta.url));
const rows=parse(fs.readFileSync(path.join(dir,'ji_yuan_2286_replay.csv'),'utf8'));
const gate=parse(fs.readFileSync(path.join(dir,'ji_yuan_2288_seasonal_gate.csv'),'utf8'));
const ids=new Set(gate.filter(x=>x.eligible==='true').map(x=>x.i));
const out=rows.filter(x=>ids.has(x.i)||x.i==='2').map(replay);
const keys=Object.keys(out[0]);
const csv=keys.join(',')+'\n'+out.map(x=>keys.map(k=>x[k]===null?'':String(x[k])).join(',')).join('\n')+'\n';
if(process.argv.includes('--write')) fs.writeFileSync(path.join(dir,'ji_yuan_2289_eclipse_replay.csv'),csv); else if(csv!==fs.readFileSync(path.join(dir,'ji_yuan_2289_eclipse_replay.csv'),'utf8')) throw Error('replay differs');
console.log(out.length, out.filter(x=>x.i!==2&&x.nearest_in_limit).map(x=>x.i));
