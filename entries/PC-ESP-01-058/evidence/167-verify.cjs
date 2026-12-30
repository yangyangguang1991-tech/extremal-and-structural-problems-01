'use strict';
// Necessary conditions at a maximal period, for ten Beatty sets.
// Use raw integer representatives 1..(q-1)/2 for unsigned inverse classes.
const assert=require('node:assert/strict');
const M=100000;
const gcd=(x,y)=>y?gcd(y,x%y):x;
const stats={small:[],gap:0,periods:0,bases:0,branches:0,rows:0,classes:0,completions:0,minimal:0};
const cycles=new Map();
for(let q=20;q<=65;q++)cycles.set(q,new Set(['1']));
function generate(P){
 const h=P.length-1,p=P[h];
 if(h>=4)for(const z of [p-1,p+1])for(let i=1;i*i<=z;i++)if(z%i===0)for(const q of [i,z/i]){
   if(q<66)continue;
   const C=P.slice(0,h).map(v=>Math.min(v%q,q-v%q)).sort((a,b)=>a-b);
   if(new Set(C).size!==h)continue;
   if(!cycles.has(q))cycles.set(q,new Set());
   cycles.get(q).add(C.join(','));
 }
 if(h<10)for(const f of [2,3,4])generate(P.concat(p*f));
}
generate([1]);
stats.periods=cycles.size;
function data(q){
 const W=new Int32Array(q),inv=new Int32Array(q),classes=[],non=[],Q=BigInt(q)**2n;
 for(let r=1;r*2<=q;r++){
   let d=BigInt(r)*(3n*Q-5n*BigInt(r*r));
   let v=Number((300000n*Q+d-1n)/d);
   W[q-r]=W[r]=r===1?v:Math.min(v,W[r-1]);
 }
 for(let a=1;a<q;a++){
   if(inv[a]===0){
     let b=q,c=a,x=0,y=1;
     while(c){let k=Math.floor(b/c);[x,y]=[y,x-k*y];[b,c]=[c,b-k*c]}
     if(b===1){let i=(x+q)%q;assert.equal(a*i%q,1);inv[a]=i;inv[i]=a}
   }
   if(!inv[a])non.push(a);
   else if(2*a<q)classes.push(a);
 }
 function score(R,a){
   let s=0;for(const b of R)if(a!==b)s+=W[b*inv[a]%q];return s;
 }
 return {W,inv,classes,non,score};
}
// For t=3..5 first exclude large periods by a rational majorant.
for(const t of [3,4,5]){
 const B=[0,0,0,7,17,33][t],f=t===3?1:2;
 assert.ok(f**t+1<=B);
 const {W}=data(B+1);
 let high=0;for(let i=1;i<t;i++)high+=W[f+i];assert.ok(high<M);
 const ds=[];
 for(let q=3;q<=B;q++){
   const {classes,score}=data(q);
   const R=[1];let ok=0;
   function tiny(k){
     if(R.length===t){if(R.every(a=>score(R,a)>=M))ok++;return}
     for(let j=k;j<classes.length;j++){R.push(classes[j]);tiny(j+1);R.pop()}
   }
   tiny(1);if(ok)ds.push([q,ok]);
 }
 stats.small.push([t,ds]);
}
assert.deepEqual(stats.small,[[3,[[7,1]]],[4,[[11,4],[15,1]]],[5,[[11,1],[13,5],[31,1]]]]);
// Gap lemma. If 2,3,4 are all absent, every other unsigned class is at least 5.
for(let q=66;q<576;q++){
 const {classes,W,score}=data(q),D=classes.filter(a=>a>=5),R=[1];
 function gap(k,v){
   if(v>=M){stats.gap++;assert.ok(R.some(a=>score(R,a)<M))}
   if(R.length===10)return;
   for(let j=k;j<D.length;j++){
     let u=v;for(let i=j;i<j+10-R.length&&i<D.length;i++)u+=W[D[i]];
     if(u<M)break;
     R.push(D[j]);gap(j+1,v+W[D[j]]);R.pop();
   }
 }
 gap(0,0);
}
const results=[],passByQ=[];
const bounds=[0,0,0,7,17,33,730,2188,65537,262145,1048577];
function scan(q){
 const {classes,W,inv,non,score}=data(q);
 const abs=x=>Math.min(x,q-x);
 const bases=new Set(),seen=new Set(),survivors=new Set();
 const counts={q,rows:0,classes:0,completions:0,minimal:0};
 function submit(R){
   const t=R.length;
   let key;
   for(const a of R){
     const f=R.map(x=>abs(inv[a]*x%q)).sort((x,y)=>x-y).join(',');
     if(key===undefined||f<key)key=f;
   }
   if(seen.has(key))return;
   seen.add(key);stats.classes++;counts.classes++;
   const A=[1],sub=[0,1];
   // All subset sums are maintained. A zero sum is allowed only on the full set.
   function put(a){
     const n=sub.length;
     for(let i=0;i<n;i++){
       const y=(sub[i]+a)%q;
       if(!y){sub.length=n;return false}
       sub.push(y);
     }
     A.push(a);return true;
   }
   function undo(){A.pop();sub.length/=2}
   function accept(){
     stats.minimal++;counts.minimal++;
     const code=A.slice(0,t).map(x=>A.map(b=>inv[x]*b%q).sort((x,y)=>x-y).join(',')).sort()[0];
     if(survivors.has(code))return;
     survivors.add(code);
     const B=code.split(',').map(Number),X=B.filter(x=>inv[x]).map(x=>abs(inv[x])).sort((x,y)=>x-y);
     const closed=X.every(x=>X.includes(abs(2*x%q)));
     const orbit=[1];while(orbit.length<t)orbit.push(abs(2*orbit[orbit.length-1]%q));
     const single=closed&&new Set(orbit).size===t&&orbit.every(x=>X.includes(x));
     results.push({q,A:B,X,single});
   }
   function fill(start){
     const l=A.length;
     if(l===9){
       const a=(q-sub[sub.length-1])%q;
       if(!a)return;
       if(t===10){const b=inv[R[l]];if(a!==b&&a!==q-b)return}
       else if(inv[a]||a<=start)return;
       stats.completions++;counts.completions++;
       for(let j=0;j<sub.length-1;j++)if((sub[j]+a)%q===0)return;
       A.push(a);accept();A.pop();return;
     }
     if(l<t){
       const b=inv[R[l]];
       for(const a of [b,q-b])if(put(a)){fill(0);undo()}
     }else{
       for(const a of non)if(a>start&&put(a)){fill(a);undo()}
     }
   }
   fill(0);
 }
 for(const tag of cycles.get(q)){
   const C=tag.split(',').map(Number);
   let base,top=Infinity;
   for(const a of C){
     const val=score(C,a);
     if(val<top){top=val;base=C.map(x=>abs(inv[a]*x%q)).sort((x,y)=>x-y)}
   }
   const key=base.join(',');if(bases.has(key))continue;
   bases.add(key);stats.bases++;
   const R=base.slice();
   // Ordered completion. The base has a distinguished first row.
   const choices=R.length===10?[]:classes.filter(x=>!R.includes(x));
   function grow(j,v){
     stats.branches++;
     let n=R.length;
     if(n>=6&&q<=bounds[n]&&10-n<=non.length&&v>=M){
       stats.rows++;counts.rows++;
       let ok=true;
       for(let i=n-1;i>0;i--)if(score(R,R[i])<M){ok=false;break}
       if(ok)submit(R);
     }
     if(n===10)return;
     for(let k=j;k<choices.length;k++){
       let u=v;
       for(let i=k;i<choices.length&&i<k+10-n;i++)u+=W[choices[i]];
       if(u<M)break;
       const x=choices[k];R.push(x);grow(k+1,v+W[x]);R.pop();
     }
   }
   grow(0,top);
 }
 if(counts.classes)passByQ.push(counts);
 if(process.env.PROGRESS&&(q<100||counts.classes||q>300000))console.error(q,stats.branches,stats.classes,stats.minimal,results.length);
}
for(let q of [...cycles.keys()].sort((a,b)=>a-b))scan(q);
console.log(JSON.stringify({stats,passByQ,results},null,2));
