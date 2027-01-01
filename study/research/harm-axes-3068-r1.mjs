// Independent enumeration. No file inputs, no imported chart or element tables.
const stem = '甲乙丙丁戊己庚辛壬癸'
const ring = '子丑寅卯辰巳午未申酉戌亥'
const home = '寅辰巳未巳未申戌亥丑'
const harm = '未午巳辰卯寅丑子亥戌酉申'
const mate = '丑子亥戌酉申未午巳辰卯寅'
const groups = ['甲乙寅卯','戊己丑辰未戌','壬癸亥子','丙丁巳午','庚辛申酉']
const el = c => groups.findIndex(group => group.includes(c))
const clash = (a,b) => [1,4].includes((el(a)+5-el(b))%5)
const harms = (a,b) => harm[ring.indexOf(a)]===b
const together = (a,b) => mate[ring.indexOf(a)]===b
const data = {one:[],two:[],three:[],four:[],five:[],other:[],reverse:[],
              double:[],names:{},mao:{},twice:{},xin:{},zigzag:[]}
for(let i=0;i<60;i++){
    const g=stem[i%10], a=home[i%10], b=ring[i%12]
    let sky=ring
    for(let j=1;j<=12;j++,sky=sky.at(-1)+sky.slice(0,-1)){
        const key=g+b+j
        const up=c=>sky[ring.indexOf(c)]
        const down=c=>ring[sky.indexOf(c)]
        const x=up(a), y=up(b)
        const row=[x,up(x),y,up(y)]
        const pair=harms(x,y)
        const cross=harms(x,b)&&harms(y,a)
        const labels=[]
        if(harms(a,x)&&harms(b,y)) labels.push('one')
        if(pair) labels.push('two')
        if(pair&&harms(a,b)) labels.push('three')
        if(cross) labels.push('five')
        if(harms(a,x)&&together(b,y)) data.other.push(key)
        if(together(a,x)&&harms(b,y)) data.reverse.push(key)
        if(cross&&['子卯','卯子'].includes(x+y)) data.zigzag.push(key)
        if(g==='辛'&&pair) data.xin[key]=row.join('')
        const base=[g,x,b,y]
        const complete=new Set(row).size===4
        if(j!==1&&j!==7&&complete&&!row.some((v,k)=>clash(v,base[k])||clash(v,g))){
            const yin=i%2
            const word=yin?down('酉')+x+y:up('酉')+y+x
            const alt=yin?down(down('酉'))+x+y:word
            data.mao[key]=word
            if(yin) data.twice[key]=alt
            if(pair&&word===y+x+y) labels.push('four')
            if(pair&&alt===y+x+y) data.double.push(key)
        }
        for(const name of labels) data[name].push(key)
        if(labels.length) data.names[labels.join('+')]=(data.names[labels.join('+')]||0)+1
    }
}
console.log(JSON.stringify(data,null,2))
