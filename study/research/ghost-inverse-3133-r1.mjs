// Independent generation: walk ten-day blocks, then solve by selected upper branch.
const g='甲乙丙丁戊己庚辛壬癸',z='子丑寅卯辰巳午未申酉戌亥'
const homes='寅辰巳未巳未申戌亥丑'
const victim={木:'土',火:'金',土:'水',金:'木',水:'火'}
const elements={}
for(const [i,h] of [...g].entries()) elements[h]='木木火火土土金金水水'[i]
for(const [i,h] of [...z].entries()) elements[h]='水土木木土火火土金金土水'[i]
const beat=(a,b)=>victim[elements[a]]===elements[b]
const dual={},day={},old={},tigers={}
for(const start of '子戌申午辰寅'){
    const ring=z.slice(z.indexOf(start))+z.slice(0,z.indexOf(start))
    const hidden=Object.fromEntries([...ring.slice(0,10)].map((x,i)=>[x,g[i]]))
    const empty=x=>x in hidden?0:1
    for(let i=0;i<10;i++){
        const stem=g[i],b=ring[i]
        for(const y of z){
            const shift=(z.indexOf(y)+12-z.indexOf(b))%12
            const above=x=>z[(z.indexOf(x)+shift)%12]
            const x=above(homes[i]),w=above(y),key=stem+b+((12-shift)%12+1)
            if(beat(x,stem)&&beat(hidden[y],stem)) dual[key]=x+y+hidden[y]
            if(beat(y,stem)&&beat(w,stem)) day[key]=y+w+(empty(y)+2*empty(b))+(empty(w)+2*empty(y))
            if(beat(y,b)) old[key]=z[(z.indexOf(y)+1)%12]
            for(const h of ['昼','夜']){
                const noble=(h==='昼'?'丑子亥亥丑子丑午巳巳':'未申酉酉未申未寅卯卯')[i]
                const land=[...z].find(c=>above(c)===noble)
                const arc='巳午未申酉戌'.includes(land)?5:7
                const seat=z[(z.indexOf(land)+arc)%12]
                const p=above(seat)
                if(beat(hidden[p],stem)) tigers[key+h]=p+hidden[p]+seat
            }
        }
    }
}
console.log(JSON.stringify({dual,day,old,tigers},null,2))
