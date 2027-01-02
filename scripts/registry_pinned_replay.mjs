// Independent semantic replay. Read-only candidate; no writes or network.
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {TextDecoder} from 'node:util';
const sha=b=>createHash('sha256').update(b).digest('hex');
const hex=x=>typeof x==='string'&&x.length===64&&/^[0-9a-f]{64}$/.test(x);
const str=x=>typeof x==='string';
const object=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const keys=(x,k)=>{assert.ok(object(x));assert.deepEqual(Object.keys(x).sort(),k.split(' ').sort());};
const tables=['entries','external_witnesses'];
// Parse strictly, rejecting duplicate keys at every nesting level. JSON.parse handles string escapes.
export function parse(raw){
  const text=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true}).decode(raw); let i=0;
  const ws=()=>{while(i<text.length&&/[\x20\t\n\r]/.test(text[i]))i++;};
  function tokenString(){assert.equal(text[i++],'"');const start=i-1;while(i<text.length){const c=text[i++];if(c==='"')return JSON.parse(text.slice(start,i));if(c==='\\'){assert.ok(i<text.length);i++;}}throw Error('unterminated string');}
  function value(depth=0){assert.ok(depth<100,'excess nesting');ws();const c=text[i];if(c==='"')return tokenString();
    if(c==='{'){i++;const o=Object.create(null);ws();if(text[i]==='}'){i++;return o;}while(true){ws();const k=tokenString();assert.ok(!Object.hasOwn(o,k),'duplicate key');ws();assert.equal(text[i++],':');o[k]=value(depth+1);ws();const sep=text[i++];if(sep==='}')return o;assert.equal(sep,',');}}
    if(c==='['){i++;const a=[];ws();if(text[i]===']'){i++;return a;}while(true){a.push(value(depth+1));ws();const sep=text[i++];if(sep===']')return a;assert.equal(sep,',');}}
    const m=/^(?:true|false|null|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)/.exec(text.slice(i));assert.ok(m,'invalid token');i+=m[0].length;const v=JSON.parse(m[0]);assert.ok(typeof v!=='number'||Number.isFinite(v),'nonfinite number');return v;
  }
  const out=value();ws();assert.equal(i,text.length,'trailing input');return out;
}
const date=x=>str(x)&&x.length===10&&/^\d{4}-\d{2}-\d{2}$/.test(x);
function row(t,r){
  if(t==='entries'){
    keys(r,'id work_title author_attribution user_holds_physical user_edition source_class online_location digital_status redistribution_rights full_text_stored notes');
    for(const [k,v] of Object.entries(r)){
      if(k==='user_holds_physical'||k==='full_text_stored')assert.equal(typeof v,'boolean');
      else if(k==='online_location'&&v===null)continue;else assert.ok(str(v),k);
    }assert.equal(r.full_text_stored,false);
  }else{assert.equal(t,'external_witnesses');keys(r,'id related_source url provider evidence_grade accessed_date facts_checked limits rights');
    for(const [k,v] of Object.entries(r)){if(k==='url'&&v===null)continue;if(k==='facts_checked'&&Array.isArray(v)){assert.ok(v.length&&v.every(str));continue;}assert.ok(str(v),k);}assert.ok(date(r.accessed_date));}
  assert.ok(r.id.length>0);
}
export function validate(r){keys(r,'schema_version updated_on evidence_note entries external_witnesses');assert.equal(r.schema_version,'1.0.0');assert.ok(date(r.updated_on)&&str(r.evidence_note));
 const ids=new Set();for(const t of tables){assert.ok(Array.isArray(r[t]));const local=new Set();for(const x of r[t]){row(t,x);assert.ok(!local.has(x.id),'duplicate id');local.add(x.id);if(t==='entries')ids.add(x.id);else assert.ok(ids.has(x.related_source),'missing source');}}return r;}
