'use strict';
// Necessary conditions at a maximal period, for a maximal period appearing at most ten times.
// Use raw integer representatives 1..(q-1)/2 for unsigned inverse classes.
const assert=require('node:assert/strict');
const M=100000;
const stats={gap:0,periods:0,bases:0,branches:0,rows:0,classes:0,proper:0,whole:0};
const cycles=new Map();
for(let q=3;q<=65;q++)cycles.set(q,new Set(['1']));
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
const full=new Map(),proper=new Map(),binary=[],passByQ=[];
function scan(q){
 const {classes,W,inv,non,score}=data(q);
 const abs=x=>Math.min(x,q-x);
 const bases=new Set(),seen=new Set();
 const counts={q,rows:0,classes:0,proper:0,whole:0};
 function submit(R){
   const t=R.length;
   let key;
   for(const a of R){
     const f=R.map(x=>abs(inv[a]*x%q)).sort((x,y)=>x-y).join(',');
     if(key===undefined||f<key)key=f;
   }
   if(seen.has(key))return;
   seen.add(key);stats.classes++;counts.classes++;
   // A single doubling cycle is treated in the proof for arbitrary t.
   const orbit=new Set();let z=1;
   while(R.includes(z)&&!orbit.has(z)){orbit.add(z);z=abs(2*z%q)}
   if(z===1&&orbit.size===t){binary.push([q,t]);return}
   const A=[1],sub=[0,1];
   function signs(k){
     if(k===t){
       const sum=sub[sub.length-1];
       // A prime period has no nonconstant proper-period signals.
       if(sum!==0&&!non.length)return;
       const B=A.map(x=>A.map(a=>a*inv[x]%q).sort((p,r)=>p-r).join(',')).sort()[0];
       const T=sum?proper:full;
       T.set(q+':'+B,{q,A:B.split(',').map(Number)});
       if(sum){stats.proper++;counts.proper++}else{stats.whole++;counts.whole++}
       return;
     }
     const v=inv[R[k]],n=sub.length;
     for(const a of [v,q-v]){
       let ok=true;
       for(let j=0;j<n;j++){
          const r=(a+sub[j])%q;
          if(r===0&&(k<t-1||j<n-1)){ok=false;break}
          sub.push(r);
       }
       if(ok){A.push(a);signs(k+1);A.pop()}
       sub.length=n;
     }
   }
   signs(1);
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
     if(n>=3&&v>=M){
       stats.rows++;counts.rows++;
       let ok=true;
       for(let i=n-1;i>0;i--)if(score(R,R[i])<M){ok=false;break}
       if(ok)submit(R);
     }
     if(n===10)return;
     if(n>=7&&q>65){for(let a of R){if(score(R,a)+(10-n)*W[2]<M)return}}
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
 if(process.env.PROGRESS&&(q<100||counts.classes||q>300000))console.error(q,stats.branches,stats.classes,stats.proper,stats.whole);
}
for(let q of [...cycles.keys()].sort((a,b)=>a-b))scan(q);
console.log(JSON.stringify({stats,passByQ,binary,proper:[...proper.values()],full:[...full.values()]},null,2));
