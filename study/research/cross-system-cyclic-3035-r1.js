// Research-only fixed finite-domain controls. No production astrology or face-based inference.
function mod(x,n){return ((x%n)+n)%n}

function assert(x,m){if(!x)throw Error(m)}

function eq(x,y){return JSON.stringify(x)===JSON.stringify(y)}

function monthControls(){
 const old=Array(12).fill(0),modern=Array(12).fill(0),pairs=new Map(),rel=Array(12).fill(0);
 let oldVsModern=0,buildVsModern=0,opposite=0,same=0;
 for(let m=1;m<=12;m++)for(let h=0;h<12;h++){
  const j=mod(-m,12),b=mod(m+1,12),H=x=>mod(x+j-h,12),L=mod(4-m-h,12),N=mod(m+1-h,12),B=mod(m+1+h,12);
  assert(mod(b+j,12)===1,"nominal month pairing");
  for(let x=0;x<12;x++){old[x]+=+(L===H(x));modern[x]+=+(N===H(x))}
  oldVsModern+=+(L===N);buildVsModern+=+(N===mod(b-h,12));
  const k=N+","+B;pairs.set(k,(pairs.get(k)||0)+1);rel[mod(B-N,12)]++;
  assert(mod(B-N,12)===mod(2*h,12),"ming shen difference");
  same+=+(N===B);opposite+=+(mod(B-N,12)===6);
 }
 assert(eq(old,[0,0,0,0,144,0,0,0,0,0,0,0]),"old anchor");
 assert(modern.every((n,x)=>n===(x%2?24:0)),"modern controls");
 assert(oldVsModern===0&&buildVsModern===144,"old/new");
 assert(pairs.size===72&&[...pairs.values()].every(n=>n===2),"ming shen image");
 for(let a=0;a<12;a++)for(let b=0;b<12;b++)assert(pairs.has(a+","+b)===(mod(a-b,2)===0),"pair parity");
 assert(same===24&&opposite===24,"same opposite");
 return {nominalInputs:144,oldAnchorMatches:old,modernAnchorMatches:modern,oldVsModern,buildVsModern,mingShenImage:pairs.size,preimageSize:2,same,opposite,relativeCounts:rel};
}

function meihuaControls(){
 const all=new Map();
 const F=(a,h)=>[mod(a,8),mod(a+h,8),mod(a+h,6)];
 for(let y=1;y<=12;y++)for(let m=1;m<=12;m++)for(let d=1;d<=30;d++)for(let h=1;h<=12;h++){const key=F(y+m+d,h).join(",");all.set(key,(all.get(key)||0)+1)}
 for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<6;c++)assert(all.has([a,b,c].join(","))===(b%2===c%2),"parity iff");
 let wrapChecks=0;
 for(let a=0;a<24;a++)for(let h=1;h<=12;h++){
  const p=F(a,h),q=F(a,h%12+1);
  assert(mod(q[1]-p[1],8)===(h===12?5:1)&&mod(q[2]-p[2],6)===1,"hour wrap");
  assert(eq(F(a,h),F(a+24,h)),"24 offset");
  wrapChecks++;
 }
 assert(all.size===192,"image");assert([...all.values()].reduce((s,n)=>s+n,0)===51840,"input count");
 const refinement=new Set();
 for(let t=0;t<24;t++)refinement.add([mod(t,12),mod(t,8),mod(t,6)].join(","));
 assert(refinement.size===24,"common arithmetic refinement");
 return {inputs:51840,outputs:all.size,cartesianCandidates:384,excluded:192,min:Math.min(...all.values()),max:Math.max(...all.values()),wrapChecks,refinementSize:refinement.size};
}
const FACE=["命","財帛","兄弟","田宅","子女","僕役","配偶","疾厄","遷移","官祿","福德","相貌"];
const ZIWEI=["命","兄弟","配偶","子女","財帛","疾厄","遷移","僕役","官祿","田宅","福德","父母"];
function palaceControls(){
 const matches=[];
 for(const s of [1,-1])for(let k=0;k<12;k++){
  const labels=FACE.filter((v,i)=>v===ZIWEI[mod(k+s*i,12)]);
  matches.push({s,k,n:labels.length,labels});
 }
 const overlap=FACE.filter(x=>ZIWEI.includes(x)).length,best=Math.max(...matches.map(x=>x.n)),winners=matches.filter(x=>x.n===best);
 assert(overlap===11&&matches[0].n===2&&best===4,"palace controls");
 assert(winners.length===1&&winners[0].s===-1&&winners[0].k===0,"best reflection");
 return {overlap,rawFace:FACE,rawZiwei:ZIWEI,plain:matches[0],best,winners,comparisons:matches};
}

function main(){return {month:monthControls(),meihua:meihuaControls(),palaces:palaceControls()}}
console.log(JSON.stringify(main(),null,2));
