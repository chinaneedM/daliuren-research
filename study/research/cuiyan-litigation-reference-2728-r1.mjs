// Historical formal replay; no prediction, decision or new transmission selection.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
function parseTable(blobs){
  const table={};
  for(const content of blobs) for(const line of content.split(/\r?\n/)){
    const m=line.trim().match(/^([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])\s+(.+)$/);
    if(!m)continue;
    const v=m[2].split(/\s+/);
    if(v.length!==12||!v.every(x=>/^[A-Z][子丑寅卯辰巳午未申酉戌亥]{3}$/.test(x)))continue;
    const t=v.map(x=>x.slice(1));
    if(table[m[1]]&&JSON.stringify(table[m[1]])!==JSON.stringify(t))throw Error("conflicting duplicate "+m[1]);
    table[m[1]]=t;
  }
  return table;
}
function analyze(table){
 const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",L="寅辰巳未巳未申戌亥丑",N=["丑子亥亥丑子丑午巳巳","未申酉酉未申未寅卯卯"],GN="贵蛇朱合勾龙空虎常玄阴后",GE="土火火木土木土金土水金水",E={};
 for(const [el,chars] of [["木","甲乙寅卯"],["火","丙丁巳午"],["土","戊己辰戌丑未"],["金","庚辛申酉"],["水","壬癸亥子"]])for(const x of chars)E[x]=el;
 const K={木:"土",火:"金",土:"水",金:"木",水:"火"},G={木:"火",火:"土",土:"金",金:"水",水:"木"};
 const days=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]);if(Object.keys(table).length!==60||days.some(x=>!table[x]||table[x].length!==12))throw Error("coverage");
 const shift=(x,d)=>B[(B.indexOf(x)+d+24)%12],ke=(a,b)=>K[E[a]]===E[b],gen=(a,b)=>G[E[a]]===E[b];
 const rel=(a,b)=>ke(a,b)?"A":ke(b,a)?"B":"N";
 const inc=(o,k,v=true)=>{o[k]=(o[k]??0)+Number(v)};
 const mat=(o,a,b)=>{o[a]??={A:0,B:0,N:0};o[a][b]++};
 function profile(day,d,phase){
   const stem=day[0],branch=day[1],i=S.indexOf(stem),plate={},inv={};
   for(let j=0;j<12;j++){const x=B[j],y=B[(j+d)%12];plate[x]=y;inv[y]=x}
   const a=plate[L[i]],c=plate[branch],u=a+plate[a]+c+plate[c],t=table[day][B.indexOf(a)],n=N[phase][i],earth=inv[n],direction="亥子丑寅卯辰".includes(earth)?1:-1,lab={},by={};
   for(let j=0;j<12;j++){let y=plate[shift(earth,j*direction)];lab[y]=GN[j];by[GN[j]]=y}
   const head=shift(branch,-i),dun=x=>(B.indexOf(x)-B.indexOf(head)+12)%12;
   return {day,stem,branch,d,phase,a,c,u,t,n,earth,direction,lab,by,inv,dun,head};
 }
 const role={body:{},upper:{},firstLast:{},cross:{},bodyVsTrans:{},upperVsTrans:{}},rescue={},prison={},generals={},combat={},blade=[],examples=[];
 for(const day of days){
   const stem=day[0],i=S.indexOf(stem),bladeBranch=shift("寅卯巳午巳午申酉亥子"[i],1),placements=[];
   for(let d=0;d<12;d++){
     const z=profile(day,d,0),{a,c,t,u,branch}=z,body=rel(stem,branch),upper=rel(a,c),trans=rel(t[0],t[2]);
     inc(role.body,body);inc(role.upper,upper);inc(role.firstLast,trans);inc(role.cross,`${+ke(a,branch)}${+ke(c,stem)}`);mat(role.bodyVsTrans,body,trans);mat(role.upperVsTrans,upper,trans);
     if(body!=="N"&&trans!=="N"&&body!==trans&&examples.length<8)examples.push({day,d,a,c,t,body,upper,trans});
     if(z.dun(bladeBranch)===3&&[a,c].includes(bladeBranch))placements.push(d);
     const ghost=ke(t[0],stem),child=x=>gen(stem,x),parent=x=>gen(x,stem),four=[a,c,t[0],t[2]],seven=[...u,...t];
     inc(rescue,"firstGhost",ghost);inc(rescue,"lastGeneratesFirstGhost",ghost&&gen(t[2],t[0]));inc(rescue,"lastOvercomesFirstGhost",ghost&&ke(t[2],t[0]));
     for(const [k,scope] of [["four",four],["seven",seven],["three",Array.from(t)]]){
       const c=scope.some(child),p=scope.some(parent);
       inc(rescue,k+"Child",ghost&&c);inc(rescue,k+"Parent",ghost&&p);inc(rescue,k+"Both",ghost&&c&&p);
     }
     inc(rescue,"all3IndividualGhost",[...t].every(x=>ke(x,stem)));
     const tri=["申子辰","巳酉丑","寅午戌","亥卯未"].find(x=>new Set(t).size===3&&[...t].every(y=>x.includes(y)));
     inc(rescue,"threeDistinctTrineGhost",!!tri&&ke([...tri].find(y=>"子酉午卯".includes(y)),stem));
     for(let phase=0;phase<2;phase++){
       const q=profile(day,d,phase),n=q.n,earth=q.earth,first=t[0],bird=q.by["朱"],hook=q.by["勾"],tiger=q.by["虎"];
       const inPrison="辰戌".includes(earth);
       inc(prison,"earth",inPrison);inc(prison,"heavenLabel","辰戌".includes(n));inc(prison,"earthFirst",inPrison&&n===first);inc(prison,"earthStem",inPrison&&n===a);inc(prison,"earthBranch",inPrison&&n===c);inc(prison,"earthVisible4",inPrison&&four.includes(n));inc(prison,"earthVisible7",inPrison&&seven.includes(n));inc(prison,"earthBothUppers",inPrison&&n===a&&n===c);
       inc(prison,"hookSitsChenXu","辰戌".includes(q.inv[hook]));inc(prison,"hookSitsAndStem","辰戌".includes(q.inv[hook])&&hook===a);
       inc(prison,"birdSitsChen",q.inv[bird]==="辰");inc(prison,"birdSitsChenGhost",q.inv[bird]==="辰"&&ke(bird,stem));inc(prison,"birdSitsChenGhostFirst",q.inv[bird]==="辰"&&ke(bird,stem)&&bird===first);
       for(const [name,fn] of [["ke",x=>ke(x,stem)],["gen",x=>gen(x,stem)],["dayKe",x=>ke(stem,x)]]){
         let b=fn(bird),h=fn(hook);inc(generals,name+"Bird",b);inc(generals,name+"Hook",h);inc(generals,name+"Any",b||h);inc(generals,name+"Both",b&&h);
       }
       inc(generals,"hookTigerBothGhost",ke(hook,stem)&&ke(tiger,stem));inc(generals,"hookTigerBothGhostInTrans",ke(hook,stem)&&ke(tiger,stem)&&t.includes(hook)&&t.includes(tiger));
       inc(generals,"hookWoodDun",q.dun(hook)<=1);inc(generals,"tigerRenDun",q.dun(tiger)===8);inc(generals,"hookWoodTigerRen",q.dun(hook)<=1&&q.dun(tiger)===8);
       let F=E[q.inv[first]],X=E[first],J=GE[GN.indexOf(q.lab[first])],I=K[X]===J,O=K[J]===X,strictI=K[F]===X&&I,strictO=K[X]===F&&O;
       inc(combat,"I",I);inc(combat,"O",O);inc(combat,"strictI",strictI);inc(combat,"strictO",strictO);inc(combat,"I_not_strict",I&&!strictI);inc(combat,"firstI_dayGhost",I&&ghost);inc(combat,"strictI_dayGhost",strictI&&ghost);
     }
   }
   if(placements.length)blade.push({day,blade:bladeBranch,placements});
 }
 const specs=[["戊辰",11,0],["丙戌",1,0],["癸巳",11,1],["乙丑",8,0],["辛未",4,1],["戊辰",9,0],["甲戌",9,1],["丙子",6,1],["癸丑",0,0],["戊申",0,0],["乙酉",8,1],["丁卯",9,0],["乙酉",4,0],["甲子",2,0],["壬戌",3,1],["癸卯",2,1],["己丑",1,0],["丙寅",8,1],["癸未",9,0],["癸未",9,1],["壬辰",3,0],["甲子",3,0],["乙丑",4,1],["丙戌",10,0],["乙亥",3,0],["丙子",11,0],["乙丑",0,0],["乙丑",0,1]];
 const cases=specs.map(([day,d,phase])=>{let z=profile(day,d,phase);return {day,d,phase,u:z.u,t:z.t,transGenerals:[...z.t].map(x=>z.lab[x]).join(""),noble:z.n,nobleEarth:z.earth,bird:z.by["朱"],hook:z.by["勾"],tiger:z.by["虎"],dragon:z.by["龙"],upperGenerals:z.lab[z.a]+z.lab[z.c]}});
 const stemGroups={};
 for(const [st,d] of [["甲",2],["甲",3],["乙",2],["己",2],["庚",10]])stemGroups[st+"/"+d]=days.filter(day=>day[0]===st).map(day=>[day,profile(day,d,0).t]);
 return {keys:720,profiles:1440,role,rescue,prison,generals,combat,blade,examples,cases,stemGroups};
}
function pinned(p){const b=fs.readFileSync(path.join(ROOT,p.path));const sha=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');if(sha!==p.sha)throw Error('pin '+p.path);return b.toString('utf8')}
const data=JSON.parse(fs.readFileSync(path.join(ROOT,'study/data/cuiyan-litigation-reference-2728-r1.json'),'utf8'));
const prior=JSON.parse(pinned(data.prior_table_pin));
const actual=analyze(parseTable(prior.tanyuan_pins.map(pinned)));
if(JSON.stringify(actual)!==JSON.stringify(data.results))throw Error('replay mismatch');
console.log('PASS: 720 fixed keys, 1440 profiles, '+actual.cases.length+' directed checks');
