'use strict';
// Standalone check. Enumerate all 4-subsets and each dual row orbit explicitly.
// No optimizer and no use of a calculated optimal value.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const assert=require('node:assert/strict');
const input=fs.readFileSync(path.join(__dirname,'187-pairs.json'));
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
// Derive the coefficients directly by multiplying the four linear factors on each A.
const words=four.map(T=>{
 const table=new Map();
 function go(j,s){
   if(j===4){
     const k=[...s].sort().join('');table.set(k,(table.get(k)||0)+1);return;
   }
   for(let k=T[j]+1;k<=8;k++)go(j+1,s+k);
 }
 go(0,'');return table;
});
const value=(i,k)=>BigInt(words[i].get(k)||0);
const stat={paired:0,rows:0,expandedRows:0,inequalities:0,tightPlanes:0,objectives:0};
const fact=n=>n<2?1:n*fact(n-1);
// Doubled coefficient of g in (2b+3p)*T^3 + (x+2y+2z)*(b+3p)*T^2/2.
function multiplier(g){
 const n=Array(9).fill(0);for(const i of g)n[+i]++;
 const special=n[1]+n[2]+n[3];
 if(special>1||n[4]||n[5])return 0;
 const d=fact(n[6])*fact(n[7])*fact(n[8]);
 const c=special?(n[1]+2*n[2]+2*n[3])*(n[7]+3*n[8])*2:(4*n[7]+6*n[8])*6;
 assert.equal(c%d,0);return c/d;
}
function check(s,g,m){
 const word=s+'_'+g,arr=Array.from(s+g,Number).sort(),cert=payload[word];
 assert(Array.isArray(cert)&&cert.length===2,word);
 const den=posnum(cert[0]);
 const W=four.map((T,i)=>2n*value(i,g)+BigInt(m)*value(i,s));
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
 stat.paired++;
}
for(let i=0;i<70;i++)assert.equal(value(i,'2277'),value(i,'1277'));
for(let a=1;a<=8;a++)for(let b=a;b<=8;b++)for(let c=b;c<=8;c++)for(let d=c;d<=8;d++){
 const g=[a,b,c,d].join(''),m=multiplier(g);
 if(m>0)for(const s of ['1277','1367','1377','2377'])check(s,g,m);
}
assert.equal(stat.paired,164);assert.equal(Object.keys(payload).length,164);
console.log(JSON.stringify({...stat,sha256:crypto.createHash('sha256').update(input).digest('hex')},null,2));
