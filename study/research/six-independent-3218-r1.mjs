// Independent replay of the recorded readings. No generated Python tables as inputs.
import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const read = stem => JSON.parse(readFileSync(new URL('../data/'+stem+'-r1.json',import.meta.url),'utf8'))
const z='子丑寅卯辰巳午未申酉戌亥', stems='甲乙丙丁戊己庚辛壬癸'
const names='KTDFSY', seats='寅辰巳未巳未申戌亥丑'
const noble=['丑子亥亥丑子丑午巳巳','未申酉酉未申未寅卯卯']
const ring='贵蛇朱六勾青空白常玄阴后'
const tab=Object.fromEntries([...names].map(n=>[n,new Map()]))
function put(n,key,w){
  assert(!tab[n].has(key),key)
  assert.equal(w.length,3)
  tab[n].set(key,w)
}
for(const [key,w] of [...read('cuiyan-figure-2850').cells,...read('cuiyan-full-2851').cells]) put('F',key,w)
for(const [n,file] of [['S','tanyuan-editions-2846'],['Y','tanyuan-transmissions-2845']])
  for(const {key,seq} of read(file).cells) put(n,key,seq)
for(const [key,,,,[w],[v]] of read('tanyuan-full-table-2847').rows){
  put('S',key,w)
  put('Y',key,v)
}
const charts=read('daquan-charts-2852').plates
// Ask which columns claim this particular day. Only allow an exact numbered remainder.
function lookup(n,g,b,x){
  const items=charts[n][g+x][1]
  const rows=items.map(s=>[s.slice(0,-3),s.slice(-3)])
  if(items.length===1 && !rows[0][0]) return rows[0][1]
  const specific=rows.filter(([name])=>name && [...name].every(c=>z.includes(c)))
  const hit=specific.filter(([name])=>name.includes(b))
  if(hit.length) return hit.length===1 ? hit[0][1] : '□□□'
  const rest=rows.filter(a=>!specific.includes(a))
  const count=[...z].filter((c,i)=>i%2===z.indexOf(b)%2 && !specific.some(([a])=>a.includes(c))).length
  return rest.length===1 && rest[0][0]==='一二三四五六'[count-1]+g ? rest[0][1] : '□□□'
}
function generate(){
  const rows={}
  const valid=w=>[...w].every(c=>z.includes(c))
  const hist={}
  for(let day=0; day<60; day++){
    const s=day%10, g=stems[s], b=z[day%12], h=seats[s]
    const occupied=Array.from({length:10},(_,j)=>z[(day-s+j)%12])
    let top=z
    for(let j=1;j<=12;j++){
      const key=g+b+j
      const over=c=>top[z.indexOf(c)]
      const under=c=>z[top.indexOf(c)]
      const x=over(h), y=over(b)
      const up=x+over(x)+y+over(y)
      const mask=[...z].map(c=>Number(!occupied.includes(c))+2*Number(!occupied.includes(under(c)))).join('')
      const generals=noble.map(pair=>{
        const branch=pair[s], chair=under(branch)
        const track='巳午未申酉戌'.includes(chair)?'贵后阴玄常白空青勾六朱蛇':ring
        return track.slice(-z.indexOf(branch))+track.slice(0,-z.indexOf(branch))
      })
      for(const n of 'KTD') put(n,key,lookup(n,g,b,x))
      const words=[...names].map(n=>tab[n].get(key))
      const usable=words.filter(valid)
      const distinct=arg=>new Set(arg).size
      const signature=[usable.length,distinct(usable),distinct(usable.map(w=>w[0]))].join('/')
      hist[signature]=(hist[signature]||0)+1
      rows[key]=[up,top,mask,...generals,...words]
      top=top.at(-1)+top.slice(0,-1)
    }
  }
  for(const n of names) assert.equal(tab[n].size,720)
  return {rows,hist}
}
process.stdout.write(JSON.stringify(generate())+'\n')
