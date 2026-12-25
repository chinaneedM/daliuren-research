/* Research-only, independent JavaScript position enumeration.
 * No production imports, no transmission selection, no empirical prediction.
 * Outputs a compact summary; use --rows for independent Python verification.
 */
const B = [...'子丑寅卯辰巳午未申酉戌亥'];
const S = [...'甲乙丙丁戊己庚辛壬癸'];
const L = [2,4,5,7,5,7,8,10,11,1];
const BE = [4,2,0,0,2,1,1,2,3,3,2,4];
const SE = [0,0,1,1,2,2,3,3,4,4];
const NAMES = ['贵人','螣蛇','朱雀','六合','勾陈','青龙','天空','白虎','太常','玄武','太阴','天后'];
const GE = [2,1,1,0,2,0,2,3,2,4,3,4];
const QDAY = [1,0,11,11,1,0,1,6,5,5];
const QNIGHT = [7,8,9,9,7,8,7,2,3,3];
const TABLES = {A:[...'寅申巳亥巳寅申巳亥巳'], B:[...'寅申戌亥巳寅申戌亥巳']};
const FLAGS = ['is_ghost','branch_void','seat_void','on_day_stem','inner','outer','clamped'];
const mod = (n,m) => ((n % m) + m) % m;
const ke = (a,b) => (a+2)%5 === b;
const assert = (test,message) => { if(!test) throw new Error(message); };

function row(profile,n,d,night) {
  const s = n%10;
  const v = B.indexOf(TABLES[profile][s]);
  const seat = mod(v-d,12);
  const q = (night ? QNIGHT : QDAY)[s];
  const qseat = mod(q-d,12);
  const direction = [11,0,1,2,3,4].includes(qseat) ? 1 : -1;
  const j = mod((seat-qseat)*direction,12);
  const xunHeadDay = n - n%10;
  const voidStart = mod((xunHeadDay%12)+10,12);
  const voids = [voidStart,(voidStart+1)%12];
  const inner = ke(BE[v],GE[j]);
  const outer = ke(GE[j],BE[v]);
  const clamped = ke(BE[seat],BE[v]) && outer;
  return {profile,day_index:n,day:S[s]+B[n%12],delta:d,night,
    virtue:B[v],virtue_element:BE[v],seat:B[seat],general:NAMES[j],
    voids:voids.map(x=>B[x]).join(''),
    is_ghost:ke(BE[v],SE[s]),branch_void:voids.includes(v),
    seat_void:voids.includes(seat),on_day_stem:mod(L[s]+d,12)===v,
    inner,outer,clamped};
}

function counts(rows) {
  return {total:rows.length,...Object.fromEntries(FLAGS.map(f=>[f,rows.filter(r=>r[f]).length]))};
}

function pairwise(rows) {
  const result={};
  for(let i=0;i<FLAGS.length;i++) {
    for(let j=i+1;j<FLAGS.length;j++) {
      const a=FLAGS[i],b=FLAGS[j];
      result[a+'&'+b]=rows.filter(r=>r[a]&&r[b]).length;
    }
  }
  return result;
}

function exemplar(rows,criterion) {
  return rows.find(criterion) ?? null;
}

const rows={A:[],B:[]};
for(const profile of ['A','B']) {
  for(let n=0;n<60;n++) for(let d=0;d<12;d++) for(const night of [false,true]) {
    rows[profile].push(row(profile,n,d,night));
  }
}
assert([0,10,20,30,40,50].map(n=>row('A',n,0,false).voids).join(',')==='戌亥,申酉,午未,辰巳,寅卯,子丑','six xun void controls');
const summaries={};
for(const profile of ['A','B']) {
  const rr=rows[profile],ghost=rr.filter(r=>r.is_ghost);
  assert(rr.length===1440,'1440 formal configurations per table');
  assert(rr.every(r=>!r.clamped||r.outer),'clamping is contained in outer combat');
  assert(rr.every(r=>!(r.inner&&r.outer)),'inner and outer mutually exclusive at one node');
  assert(rr.filter(r=>r.seat_void).length===240,'two void earth seats per day');
  assert(rr.filter(r=>r.on_day_stem).length===120,'one day-stem position per day/direction');
  summaries[profile]={all:counts(rr),ghost_subset:counts(ghost),
    pairwise:pairwise(rr),ghost_pairwise:pairwise(ghost),
    by_stem:Object.fromEntries(S.map(s=>[s,counts(rr.filter(r=>r.day[0]===s))])),
    controls:{
      ghost_without_outer:exemplar(rr,r=>r.is_ghost&&!r.outer),
      ghost_with_outer:exemplar(rr,r=>r.is_ghost&&r.outer),
      ghost_branch_void:exemplar(rr,r=>r.is_ghost&&r.branch_void),
      ghost_seat_void_only:exemplar(rr,r=>r.is_ghost&&r.seat_void&&!r.branch_void),
      on_stem_inner:exemplar(rr,r=>r.on_day_stem&&r.inner),
      on_stem_clamped:exemplar(rr,r=>r.on_day_stem&&r.clamped),
      clamped_not_ghost:exemplar(rr,r=>r.clamped&&!r.is_ghost),
      branch_void_only:exemplar(rr,r=>r.branch_void&&!r.seat_void),
      seat_void_only:exemplar(rr,r=>r.seat_void&&!r.branch_void),
      on_stem_not_ghost:exemplar(rr,r=>r.on_day_stem&&!r.is_ghost)
    }};
}
const changed=rows.A.flatMap((a,i)=>a.virtue===rows.B[i].virtue?[]:[{day_index:a.day_index,day:a.day,delta:a.delta,night:a.night}]);
assert(changed.length===288,'two changed stems by six dates by twelve deltas by two day/night');
assert(new Set(changed.map(r=>r.day)).size===12,'twelve changed dates');
const compare={changed_position_configurations:changed.length,
  changed_position_days:[...new Set(changed.map(r=>r.day))],
  field_membership:{},position_change_example:{A:rows.A.find(r=>r.day==='丙寅'&&r.delta===0&&!r.night),B:rows.B.find(r=>r.day==='丙寅'&&r.delta===0&&!r.night)}};
for(const f of FLAGS) {
  const both=rows.A.filter((a,i)=>a[f]&&rows.B[i][f]).length;
  const aonly=rows.A.filter((a,i)=>a[f]&&!rows.B[i][f]).length;
  const bonly=rows.A.filter((a,i)=>!a[f]&&rows.B[i][f]).length;
  compare.field_membership[f]={both,A_only:aonly,B_only:bonly,neither:1440-both-aonly-bonly};
}
console.log(JSON.stringify({schema_version:1,scope:'FORMAL_POSITION_SENSITIVITY_NO_TRANSMISSIONS',
  tables:TABLES,element_encoding:['wood','fire','earth','metal','water'],
  flags:FLAGS,summaries,compare,...(process.argv.includes("--rows") ? {rows} : {})},null,2));
