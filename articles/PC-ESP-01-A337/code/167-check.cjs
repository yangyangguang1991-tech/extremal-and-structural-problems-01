'use strict';
const assert=require('node:assert/strict');
const read=file=>JSON.parse(require('node:fs').readFileSync(require('node:path').join(__dirname,file),'utf8'));
const family=read('167-family.json'),direct=read('167-results.json');
const sum=A=>A.reduce((s,v)=>s+v,0);
const gcd=(a,b)=>b?gcd(b,a%b):a;
const norm=(x,q)=>Math.min(x%q,q-x%q);
const range=n=>Array.from({length:n},(_,i)=>i);
function zeroCheck(q,A,whole){
 const T=[0];
 for(const a of A)T.push(...T.map(x=>(x+a)%q));
 assert.equal(T.filter(x=>x===0).length,whole?2:1);
 assert.equal(sum(A)%q===0,whole);
}
const ten={};
for(let {q,A,X,single} of direct.results){
  zeroCheck(q,A,true);
  const U=A.filter(a=>gcd(q,a)===1),t=U.length;
  const C=range(t).map(i=>norm(2**i,q)).sort((a,b)=>a-b);
  assert.equal(new Set(C).size,t);assert.equal(norm(2**t,q),1);
  assert.deepEqual(U.map(x=>norm(x,q)).sort((a,b)=>a-b),C);
  assert.deepEqual(X,C);assert.ok(single);
  assert.ok(family.binary.some(([d,s])=>q===d&&s===t));
  ten[q]=(ten[q]||0)+1;
}
assert.deepEqual(ten,{'511':5,'513':12,'1023':1});
assert.equal(family.proper.length,1);
for(const {q,A} of family.proper){
  zeroCheck(q,A,false);assert.equal(q,25);assert.notEqual(sum(A)%5,0);
}
// Exact count vectors encoded in base 16. The left table has at most q^3
// vectors on the supplied inputs. Each right vector is checked against it.
function exclude({q,A}){
  zeroCheck(q,A,true);
  assert.equal(A[0],1);
  const c=sum(A)/q;
  assert.ok(A.length<16);
  const digit=range(q).map(i=>1n<<BigInt(4*i));
  const target=BigInt(c)*digit.reduce((s,x)=>s+x,0n)-1n;
  const V=A.slice(1).map(a=>range(q).map(r=>{
    let x=0n;
    for(let k=0;k<a;k++)x+=digit[(r+Math.floor(k*q/a))%q];
    let y=0n;
    for(let j=0;j<q;j++)if(a*(q+r-j)%q<a)y+=digit[j];
    assert.equal(x,y);
    return x;
  }));
  const cut=Math.floor(V.length/2),left=new Set();
  let n=0,h=0;
  function table(i,x){
    if(i===cut){left.add(x);n++;return}
    for(let v of V[i])table(i+1,x+v);
  }
  function check(i,x){
    if(i===V.length){assert.ok(!left.has(target-x),'exact match '+q+' '+A);h++;return}
    for(let v of V[i])check(i+1,x+v);
  }
  table(0,0n);check(cut,0n);
  assert.equal(n*h,q**(A.length-1));
  return {q,A,c,n,distinct:left.size,h,solutions:0};
}
const excluded=family.full.map(exclude);
assert.equal(excluded.length,18);
const extra=[11,43].map(q=>{
  const t=q===11?5:7;
  return exclude({q,A:range(t).map(i=>(((-2)**i)%q+q)%q).sort((a,b)=>a-b)});
});
// The short hand-check at q=11.
const support=(a,r)=>range(11).filter(j=>a*(r+11-j)%11<a);
const eleven=[];
for(let r of range(11))for(let s of range(11)){
 const v=range(11).map(j=>[support(4,0),support(5,r),support(3,s)].filter(X=>X.includes(j)).length);
 const D=range(11).filter(j=>v[j]===2);
 if(Math.max(...v)>2||D.length>2)continue;
 assert.equal(D.length,2);
 const distance=norm(D[1]-D[0],11);assert.notEqual(distance,5);
 eleven.push({r,s,distance});
}
const standard=[];
for(let m=3;m<=10;m++){
  const q=2**m-1;
  const free=new Uint8Array(q).fill(1),shifts=[];
  for(let i=0;i<m;i++){
    const a=2**(m-i-1),choices=[];
    for(let r=0;r<(i?q:1);r++){
      const pos=range(a).map(k=>(r+Math.floor(k*q/a))%q);
      if(pos.every(j=>free[j]))choices.push([r,pos]);
    }
    assert.equal(choices.length,1);
    const [r,pos]=choices[0];
    assert.equal(r,(q+1-2**i)%q);
    shifts.push(r);for(let j of pos)free[j]=0;
  }
  assert.ok(free.every(v=>v===0));
  standard.push({m,q,shifts});
}
const smallOrbit=[];
for(let s=3;s<=5;s++)for(let q of [2**s-1,2**s+1]){
  const unused=new Set(range((q+1)/2).filter(a=>gcd(a,q)===1));
  const cycles=[];
  while(unused.size){
    const first=unused.values().next().value,C=[];
    let a=first;
    do{assert.ok(unused.delete(a));C.push(a);a=norm(2*a,q)}while(a!==first);
    assert.equal(C.length,s);
    if(first===1)continue;
    let n=0n,d=1n;
    for(let r of C){
      const v=BigInt(r*(3*q*q-5*r*r));
      n=n*v+d*BigInt(3*q*q);d*=v;
    }
    assert.ok(n<d);
    cycles.push({C,strictThousandths:Number(1000n*n/d+1n)});
  }
  smallOrbit.push({q,s,cycles});
}
assert.deepEqual(smallOrbit.flatMap(x=>x.cycles.map(y=>y.strictThousandths)),[995,892,684,687]);
// Test the signed subset interval and the final sign obstruction on all 29
// single-orbit pairs from the all-length computation.
const binaryCases=[];
for(const [q,t] of family.binary){
  const P=2**t-1,counts={q,t,proper:0,full:0,kept:0};
  assert.equal(norm(2**t,q),1);
  for(let N=0;N<=P;N+=2){
    const A=range(t).map(i=>((N&(1<<i)?-1:1)*2**i%q+q)%q);
    const T=[0];
    for(let a of A)T.push(...T.map(y=>(y+a)%q));
    const multiples=T.filter(x=>!x).length;
    assert.equal(multiples,1+Math.floor(N/q)+Math.floor((P-N)/q));
    if(multiples===1)counts.proper++;
    else if(multiples===2&&sum(A)%q===0)counts.full++;
    else continue;
    assert.ok(q===P||q===P+2||3*q===P+2);
    if(q===P+2)continue;
    if(3*q===P+2){
      assert.equal(N,q-1);
      assert.ok(q===11||q>=43);continue;
    }
    if(A.some(a=>!A.includes(2*a%q)))continue;
    assert.equal(N,0);counts.kept++;
  }
  assert.equal(counts.kept,Number(q===P));binaryCases.push(counts);
}
console.log(JSON.stringify({ten,excluded,extra,eleven,standard,smallOrbit,binaryCases},null,2));
