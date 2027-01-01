// Bifa 62. Invert each possible tomb landing, rather than scanning sky plates.
const z='子丑寅卯辰巳午未申酉戌亥',st='甲乙丙丁戊己庚辛壬癸'
const day='丑子亥亥丑子丑午巳巳',night='未申酉酉未申未寅卯卯'
const cited=['乙亥5','乙未1','乙酉3','辛未7','辛酉9','丙子9','丁亥8','丙子3','壬子9']
function invert(earth){
    const grave={木:'未',火:'戌',土:earth,金:'丑',水:'辰'}
    const byChart={}
    for(let i=0;i<60;i++){
        const g=i%10,b=i%12
        const stem=grave['木木火火土土金金水水'[g]],branch=grave['水土木木土火火土金金土水'[b]]
        for(const m of new Set([stem,branch])){
            const back=(b-z.indexOf(m)+12)%12
            const key=st[g]+z[b]+(back+1)
            for(const [h,n] of [['昼',day[g]],['夜',night[g]]]){
                const seat=z[(z.indexOf(n)+back)%12]
                const order='巳午未申酉戌'.includes(seat)?'贵后阴玄常白空青勾六朱蛇':'贵蛇朱六勾青空白常玄阴后'
                const general=order[(b-z.indexOf(seat)+12)%12]
                if(!'蛇白'.includes(general)) continue
                if(!byChart[key]) byChart[key]={}
                byChart[key][h]={general,top:m,stem:m===stem,branch:m===branch}
            }
        }
    }
    const keys=Object.keys(byChart)
    const days=new Set(keys.map(k=>k.slice(0,2)))
    return {byChart,days:days.size,charts:keys.length,slots:Object.values(byChart).reduce((a,x)=>a+Object.keys(x).length,0),
            repeats:[...days].filter(d=>keys.filter(k=>k.startsWith(d)).length>1),
            lessTwo:keys.filter(k=>!cited.slice(-2).includes(k)),
            lessNamedTombs:keys.filter(k=>!cited.includes(k))}
}
console.log(JSON.stringify({辰:invert('辰'),戌:invert('戌')},null,2))
