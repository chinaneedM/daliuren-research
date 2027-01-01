// Reconstruct all four-position voids by forcing the third upper branch first.
const stems='甲乙丙丁戊己庚辛壬癸',z='子丑寅卯辰巳午未申酉戌亥',homes='寅辰巳未巳未申戌亥丑'
const out={}
for(let n=0;n<60;n++){
    const b=n%12,h=z.indexOf(homes[n%10])
    const voids=[(n-n%10+10)%12,(n-n%10+11)%12]
    for(const y of voids){
        const d=(y+12-b)%12
        const x=(h+d)%12
        const mode=voids.includes(x)?'双上':d===6&&voids.includes(h)?'反吟':''
        if(mode){
            const k=stems[n%10]+z[b]+((12-d)%12+1)
            out[k]={mode,word:[x,(x+d)%12,y,(y+d)%12].map(i=>z[i]).join('')}
        }
    }
}
console.log(JSON.stringify(out,null,2))
