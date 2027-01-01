// Standalone ring rotation. No transmission tables or generated Python data as input.
import assert from 'node:assert/strict'
const z = '子丑寅卯辰巳午未申酉戌亥'
const g = '甲乙丙丁戊己庚辛壬癸'
const palaces = '寅辰巳未巳未申戌亥丑'
const gods = '贵蛇朱六勾青空白常玄阴后'
const obs = {repeated: [], text: [], diagram: [], first: [], second: []}
const direct = {申亥:0,亥申:0}
const ring = Array.from(z)
for (let j=1; j<=12; j++) {
  const top = a => ring[z.indexOf(a)]
  const seat = a => z[ring.indexOf(a)]
  const signs = w => Array.from(w, a => {
    const step = '巳午未申酉戌'.includes(seat('未')) ? -1 : 1
    return gods[(step*(z.indexOf(a)-z.indexOf('未'))+12)%12]
  }).join('')
  for (let i=0;i<60;i++) {
    const day = g[i%10]+z[i%12]
    const h = palaces[i%10], b = day[1]
    const u = top(h)+top(top(h))+top(b)+top(top(b))
    for (const pair of Object.keys(direct)) {
      if (top(pair[1])===pair[0] && (h===pair[1] || b===pair[1])) direct[pair]++
    }
    if (u==='午辰戌申') obs.repeated.push(day+j)
    if (day==='庚子') {
      if (seat('卯')==='寅' && seat('申')==='未' && top('戌')==='亥') obs.text.push(j)
      if (u==='未午亥戌' && signs(u)==='贵蛇常玄' && signs('戌酉申')==='玄阴后'
          && top('戌')==='酉' && top('酉')==='申' && top('巳')==='辰') obs.diagram.push(j)
    }
    if(day==='甲戌' && top('未')==='寅' && top('子')==='未') obs.first.push(top('辰'))
    if(day==='己巳' && top('亥')==='寅' && top('巳')==='申') obs.second.push(top('卯'))
  }
  ring.unshift(ring.pop())
}
assert.deepEqual(direct,{申亥:11,亥申:10})
assert.deepEqual(obs,{repeated:['庚子3'],text:[12],diagram:[2],first:['亥'],second:['午']})
console.log(JSON.stringify({direct,obs}))
