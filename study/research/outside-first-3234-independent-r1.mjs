// Alternative route via the independently rotated plates in 3218, not the Python selection code.
import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const read = n=>JSON.parse(readFileSync(new URL('../data/'+n+'-r1.json',import.meta.url),'utf8'))
const {rows}=read('six-independent-3218')
const g='甲乙丙丁戊己庚辛壬癸',z='子丑寅卯辰巳午未申酉戌亥'
const elements='木木火火土土金金水水水土木木土火火土金金土水'
const e=x=>'木火土金水'.indexOf(elements[(g+z).indexOf(x)])
const conflict=(a,b)=>[2,3].includes((e(a)-e(b)+5)%5)
const selected={},counts={}
for(const [key,[up,top]] of Object.entries(rows)){
  const [s,b]=key
  const [a,,c,f]=up
  const under=s+a+b+c
  const day=g.indexOf(s)%2===0
  const on=x=>top[z.indexOf(x)]
  const below=x=>z[top.indexOf(x)]
  let label,w
  if([...up].some((x,i)=>conflict(x,under[i]))) label='直接'
  else if(c===b) label='伏无克'
  else if(on(c)===b){
    label='无依'
    w=('丑'===b?'亥':'巳')+c+a
    assert.ok('丑未'.includes(b))
  }else if(a===c){
    label='八专'
    w=(day?z[(z.indexOf(a)+2)%12]:z[(z.indexOf(f)+10)%12])+a+a
  }else if([...up].some(x=>conflict(x,s))) label='遥'
  else if(new Set(up).size===4){
    label='昴星'
    w=day?on('酉')+c+a:below('酉')+a+c
  }else{
    label='别责'
    const first=day?on(({丙:'戌',戊:'丑'})[s]):({未:'亥',丑:'巳',酉:'丑'})[b]
    w=first+a+a
  }
  counts[label]=(counts[label]||0)+1
  if(w) selected[key]={method:label,up,w,equal:[...up].map((x,i)=>x===w[0]?String(i+1):'').join('')}
}
assert.deepEqual({counts,rows:selected},read('outside-first-3234'))
console.log('All 720 classified and 47 exceptional readings reproduced.')
