// Research-only: exact membership comparison, not glyph match. Node.js, argv[2]=twelve-sector-3053-r1.json.
function mod(a,n){return ((a%n)+n)%n}

function ck(p,m){if(!p)throw Error(m)}

function score(target,other,k,s,shift){let I=0,U=0,macro=0,nonempty=0;for(let i=0;i<12;i++){let a=new Set(target.rows[i]["ids"+k]),b=new Set(other.rows[mod(s*i+shift,12)]["ids"+k]);let u=new Set([...a,...b]).size,n=[...a].filter(v=>b.has(v)).length;I+=n;U+=u;if(u){macro+=n/u;nonempty++}}return {s,shift,I,U,micro:I/U,macro:macro/nonempty,nonempty}}

function main(D){let t=D.epochs.find(x=>x.name==="age4600");let rows=[];for(let o of D.epochs){for(let k of [3,4,5]){let a=[1,-1].flatMap(s=>Array.from({length:12},(_,shift)=>score(t,o,k,s,shift)));ck(a.length===24,"phase count");let exact=a[0],bestR=a.slice(0,12).reduce((x,y)=>y.micro>x.micro?y:x),bestAll=a.reduce((x,y)=>y.micro>x.micro?y:x);rows.push({epoch:o.name,k,exact,bestR,bestAll,all:a});}}let stem="甲乙丙丁戊己庚辛壬癸",branch="子丑寅卯辰巳午未申酉戌亥";let trans=["甲子 乙丑 丙寅 丁卯 戊辰 己子 庚午 辛未 壬申 癸酉","甲戌 乙亥 丙子 丁丑 戊寅 己卯 庚辰 辛子 壬午 癸未","甲申 乙酉 丙戌 丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸子","甲午 乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅 癸卯","甲辰 乙子 丙午 丁未 戊申 己酉 庚戌 辛亥 壬子 癸丑","甲寅 乙卯 丙辰 丁子 戊午 己未 庚申 辛酉 壬戌 癸亥"].flatMap(x=>x.split(" "));let table=trans.map((x,i)=>({slot:i+1,x,expected:stem[i%10]+branch[i%12],normalized:x!==stem[i%10]+branch[i%12]?stem[i%10]+branch[i%12]:x}));let diff=table.filter(x=>x.x!==x.expected);ck(diff.length===5&&diff.every(x=>x.x[1]==="子"&&x.expected[1]==="巳"),"source annotation");return {rows,table,diff}}
console.log(JSON.stringify(main(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))),null,2));
