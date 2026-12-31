// Research-only OBIMD task-label audit. No shape or date identification.
const rows=[["東","0kg5dhdk4s",18508,"direction"],["南","qmsdu51da8",12070,"direction"],["西","9ypw4dceci",16091,"direction"],["北","um3hp76w21",5835,"direction"],["甲","a1lmo1xxj5",19236,"stem"],["乙","jbgbxt897u",430,"stem"],["丙","lp8x647qo2",14678,"stem"],["丁","l7cyvm7kbt",13881,"stem"],["戊","u7v6rlhp81",16490,"stem"],["己","mdwfmpr3c8",18289,"stem"],["庚","7sys4laq6v",18809,"stem"],["辛","m2w1k92a5a",17707,"stem"],["壬","oesivb520y",19101,"stem"],["癸","h32m5ulkit",17396,"stem"],["子","r79attbhro",8113,"branch"],["丑","0u6c7rk2ux",9494,"branch"],["寅","u3lh7tekno",16932,"branch"],["卯","ay8mkydpb2",19292,"branch"],["辰","4lgdy5a4ta",17928,"branch"],["巳","d7mczw6osp",8100,"branch"],["午","89m3dkhxyy",17997,"branch"],["未","pa13rewdd9",1831,"branch"],["申","rzfokwkc7a",406,"branch"],["酉","4r0g6bx5rc",12154,"branch"],["戌","7gvythc7mi",16702,"branch"],["亥","q71z8tnnc6",8283,"branch"],["巳（另类）","j5cl5jcqdz",8107,"alternate"]];
function audit(d,rows){
 const map=new Map(rows.map(([char,uid,line,type])=>[uid,{char,uid,sourceLine:line,type,instances:0,images:0,firstInGroup:0,names:new Set(),examples:[]}]));
 const stems=rows.filter(x=>x[3]==="stem").map(x=>x[1]),branches=rows.filter(x=>x[3]==="branch").map(x=>x[1]);
 const chars="甲乙丙丁戊己庚辛壬癸",zs="子丑寅卯辰巳午未申酉戌亥";
 let legal=0,illegal=0,ambiguous=0,alternate=0,firstLegal=0,firstIllegal=0;
 const pairs=Object.fromEntries(Array.from({length:60},(_,i)=>[chars[i%10]+zs[i%12],0]));
 const pairNames=new Set(),allNames=new Set(),bad=[];
 let total=0;
 for(const v of d){for(let g=0;g<v.line.length;g++){const l=v.line[g],b=v.box[g];if(l.length!==b.length)throw Error("shape mismatch");for(let k=0;k<l.length;k++){total++;const x=map.get(l[k]);if(x){x.instances++;x.names.add(v.name);allNames.add(v.name);if(k===0)x.firstInGroup++;if(x.examples.length<6&&!x.examples.some(e=>e.name===v.name))x.examples.push({name:v.name,group:g+1,slot:k+1,box:b[k]});}
 if(k+1>=l.length)continue;const i=stems.indexOf(l[k]),j=branches.indexOf(l[k+1]);if(i<0)continue;
 if(l[k+1]==="j5cl5jcqdz"){alternate++;continue;}
 if(j<0)continue;
 if(j===5)ambiguous++;
 if(i%2===j%2){legal++;if(k===0)firstLegal++;pairs[chars[i]+zs[j]]++;pairNames.add(v.name);}
 else {illegal++;if(k===0)firstIllegal++;if(bad.length<10)bad.push({name:v.name,group:g+1,slot:k+1,pair:chars[i]+zs[j]});}
 }}}
 const summary=[...map.values()].map(({names,...x})=>({...x,images:names.size}));
 if(total!==115295)throw Error("source changed");
 return {sourceImages:d.length,totalPositions:total,allTargetImageNames:allNames.size,summary,adjacentPairControl:{legal,illegal,ambiguousSi:ambiguous,alternateSi:alternate,firstLegal,firstIllegal,legalPairImageNames:pairNames.size,coveredPairs:Object.values(pairs).filter(n=>n>0).length,pairs,illegalExamples:bad}};
}
console.log(JSON.stringify(audit(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')),rows),null,2));
