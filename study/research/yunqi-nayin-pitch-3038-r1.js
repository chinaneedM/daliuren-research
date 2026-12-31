// Research-only historical label controls. Not a medical, climatic or divination engine.
const G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水";
const Q=["少阴","太阴","少阳","阳明","太阳","厥阴"],qe=[1,2,1,3,4,0],be=[4,2,0,0,2,1,1,2,3,3,2,4],sui={"0":4,"1":2,"3":0,"4":2,"6":1,"7":2,"9":3,"10":2},aff=[6,7,4,5,2,3],ny=[2,1,4,3,0];
function mod(x,n){return ((x%n)+n)%n}

function ck(x,m){if(!x)throw Error(m)}

function tally(rows,fields){const c=new Map();for(const r of rows){const k=fields.map(f=>r[f]).join(",");c.set(k,(c.get(k)||0)+1)}const hist={};for(const v of c.values())hist[v]=(hist[v]||0)+1;return {states:c.size,fibers:hist}}

function main(){
 const rows=[];
 for(let n=0;n<60;n++){
  const g=n%10,b=n%12,y=(g+2)%5,k=b%6,i=mod(aff[k]-g,10);
  ck(i%2===0,"six affiliations odd count");
  rows.push({n,g,b,name:G[g]+B[b],yun:y,qi:k,yin:n%2,ny:ny[i/2],phase:n%4,heaven:y===qe[k],earth:y===qe[(k+3)%6],sui:y===sui[b],wide:y===be[b]});
 }
 const expect=[["heaven",0,"戊子 戊午 戊寅 戊申 丙辰 丙戌"],["heaven",1,"丁巳 丁亥 乙卯 乙酉 己丑 己未"],["earth",0,"甲辰 甲戌 壬寅 壬申 庚子 庚午"],["earth",1,"癸巳 癸亥 辛丑 辛未 癸卯 癸酉"]];
 for(const [field,p,raw] of expect)ck(rows.filter(r=>r[field]&&r.yin===p).map(r=>r.name).sort().join(" ")===raw.split(" ").sort().join(" "),"text list "+field+p);
 ck(rows.filter(r=>r.heaven||r.earth).length===24&&!rows.some(r=>r.heaven&&r.earth),"24 distinct");
 const years=Object.fromEntries(["heaven","earth","sui","wide"].map(f=>[f,rows.filter(r=>r[f]).map(r=>r.name)]));
 const ta=rows.filter(r=>r.heaven&&r.sui).map(r=>r.name);
 ck(years.sui.length===8&&years.wide.length===12&&ta.length===4,"sui controls");
 const keys=[["yun"],["qi"],["yun","qi"],["qi","ny"],["yun","ny"],["yun","qi","yin","ny"],["yun","qi","sui"],["yun","qi","phase"]],stats=keys.map(f=>({fields:f,...tally(rows,f)}));
 ck(stats[2].states===30&&stats[3].states===30&&stats[4].states===25&&stats[5].states===30&&stats[6].states===34&&stats[7].states===60,"quotient sizes");
 const matrix=Array.from({length:5},(_,y)=>Array.from({length:6},(_,k)=>{const a=rows.filter(r=>r.yun===y&&r.qi===k);ck(a.length===2&&a[0].ny===a[1].ny&&a[0].yin===a[1].yin,"same quotient");return E[a[0].ny]}));
 for(let k=0;k<6;k++)ck(new Set(matrix.map(r=>r[k])).size===5,"nayin per qi is bijective");
 for(const r of rows){const n30=mod(6*(r.yun-2)+25*r.qi,30);ck(n30===r.n%30,"CRT");ck(mod(r.phase-n30,4)%2===0,"compatibility");ck(n30+30*(mod(r.phase-n30,4)/2)===r.n,"recover 60")}
 const phases=Array.from({length:4},(_,n)=>Array.from({length:7},(_,k)=>100*mod(2*n+7*k,8)/8));ck(24*487===1461*8,"exact mean year");
 const months="黄钟 大吕 太蔟 夹钟 姑洗 仲吕 蕤宾 林钟 夷则 南吕 无射 应钟".split(" "),gen="黄钟 林钟 太蔟 南吕 姑洗 应钟 蕤宾 大吕 夷则 夹钟 无射 仲吕".split(" "),seq=gen.map(x=>months.indexOf(x));
 ck(seq.every((x,i)=>x===7*i%12),"pitch label step");ck(seq.every((x,i)=>seq[(i+6)%12]===mod(x+6,12)),"opposite");
 const tones=[2,1,3,4,0],dif=tones.map((x,i)=>mod(tones[(i+1)%5]-x,5));ck(dif.join(",")==="4,2,1,1,2","not uniform elemental shift");
 const cents=1200*Math.log2(531441/524288);ck(cents>23&&cents<24,"nonclosure");
 return {stats,years,ta,matrix,phases,seq,tonePhaseSteps:dif,cents,examples:rows.filter(r=>["戊子","戊午"].includes(r.name))};
}
console.log(JSON.stringify(main(),null,2));
