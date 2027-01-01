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
const equal={},noon={},gui={},lost={},changes={},trace={},other=[]
let total=0
for(const [i,g] of [...stems].entries()) for(const [j,b] of [...zodiac].entries()){
    if((i+j)%2) continue
    for(let r=0;r<12;r++){
        total++
        const sky=zodiac.slice(r)+zodiac.slice(0,r)
        const up=x=>sky[zodiac.indexOf(x)]
        const a=up(homes[i]),c=up(b)
        const rows=[a+g,up(a)+a,c+b,up(c)+c]
        const key=g+b+(r===0?1:13-r)
        const full=pick(rows,g)
        const folded=pick(rows.filter(([p],m)=>rows.findIndex(s=>s[0]===p)===m),g)
        const repeat=rows[3][0]===a
        if(repeat){
            const short=pick(rows.slice(0,3),g)
            const forced=full.pool===a&&!short.pool.includes(a)
            equal[key]={...full,short,forced}

        }
        if([...full.pool].sort().join('')!==[...folded.pool].sort().join(''))
            changes[key]=[full.pool,folded.pool]
        if(full.kind!==folded.kind||full.raw!==folded.raw)
            trace[key]=[full.kind+full.raw,folded.kind+folded.raw]
        if(full.pool.length===1&&!folded.pool.includes(full.pool)){
            lost[key]={rows,before:full.pool,after:folded.pool}
            if(!repeat) other.push(key)
        }
        if(r===7&&full.raw.includes('午')) noon[key]=full.pool
        if(g==='癸'&&'辰戌'.includes(a)){
            gui[key]={pool:full.pool,chains:[...full.pool].map(x=>x+up(x)+up(up(x)))}
        }
    }
}
console.log(JSON.stringify({total,equal,noon,gui,lost,other,changes,trace},null,2))
