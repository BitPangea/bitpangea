// Development-only exact rational containment prototype. No canonical API.
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
class Q {
 constructor(n,d=1n){if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);this.n=n/g;this.d=d/g}
 add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
 sub(b){return new Q(this.n*b.d-b.n*this.d,this.d*b.d)}
 mul(b){return new Q(this.n*b.n,this.d*b.d)}
 div(b){return new Q(this.n*b.d,this.d*b.n)}
 cmp(b){const v=this.n*b.d-b.n*this.d;return v<0n?-1:v>0n?1:0}
}
const q=x=>{if(typeof x!=="string"||!/^[-]?\d+(\/\d+)?$/.test(x))throw Error("invalid scalar");const [n,d="1"]=x.split("/");return new Q(BigInt(n),BigInt(d))};
const z=q("0"),o=q("1"),two=q("2"),h=q("1000000"),lo=q("-1000000");
const point=p=>{if(!Array.isArray(p)||p.length!==2)throw Error("invalid point");const r=p.map(q);if(r.some(x=>x.cmp(lo)<0||x.cmp(h)>0))throw Error("domain");return r};
const sub=(a,b)=>a.map((x,i)=>x.sub(b[i])),cross=(a,b)=>a[0].mul(b[1]).sub(a[1].mul(b[0])),eq=(a,b)=>a.every((x,i)=>!x.cmp(b[i]));
const min=(a,b)=>a.cmp(b)<0?a:b,max=(a,b)=>a.cmp(b)>0?a:b;
const on=(p,a,b)=>!cross(sub(p,a),sub(b,a)).cmp(z)&&p.every((x,i)=>x.cmp(min(a[i],b[i]))>=0&&x.cmp(max(a[i],b[i]))<=0);
function events(a,b,c,d){const v=sub(b,a),e=sub(d,c),w=sub(c,a),k=cross(v,e);if(k.cmp(z)){const t=cross(w,e).div(k),u=cross(w,v).div(k);return [t,u].every(x=>x.cmp(z)>=0&&x.cmp(o)<=0)?[t]:[]}if(cross(w,v).cmp(z))return [];const j=v[0].cmp(z)?0:1,t=c[j].sub(a[j]).div(v[j]),u=d[j].sub(a[j]).div(v[j]),l=max(z,min(t,u)),r=min(o,max(t,u));return l.cmp(r)<=0?[l,r]:[]}
function polygon(raw){if(!Array.isArray(raw)||raw.length<3)throw Error("polygon");const p=raw.map(point),n=p.length;let area=z;for(let i=0;i<n;i++){const j=(i+1)%n;if(eq(p[i],p[j]))throw Error("edge");area=area.add(cross(p[i],p[j]));for(let k=i+1;k<n;k++)if(eq(p[i],p[k]))throw Error("duplicate")}if(!area.cmp(z))throw Error("area");for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const e=events(p[i],p[(i+1)%n],p[j],p[(j+1)%n]);const adjacent=j===i+1||(i===0&&j===n-1);if(!adjacent&&e.length)throw Error("self contact");if(adjacent&&(!e.length||e.some(t=>t.cmp(j===i+1?o:z))))throw Error("adjacent overlap")}return p}
function classify(x,p){let inside=false;for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length];if(on(x,a,b))return "BOUNDARY";if((a[1].cmp(x[1])>0)!==(b[1].cmp(x[1])>0)){const at=a[0].add(x[1].sub(a[1]).mul(b[0].sub(a[0])).div(b[1].sub(a[1])));if(at.cmp(x[0])>0)inside=!inside}}return inside?"INTERIOR":"EXTERIOR"}
function evaluate(rawA,rawB,rawP){let a,b,p;try{a=point(rawA);b=point(rawB);if(eq(a,b))throw Error("zero segment");p=polygon(rawP)}catch(e){return "INVALID"}const t=[z,o];for(let i=0;i<p.length;i++)t.push(...events(a,b,p[i],p[(i+1)%p.length]));t.sort((a,b)=>a.cmp(b));const u=t.filter((x,i)=>!i||x.cmp(t[i-1]));const samples=[...u];for(let i=1;i<u.length;i++)samples.push(u[i].add(u[i-1]).div(two));const v=sub(b,a);return samples.every(t=>classify(a.map((x,i)=>x.add(t.mul(v[i]))),p)!=="EXTERIOR")?"TRUE":"FALSE"}
const pts=a=>a.map(p=>p.map(String)), square=pts([[0,0],[6,0],[6,6],[0,6]]),notch=pts([[0,0],[6,0],[6,6],[4,6],[4,2],[2,2],[2,6],[0,6]]);
const fixtures=[
["inside",[1,1],[5,5],square,"TRUE"],["notch",[1,4],[5,4],notch,"FALSE"],["boundary",[0,0],[6,0],square,"TRUE"],["partial overlap",[-1,0],[3,0],square,"FALSE"],["tangent outside",[-1,1],[1,-1],square,"FALSE"],["vertex crossing",[-1,-1],[3,3],square,"FALSE"],["notch floor",[1,2],[5,2],notch,"TRUE"],["rational",["1/3","7/3"],["17/3","8/3"],notch,"FALSE"],["zero",[1,1],[1,1],square,"INVALID"],["domain",[1000001,1],[1,1],square,"INVALID"],["bowtie",[1,1],[2,2],pts([[0,0],[6,6],[0,6],[6,0]]),"INVALID"],["collinear vertex",[1,1],[5,5],pts([[0,0],[3,0],[6,0],[6,6],[0,6]]),"TRUE"],["backtrack",[1,1],[2,2],pts([[0,0],[6,0],[3,0],[6,6],[0,6]]),"INVALID"],["outside",[7,1],[8,2],square,"FALSE"],["vertical",[3,1],[3,5],notch,"FALSE"]];
const results=[];for(const [name,a,b,p,expected] of fixtures){for(const [suffix,x,y,r] of [["",a,b,p],[" reversed",b,a,p],[" polygon reversed",a,b,[...p].reverse()]]){const actual=evaluate(x.map(String),y.map(String),r);results.push({name:name+suffix,expected,actual});if(actual!==expected)throw Error(name+suffix+": "+actual)}} 
console.log(JSON.stringify(results,null,2));
