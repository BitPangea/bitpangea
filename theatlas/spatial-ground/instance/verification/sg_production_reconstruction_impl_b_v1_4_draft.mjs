// Frozen-instance candidate 1.4; trusted, quiescent local directory only.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {pathToFileURL} from "node:url";
const pins=[["SG_World_Space_Instance_0001_Adoption_Manifest.json",1385,"590fc537a32b7d336e7ad59b7257815e6e42acfa"],["SG_World_Production_SCPE_01.fsf-cjson.json",10011,"262e1741a3b9190a7e6424cc3c97e6d963da6ad1"],["SG_World_Ground_Definition_01.sg-cjson.json",276,"e772c65a648a765178617d77e4fdfadb7ae02bfa"],["FSF_World_SCPE_Production_Reference_0001.json",583,"0603abfda3413f4302441712bfd14ba40ea96782"],["SG_World_Production_Conformance_Reconstruction_Proof_01.json",1432,"c057dc98d5e3a7bbee13516424e96087d8125e81"],["SG_World_Production_SCPE_01.integrity.json",422,"757be16b58704813e554662a9cf403e5e433068b"]];
class VerificationError extends Error {}
class InvalidArtifact extends Error {}
const validate=ok=>{if(!ok)throw new InvalidArtifact("invalid frozen geometry or definition")};
// Parse JSON grammar recursively, checking decoded keys before native JSON.parse.
export function strictJson(data){
 const fail=()=>{throw new InvalidArtifact("invalid JSON")};
 if(data.length>=3&&data[0]===239&&data[1]===187&&data[2]===191)fail();
 let s;try{s=new TextDecoder("utf-8",{fatal:true,ignoreBOM:true}).decode(data)}catch{fail()}
 let i=0;
 const ws=()=>{while(i<s.length&&/[ \t\r\n]/.test(s[i]))i++};
 function str(){if(s[i]!=='"')fail();const start=i++;while(i<s.length){const c=s[i++];if(c==='"'){try{const v=JSON.parse(s.slice(start,i));if(/[\uD800-\uDFFF]/u.test(v))fail();return v}catch{fail()}}if(c==='\\'){if(i>=s.length)fail();i++}else if(c.charCodeAt(0)<32)fail()}fail()}
 function val(depth=0){if(depth>128)fail();ws();if(s[i]==='{'){if(depth>=128)fail();i++;ws();const keys=new Set();if(s[i]==='}'){i++;return}while(true){ws();const k=str();if(keys.has(k))fail();keys.add(k);ws();if(s[i++]!==':')fail();val(depth+1);ws();const c=s[i++];if(c==='}')return;if(c!==',')fail()}}
 if(s[i]==='['){if(depth>=128)fail();i++;ws();if(s[i]===']'){i++;return}while(true){val(depth+1);ws();const c=s[i++];if(c===']')return;if(c!==',')fail()}}
 if(s[i]==='"'){str();return}const m=/^(?:true|false|null|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)/.exec(s.slice(i));if(!m||(!["true","false","null"].includes(m[0])&&!Number.isFinite(Number(m[0]))))fail();i+=m[0].length;
 }
 val();ws();if(i!==s.length)fail();try{return JSON.parse(s)}catch{fail()}
}
function readPath(fn){try{return fn()}catch(e){if(["ENOENT","ENOTDIR","ELOOP"].includes(e.code))throw new VerificationError("missing or aliased artifact");throw e}}

