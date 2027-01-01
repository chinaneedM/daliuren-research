// No chart inputs. Necessary conditions under ordinary consecutive transmissions.
const z='子丑寅卯辰巳午未申酉戌亥',st='甲乙丙丁戊己庚辛壬癸',home='寅辰巳未巳未申戌亥丑'
const types=['甲乙寅卯','丙丁巳午','戊己丑辰未戌','庚辛申酉','壬癸亥子']
const element=x=>types.findIndex(s=>s.includes(x))
const controls=(p,q)=>(element(p)+2)%5===element(q)
const candidates={}
const scope={}
for(let i=0;i<60;i++){
    const g=st[i%10],b=z[i%12]
    for(const j of [5,9]){
        const d=j===5?-4:4
        const up=c=>z[(z.indexOf(c)+12+d)%12]
        const x=up(home[i%10]),y=up(b)
        const lessons=[x+g,up(x)+x,y+b,up(y)+y]
        let origin='',pool=[]
        for(const [layer,test] of [
            ['贼',(p,q)=>controls(q,p)],['克',(p,q)=>controls(p,q)],
            ['遥克日',p=>controls(p,g)],['日遥克',p=>controls(g,p)]
        ]){
            pool=[...new Set(lessons.filter(([p,q])=>test(p,q)).map(s=>s[0]))]
            if(pool.length){origin=layer;break}
        }
        const key=g+b+j
        if(![x,y].includes('卯')) continue
        const possible=pool.filter(c=>'申子辰'.includes(c))
        candidates[key]={lessons,origin,pool:pool.join(''),water:possible.join('')}
        scope[origin]=(scope[origin]||0)+1
    }
}
const positions={}
for(let i=0;i<12;i++){
    const u=z[i]
    const line='亥子丑寅卯辰'.includes(u)?z+z:[...z+z].reverse().join('')
    positions[u]=line[line.indexOf(u)+3]
}
console.log(JSON.stringify({scope,candidates,positions},null,2))
