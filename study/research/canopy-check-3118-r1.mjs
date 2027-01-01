// Standalone calculation. No imports or chart files. Enumerate home and branch pairs.
const stems='甲乙丙丁戊己庚辛壬癸', zodiac='子丑寅卯辰巳午未申酉戌亥'
const homes='寅辰巳未巳未申戌亥丑'
const attacks={'甲乙寅卯':'戊己辰戌丑未','丙丁巳午':'庚辛申酉','戊己辰戌丑未':'壬癸亥子',
               '庚辛申酉':'甲乙寅卯','壬癸亥子':'丙丁巳午'}
function beats(a,b){
    return Object.entries(attacks).some(([who,whom])=>who.includes(a)&&whom.includes(b))
}
function pick(rows,g){
    const groups=[[],[],[],[]]
    rows.forEach(([p,q],i)=>{
        const parity=(zodiac.indexOf(p)+stems.indexOf(g))%2
        if(beats(q,p)) groups[parity].push(i)
        if(beats(p,q)) groups[parity+2].push(i)
    })
    const ids=groups.find(t=>t.length)||[]
    const layer=groups.slice(groups[0].length+groups[1].length?0:2,
                             groups[0].length+groups[1].length?2:4).flat().sort()
    const word=idx=>[...new Set(idx.map(i=>rows[i][0]))].join('')
    return {kind:groups[0].length||groups[1].length?"贼":ids.length?"克":"无",pool:word(ids),positions:layer.map(i=>i+1).join(''),raw:word(layer)}
}
// Reuse the JS four-lesson construction from 3098. No Python or transmission table.
const caps={},tombs='未未戌戌辰辰丑丑辰辰'
const clues={}
for(let n=0;n<60;n++){
    const i=n%10,g=stems[i],b=zodiac[n%12]
    const cap=['申子辰','巳酉丑','寅午戌','亥卯未'].find(group=>group.includes(b))[2]
    const gap=zodiac.repeat(2).slice(10+Math.floor(n/10)*10%12,12+Math.floor(n/10)*10%12)
    for(let r=0;r<12;r++){
        const up=x=>zodiac[(zodiac.indexOf(x)+r)%12]
        const x=up(homes[i]),y=up(b)
        const rows=[x+g,up(x)+x,y+b,up(y)+y]
        const k=g+b+((12-r)%12+1)
        const choice=pick(rows,g)
        const chains={}
        for(const u of choice.pool){
            const w=u+up(u)+up(up(u))
            const empty=[...w].map(a=>Number(gap.includes(a))+2*Number(gap.includes(zodiac[(zodiac.indexOf(a)+12-r)%12]))).join('')
            chains[w]=empty
        }
        const data={rows,...choice,chains}
        if(cap===x&&tombs[i]===x) caps[k]=data
        if(['癸未5','戊子12','己酉7','己酉9','丁卯11','丙寅10','戊申11'].includes(k)) clues[k]=data
    }
}
console.log(JSON.stringify({caps,clues},null,2))