const require=(ok,msg)=>{if(!ok)throw new VerificationError(msg)};
const hash=(alg,data)=>crypto.createHash(alg).update(data).digest("hex");
function main(){
if(process.platform!=="linux"||typeof fs.constants.O_NOFOLLOW!=="number"||typeof fs.constants.O_NONBLOCK!=="number")throw Error("unsupported environment");
if(process.argv.length!==3)throw Error("one absolute directory argument required");
const base=process.argv[2];
require(path.isAbsolute(base)&&path.normalize(base)===base&&!base.startsWith("//")&&(base==="/"||!base.endsWith("/")),"absolute normalized directory required");
require(readPath(()=>fs.realpathSync(base))===base&&readPath(()=>fs.statSync(base)).isDirectory(),"missing or aliased directory");
const raw=new Map();
for(const [n,size,pin] of pins){
 require(readPath(()=>fs.lstatSync(path.join(base,n))).isFile(),"not regular");
 const fd=readPath(()=>fs.openSync(path.join(base,n),fs.constants.O_RDONLY|fs.constants.O_NOFOLLOW|fs.constants.O_NONBLOCK));
 try{
  require(fs.fstatSync(fd).isFile(),"not regular");
  const buf=Buffer.alloc(size+1);let count=0;
  while(count<buf.length){const got=fs.readSync(fd,buf,count,buf.length-count,null);if(!got)break;count+=got;}
  require(count===size,"stored length");
  const data=buf.subarray(0,count);
  require(hash("sha1",Buffer.concat([Buffer.from("blob "+size+"\0"),data]))===pin,"blob mismatch");
  raw.set(n,data);
 }finally{fs.closeSync(fd)}
}
require(hash("sha256",raw.get(pins[0][0]))==="2fbdaf154e2bda53ade37cc8fafff06062801c11108c05f0e47c0b076b3326bb","manifest SHA256 mismatch");
const [m,fsf,sg,ref,proof,integrity]=pins.map(([n])=>strictJson(raw.get(n)));
const digests={};
for(const [i,expected] of [[1,m.fsf_geometry_reference.geometry_sha256],[2,m.ground_definition.sha256],[3,m.fsf_geometry_reference.reference_record_sha256],[4,m.conformance_reconstruction_proof.sha256]]){
 const n=pins[i][0],data=raw.get(n),payload=i<=2?data.subarray(0,-1):data;
 if(i<=2)require(data.at(-1)===10&&data.at(-2)===125,"payload envelope");
 const h=hash("sha256",payload);require(h===expected,"SHA256 mismatch");
 digests[n]={raw:hash("sha256",data),verified:h,basis:i<=2?"canonical_payload":"raw_file"};
}
require(integrity.target===pins[1][0]&&integrity.canonical_byte_length===10010&&integrity.algorithm==="SHA-256"&&integrity.digest_hex===ref.integrity.digest_hex&&integrity.digest_hex===digests[pins[1][0]].verified,"integrity linkage");
require(ref.record==="FSF-WORLD-SCPE-0001"&&ref.artifact===pins[1][0]&&ref.governing_specification==="FSF-SPEC-1.0"&&proof.result==="PASS"&&proof.fsf_geometry===pins[1][0]&&proof.ground_definition===pins[2][0]&&proof.production_reference===pins[3][0],"record linkage");
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;}
function frac(n,d=1n){if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return [n/g,d/g];}
function parseC(o){validate(o&&typeof o.n==="string"&&typeof o.d==="string"&&/^-?(0|[1-9][0-9]*)$/.test(o.n)&&/^[1-9][0-9]*$/.test(o.d));let n=BigInt(o.n),d=BigInt(o.d);let f=frac(n,d);validate(f[0].toString()===o.n&&f[1].toString()===o.d);return f;}
function add(a,b){return frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function sub(a,b){return frac(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);}
function mul(a,b){return frac(a[0]*b[0],a[1]*b[1]);}
function div(a,b){return frac(a[0]*b[1],a[1]*b[0]);}
function cmp(a,b){let z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0;}
const F=(n)=>frac(BigInt(n));
const pts=fsf.vertices.map(v=>[parseC(v.x),parseC(v.y)]);
const D=F(1000000);
function orient(a,b,c){return sub(mul(sub(b[0],a[0]),sub(c[1],a[1])),mul(sub(b[1],a[1]),sub(c[0],a[0])));}
function between(a,b,p){return cmp(p,a)>=0&&cmp(p,b)<=0||cmp(p,b)>=0&&cmp(p,a)<=0;}
function onseg(a,b,p){return cmp(orient(a,b,p),F(0))===0&&between(a[0],b[0],p[0])&&between(a[1],b[1],p[1]);}
function classify(p){
  if(cmp(p[0],[-D[0],D[1]])<0||cmp(p[0],D)>0||cmp(p[1],[-D[0],D[1]])<0||cmp(p[1],D)>0)return "INVALID_INPUT";
  for(let i=0;i<pts.length;i++)if(onseg(pts[i],pts[(i+1)%pts.length],p))return "WORLD";
  let inside=false;
  for(let i=0;i<pts.length;i++){
    let a=pts[i],b=pts[(i+1)%pts.length];
    let cond=(cmp(a[1],p[1])>0)!=(cmp(b[1],p[1])>0);
    if(cond){
      let xint=add(a[0],div(mul(sub(p[1],a[1]),sub(b[0],a[0])),sub(b[1],a[1])));
      if(cmp(xint,p[0])>0)inside=!inside;
    }
  }
  return inside?"WORLD":"NON_WORLD";
}
if(fsf.type!=="fsf.scpe"||pts.length!==128)throw new InvalidArtifact("bad FSF");
if(sg.type!=="bitpangea.spatial-ground.definition"||sg.format!=="SG-CJSON-1.0"||sg.model!=="CMPM-1.0"||sg.specification!=="SG-SPEC-1.0")throw new InvalidArtifact("bad SG");
if(sg.fsf.specification!=="FSF-SPEC-1.0"||sg.fsf.lineage!=="FSF-SPEC"||sg.limit_convention!=="closed-world-space"||sg.expression.op!=="fsf"||sg.expression.value!==ref.record)throw new InvalidArtifact("bad linkage");
const digest=digests[pins[1][0]].verified;
if(digest!==ref.integrity.digest_hex)throw new InvalidArtifact("integrity mismatch");
let area2=F(0);
for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length];area2=add(area2,sub(mul(a[0],b[1]),mul(b[0],a[1])));}
validate(cmp(area2,F(0))>0);
validate(new Set(pts.map(p=>p.map(q=>q.map(String).join("/")).join(","))).size===128);
validate(pts.every(p=>p.every(q=>cmp(q,F(-1000000))>=0&&cmp(q,D)<=0)));
const midpoint=(a,b)=>[div(add(a[0],b[0]),F(2)),div(add(a[1],b[1]),F(2))];
const tests={
 origin:[F(0),F(0)],
 canonical_start_vertex:pts[0],
 first_edge_midpoint:midpoint(pts[0],pts[1]),
 east_valid_nonworld:[F(490000),F(0)],
 north_valid_nonworld:[F(0),F(490000)],
 valid_survey_outer_nonworld:[F(750000),F(0)],
 invalid_survey:[F(1000001),F(0)]
};
let results={};for(const [k,v] of Object.entries(tests))results[k]=classify(v);
const expected={origin:"WORLD",canonical_start_vertex:"WORLD",first_edge_midpoint:"WORLD",east_valid_nonworld:"NON_WORLD",north_valid_nonworld:"NON_WORLD",valid_survey_outer_nonworld:"NON_WORLD",invalid_survey:"INVALID_INPUT"};
if(JSON.stringify(results)!==JSON.stringify(expected))throw Error(JSON.stringify(results));
const out={implementation:"SG-PROD-RECON-JS-1.4-DRAFT",result:"PASS",tests:results,vertex_count:128,fsf_sha256:digest,sg_sha256:digests[pins[2][0]].verified};
out.integrity=digests;
console.log(JSON.stringify(out));
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)try{main()}catch(e){const category=e instanceof VerificationError?'VERIFICATION_REJECTED':e instanceof InvalidArtifact||e instanceof SyntaxError||e instanceof TypeError?'INVALID_ARTIFACT':'OPERATIONAL_FAILURE';console.error(JSON.stringify({result:'FAIL',category}));process.exitCode=category==='VERIFICATION_REJECTED'?2:category==='INVALID_ARTIFACT'?3:4;}
