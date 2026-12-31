// Research-only; no production dependencies. Screenshot matrices transcribed as factual numerical fixtures.
const expected={"3":[[4,9,2],[3,5,7],[8,1,6]],"5":[[11,18,25,2,9],[10,12,19,21,3],[4,6,13,20,22],[23,5,7,14,16],[17,24,1,8,15]],"7":[[22,31,40,49,2,11,20],[21,23,32,41,43,3,12],[13,15,24,33,42,44,4],[5,14,16,25,34,36,45],[46,6,8,17,26,35,37],[38,47,7,9,18,27,29],[30,39,48,1,10,19,28]],"9":[[37,48,59,70,81,2,13,24,35],[36,38,49,60,71,73,3,14,25],[26,28,39,50,61,72,74,4,15],[16,27,29,40,51,62,64,75,5],[6,17,19,30,41,52,63,65,76],[77,7,18,20,31,42,53,55,66],[67,78,8,10,21,32,43,54,56],[57,68,79,9,11,22,33,44,46],[47,58,69,80,1,12,23,34,45]]};
function mod(x,n){return ((x%n)+n)%n}

function eq(a,b){return JSON.stringify(a)===JSON.stringify(b)}

function assert(p,m){if(!p)throw Error(m)}

function grid(n){const a=Array.from({length:n},()=>Array(n).fill(0));let r=n-1,c=(n-1)/2;for(let k=1;k<=n*n;k++){assert(!a[r][c],"duplicate cell");a[r][c]=k;let rr=mod(r+1,n),cc=mod(c+1,n);if(a[rr][cc])r=mod(r-1,n);else {r=rr;c=cc}}return a}

function formula(n,r,c){return 1+n*mod((n-1)/2-r+c,n)+mod(2*c-r,n)}

function sum(xs){return xs.reduce((s,x)=>s+x,0)}

function checks(n){const a=grid(n),M=n*(n*n+1)/2,idx=Array.from({length:n},(_,i)=>i),pos=new Map();for(const r of idx)for(const c of idx){assert(a[r][c]===formula(n,r,c),"formula");assert(a[r][c]+a[n-1-r][n-1-c]===n*n+1,"complement");pos.set(a[r][c],[r,c])}assert(pos.size===n*n&&Math.min(...pos.keys())===1&&Math.max(...pos.keys())===n*n,"bijection");assert(idx.every(r=>sum(a[r])===M),"rows");assert(idx.every(c=>sum(idx.map(r=>a[r][c]))===M),"columns");const p=idx.map(t=>sum(idx.map(r=>a[r][mod(r+t,n)])));const q=idx.map(t=>sum(idx.map(r=>a[r][mod(t-r,n)])));assert(p[0]===M&&q[n-1]===M,"main diagonals");
let dr=0,dc=0,diag=0,vert=0;for(let k=1;k<=n*n;k++){let [r,c]=pos.get(k),[u,v]=pos.get(k===n*n?1:k+1);const [x,y]=k%n===0?[-1,0]:[1,1];assert(mod(r+x,n)===u&&mod(c+y,n)===v,"step");dr+=x;dc+=y;if(y)diag++;else vert++}assert(dr===n*(n-2)&&dc===n*(n-1),"winding");assert(diag===n*(n-1)&&vert===n,"count");
const alt=[];for(const r of idx)for(const j of idx)alt.push([r,mod(j-r,n)]);assert(new Set(alt.map(String)).size===n*n,"alternative bijection");for(let k=0;k<alt.length;k++){const [r,c]=alt[k],[u,v]=alt[(k+1)%alt.length];assert((mod(u-r,n)===1&&u!==r&&c===v)||(u===r&&mod(v-c,n)===1),"alternative unit edge")}
return {n,M,wrapPlus:p,wrapMinus:q,balanced:p.concat(q).filter(x=>x===M).length,winding:[dr/n,dc/n],flatLength:diag*Math.SQRT2+vert,unitCycleLength:n*n}}

function gcd(a,b){return b?gcd(b,a%b):a}

function liuren(){const maps=new Map();for(let j=0;j<12;j++)for(let h=0;h<12;h++){const d=mod(j-h,12),p=Array.from({length:12},(_,x)=>mod(x+d,12)),k=p.join(",");assert(p[h]===j,"anchor");maps.set(k,(maps.get(k)||0)+1)}assert(maps.size===12&&[...maps.values()].every(x=>x===12),"compression");const out=[];for(let d=0;d<12;d++){const seen=new Set(),orbits=[];for(let x=0;x<12;x++){if(seen.has(x))continue;let y=x,o=[];do{seen.add(y);o.push(y);y=mod(y+d,12)}while(y!==x);orbits.push(o)}assert(orbits.length===gcd(12,d)&&orbits.every(o=>o.length===12/gcd(12,d)),"orbit period");assert(orbits.every(o=>new Set(o.map(x=>mod(x,3)+","+mod(x,4))).size===o.length),"CRT");out.push({d,period:orbits[0].length,count:orbits.length,orbits})}return out}

function main(){let cells=0;const results=[];for(let n=3;n<=51;n+=2){const x=checks(n);if(expected[n]){assert(eq(grid(n),expected[n]),"screenshot "+n);cells+=n*n;results.push(x)}}assert(cells===164,"164 screenshot cells");const l=liuren();return {testedOddOrders:25,matchedCells:cells,results,liuren:l.map(({d,period,count})=>({d,period,count})),groupsD4:l[4].orbits,groupsD3:l[3].orbits}}
console.log(JSON.stringify(main(),null,2));
