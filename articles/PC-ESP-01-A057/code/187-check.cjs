'use strict';
// Standalone check. Enumerate all 4-subsets and each dual row orbit explicitly.
// No optimizer and no use of a calculated optimal value.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const assert=require('node:assert/strict');
const input=fs.readFileSync(path.join(__dirname,'187-dual.json'));
const payload=JSON.parse(input);
const full=[0,1,2,3,4,5,6,7];
const sets=[];
for(let s=0;s<256;s++)sets.push(full.filter(i=>(s>>i)&1));
const four=sets.filter(T=>T.length===4);
const refs=four.map(([a,b,c,d])=>(a^b^c^d)===0);
assert.equal(four.length,70);assert.equal(refs.filter(x=>x).length,14);
const all=[];
sets.forEach((T,m)=>{
 if(T.length===3||T.length===5)all.push([T.length===3?'T':'F',T,-1]);
 if(T.length===6)for(const i of T)all.push(['H',T,i]);
});
assert.equal(all.length,280);
function unpack(tag){
 const m=/^([TFH])([1-9][0-9]*)(?:\.([0-7]))?$/.exec(tag);assert(m);
 const a=sets[Number(m[2])],j=m[3]===undefined?-1:Number(m[3]);
 assert.ok(a);
 assert(all.some(([c,A,i])=>c===m[1]&&A===a&&j===i));return [m[1],a,j];
}
function profile([kind,S,j],seq){
 return [kind,...seq.map(k=>S.filter(i=>i<k).length),j<0?'*':seq.filter(k=>k<=j).length].join('/');
}
function used([type,S,i],T){
 return type==='T'?S.every(v=>T.includes(v)):T.every(v=>S.includes(v))&&(i===-1||T.includes(i));
}
const posnum=x=>{assert.match(x,/^[1-9]\d*$/);return BigInt(x);};
const gcd=(a,b)=>b?gcd(b,a%b):a;
function perms(A){
 if(!A.length)return [[]];
 return A.flatMap((a,i)=>perms(A.filter(x=>x!==a)).map(r=>[a,...r]));
}
const permutations=four.map(perms);
const extra=new Map([['1277',2],['1367',1],['1377',2],['2277',4],['2377',2]]);
function weight(k,S,i,kind){
 const word=S.join('');
 if(kind==='quartic'){
   // Count assignments to four distinguishable factors, including repeated endpoints.
   const n=permutations[i].filter(p=>p.every((v,j)=>v<S[j])).length;
   return BigInt(2*n+(extra.get(word)||0));
 }
 let den=1,num=1;
 for(const t of S){
   const group=t<=4?full.slice(0,t):full.slice(t);
   den*=group.length;
   num*=group.reduce((acc,h)=>acc+(k.includes(h)?1:-1),0)*(t<=4?1:-1);
 }
 return BigInt((['166','167'].includes(word)?9:7)*den-7*num);
}
const stat={quartic:0,cubic:0,rows:0,expandedRows:0,inequalities:0,tightPlanes:0,objectives:0};
function check(kind,arr){
 const word=arr.join(''),cert=payload[kind][word];assert(Array.isArray(cert)&&cert.length===2,word);
 const den=posnum(cert[0]);
 const W=four.map((T,i)=>weight(T,arr,i,kind));
 const right=W.reduce((s,x,i)=>s+(refs[i]?x:0n),0n);
 const families=new Map();
 for(let R of all){let p=profile(R,arr);if(!families.has(p))families.set(p,[]);families.get(p).push(R)}
 const terms=cert[1].map(([tag,n])=>[families.get(profile(unpack(tag),arr)),posnum(n)]);
 let lcm=1n;
 for(const [f] of terms){const z=BigInt(f.length);lcm=lcm*z/gcd(lcm,z);}
 const got=four.map(()=>0n);let rhs=0n;
 for(const [family,n] of terms){
    const multiplier=n*(lcm/BigInt(family.length));
    stat.rows++;
    for(const r of family){
       stat.expandedRows++;rhs+=(r[0]==='H'?2n:1n)*multiplier;
       four.forEach((T,i)=>{if(used(r,T))got[i]+=multiplier;});
    }
 }
 assert.equal(rhs,den*lcm*right,word);stat.objectives++;
 for(let i=0;i<70;i++){
   const target=den*lcm*W[i];
   assert(got[i]>=target,word+' '+four[i].join(''));
   stat.inequalities++;
   if(refs[i]){assert.equal(got[i],target);stat.tightPlanes++;}
 }
 stat[kind]++;
}
for(let a=1;a<=8;a++)for(let b=a;b<=8;b++)for(let c=b;c<=8;c++){
 if(c<=7)check('cubic',[a,b,c]);
 for(let d=c;d<=8;d++)check('quartic',[a,b,c,d]);
}
assert.equal(stat.quartic,330);assert.equal(stat.cubic,84);
assert.equal(Object.keys(payload.quartic).length,330);assert.equal(Object.keys(payload.cubic).length,84);
console.log(JSON.stringify({...stat,sha256:crypto.createHash('sha256').update(input).digest('hex')},null,2));
