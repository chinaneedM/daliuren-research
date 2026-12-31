// Research-only index of provisional context-bound labels; no image or glyph-shape inference.
function assert(x,m){if(!x)throw Error(m)}

function audit(d){
 const a=d.find(x=>x.name==="h14294.jpg");assert(a&&a.line.length===4,"anchor");
 const directions=["東","南","西","北"], candidate=[];
 for(let i=0;i<4;i++){assert(a.line[i].length===a.box[i].length,"anchor alignment");candidate.push({direction:directions[i],label:a.line[i][0],firstBox:a.box[i][0],groupSize:a.line[i].length,classification:i===3?"MISSING_OR_UNLABELED_DO_NOT_IMPUTE":"PROVISIONAL_CONTEXT_ALIGNMENT"});}
 const total={images:d.length,uniqueNames:new Set(d.map(v=>v.name)).size,groups:0,positions:0,labeled:0,unlabeled:0,shapeMismatch:0};
 const out=candidate.filter(x=>x.label).map(c=>({...c,instances:0,imageNames:0,otherNames:0,examples:[]}));
 const map=new Map(out.map(x=>[x.label,{summary:x,names:new Set()}]));
 for(const v of d){if(v.line.length!==v.box.length){total.shapeMismatch++;continue;}total.groups+=v.line.length;
  for(let j=0;j<v.line.length;j++){const line=v.line[j],boxes=v.box[j];if(line.length!==boxes.length){total.shapeMismatch++;continue;}for(let k=0;k<line.length;k++){total.positions++;if(typeof line[k]==="string"&&line[k])total.labeled++;else total.unlabeled++;const x=map.get(line[k]);if(!x)continue;x.summary.instances++;x.names.add(v.name);if(v.name!=="h14294.jpg"&&x.summary.examples.length<5&&!x.summary.examples.some(e=>e.name===v.name))x.summary.examples.push({name:v.name,group:j+1,position:k+1,box:boxes[k]});}}}
 for(const x of map.values()){x.summary.imageNames=x.names.size;x.summary.otherNames=x.names.size-Number(x.names.has("h14294.jpg"));}
 const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥";const slots=[];
 for(let i=0;i<60;i++){const col=Math.floor(i/10)+1,pair=i%10+1;for(let k=0;k<2;k++)slots.push({id:`H37986-C${col}-R${2*(pair-1)+k+1}`,cycle:i+1,columnFromRight:col,positionFromTop:2*(pair-1)+k+1,role:k===0?"stem":"branch",expected:k===0?stems[i%10]:branches[i%12],shapeStatus:"UNANNOTATED",imageBBox:null});}
 assert(new Set(slots.map(x=>x.id)).size===120,"unique positions");assert(total.positions===total.labeled+total.unlabeled,"counts");
 return {source:{artifact:"H14294",notes:"Context-aligned candidate labels from three right-to-left inscription groups; not final modern-character mapping or independent object count. Fourth group null must not be filled."},total,anchor:{name:a.name,dimensions:[a.width,a.height],groups:candidate},candidateCounts:out,slots37986:slots};
}
console.log(JSON.stringify(audit(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))),null,2));