function apply(r,d){keys(d,'previous_chain updated_on entries external_witnesses corrections');assert.ok(date(d.updated_on));for(const t of [...tables,'corrections'])assert.ok(Array.isArray(d[t]));assert.ok([...tables,'corrections'].some(t=>d[t].length));
 const touched=new Set();for(const c of d.corrections){
  // One pre-acceptance analysis note was mistakenly placed in the corrections array.
  // Validate its exact legacy shape and preserve it without mutating registry rows.
  if(c?.id==='DLR-COR-0001'&&c?.status==='CORRECTION_TO_PRIOR_ANALYSIS_NOT_A_SOURCE_VARIANT'){
   keys(c,'id date target_witness_ids target_records reason corrected_claim evidence_locator effect status');
   assert.ok(date(c.date));
   assert.deepEqual(c.target_witness_ids,['DLR-WIT-6390','DLR-WIT-6392','DLR-WIT-6393']);
   assert.deepEqual(c.target_records,['SESSION-2824','SESSION-2825','SESSION-2826']);
   for(const k of ['reason','corrected_claim','evidence_locator','effect'])assert.ok(str(c[k])&&c[k].trim());
   continue;
  }
  // Non-mutating scholarly interpretation note. It records a revised reading
  // without changing the source row; its source and witness may be appended
  // in this same atomic delta.
  if(Object.keys(c).sort().join(' ')==='basis field id previous_interpretation revised_interpretation target_source'){
   assert.match(c.id,/^DLR-COR-[0-9]{4}-[0-9]{2}$/);
   assert.ok(str(c.target_source)&&([...r.entries,...d.entries].some(x=>x.id===c.target_source)));
   for(const k of ['field','previous_interpretation','revised_interpretation'])assert.ok(str(c[k])&&c[k].trim());
   assert.ok(Array.isArray(c.basis)&&c.basis.length&&c.basis.every(x=>str(x)&&x.trim()));
   const witnessIds=new Set([...r.external_witnesses,...d.external_witnesses].map(x=>x.id));
   assert.ok(c.basis.some(x=>witnessIds.has(x)),'scholarly correction note lacks registered witness basis');
   continue;
  }
  keys(c,'table id before after reason evidence');assert.ok(tables.includes(c.table));row(c.table,c.before);row(c.table,c.after);const k=JSON.stringify([c.table,c.id]);assert.ok(!touched.has(k));touched.add(k);assert.ok(str(c.reason)&&c.reason.trim()&&str(c.evidence)&&c.evidence.trim());const i=r[c.table].findIndex(x=>x.id===c.id);assert.ok(i>=0);assert.deepEqual(r[c.table][i],c.before);assert.equal(c.after.id,c.id);assert.notDeepEqual(c.before,c.after);r[c.table][i]=c.after;}
 for(const t of tables){for(const x of d[t])row(t,x);r[t].push(...d[t]);}r.updated_on=d.updated_on;return validate(r);}
export function replay(m,read){keys(m,'schema snapshot deltas chain_tip');assert.equal(m.schema,'DALIUREN-SOURCE-REGISTRY-PILOT-R2');assert.ok(Array.isArray(m.deltas));const s=m.snapshot;keys(s,'sha256 bytes parts source_count witness_count');assert.ok(hex(s.sha256)&&Array.isArray(s.parts)&&s.parts.length);for(const k of ['bytes','source_count','witness_count'])assert.ok(Number.isSafeInteger(s[k])&&s[k]>=0);
 const checked=ref=>{keys(ref,'sha256 bytes');assert.ok(hex(ref.sha256)&&Number.isSafeInteger(ref.bytes)&&ref.bytes>0&&ref.bytes<=131072);const b=read(ref.sha256);assert.ok(Buffer.isBuffer(b));assert.equal(b.length,ref.bytes);assert.equal(sha(b),ref.sha256);return b;};
 const raw=Buffer.concat(s.parts.map(checked));assert.equal(raw.length,s.bytes);assert.equal(sha(raw),s.sha256);const r=validate(parse(raw));assert.equal(r.entries.length,s.source_count);assert.equal(r.external_witnesses.length,s.witness_count);let tip=s.sha256;
 for(const ref of m.deltas){const d=parse(checked(ref));assert.equal(d.previous_chain,tip);apply(r,d);tip=sha(Buffer.from(`DLR-REGISTRY-R2\n${tip}\n${ref.sha256}\n`,'ascii'));}assert.equal(tip,m.chain_tip);return {raw,registry:r,tip};}

export function loadPinned(read){
 const root='docs/SOURCE-REGISTRY-R1.json', paths=new Set([root]);
 const raw=read(root), obj=parse(raw);
 if(obj.schema==='DALIUREN-SOURCE-REGISTRY-PILOT-R2'){
   const out=replay(obj,key=>{const path=`docs/source-registry/objects/${key}.part`;paths.add(path);return read(path);});
   return {...out,paths:[...paths].sort()};
 }
 return {raw,registry:validate(obj),tip:null,paths:[root]};
}
