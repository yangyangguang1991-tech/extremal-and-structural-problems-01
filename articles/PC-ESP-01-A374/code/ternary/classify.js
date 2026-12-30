'use strict';
// Stable across system languages and ICU versions.
function ordinal(a,b){ return a<b ? -1 : a>b ? 1 : 0; }
const fs=require('fs'),assert=require('assert/strict'),{gcd,comb,det,rank,dot,phi,rays,circ,fibre}=require('./generate.js');
const bits=x=>[...Array(9).keys()].filter(i=>x>>i&1);
const ALL=511,maskInfo=[];
for(let mask=0;mask<=ALL;mask++){let x=bits(mask),E=null;if(x.length>=5)comb(x.length,5,S=>{if(!E){let b=S.map(i=>x[i]),d=det(b.map(i=>phi[i]));if(d){assert.equal(Math.abs(d),1);E=b}}});
 if(!E){maskInfo.push(null);continue}
 let A=E.map(i=>phi[i]),d=det(A),inv=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>(i+j)%2?-det(A.filter((_,k)=>k!==j).map(r=>r.filter((_,k)=>k!==i)))/d:det(A.filter((_,k)=>k!==j).map(r=>r.filter((_,k)=>k!==i)))/d));
 let free=x.filter(i=>!E.includes(i)),eq=free.map(i=>{let u=Array(9).fill(0);u[i]=1;E.forEach((v,j)=>u[v]=-phi[i].reduce((s,z,k)=>s+z*inv[k][j],0));assert(phi[0]);return u});maskInfo.push({E,free,eq})
}
function isfacet(C){let T=ALL;for(let z of C){if(z.length<2)return null;T&=z.reduce((s,x)=>s|x,0)}if(!maskInfo[T])return null;let g=maskInfo[T].free,k=g.length,m=C.length;if(!k)return null;let rows=[];
 for(let j=0;j<m;j++)for(let c of C[j]){let a=maskInfo[c&T];if(!a)return null;for(let r of a.eq){let z=Array(m*k).fill(0);for(let l=0;l<k;l++)z[j*k+l]=r[g[l]];rows.push(z)}}
 for(let l=0;l<k;l++){let z=Array(m*k).fill(0);for(let j=0;j<m;j++)z[j*k+l]=1;rows.push(z)}
 if(rows.length<m*k-1)return null;if(rank(rows)!==m*k-1)return null;return T}
function perm(a){return !a.length?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(b=>[x,...b]))}
const ps=perm([0,1,2]),maps=[];for(let a of ps)for(let b of ps)for(let sw of [false,true])maps.push([...Array(9).keys()].map(i=>sw?3*a[i%3]+b[Math.floor(i/3)]:3*a[Math.floor(i/3)]+b[i%3]));
const cmp=(a,b)=>{for(let i=0;i<Math.min(a.length,b.length);i++)if(a[i]!==b[i])return a[i]-b[i];return a.length-b.length};
function key(P){let best=null,Bbest=null,pbest=null;
 for(let map of maps){let p=Array(9).fill(0),Z=P.map(G=>{let q=G.map(v=>map.map(i=>v[i])).sort(cmp),r=q[0];p=p.map((x,i)=>x-r[i]);return q.map(v=>v.map((x,i)=>x-r[i]))});
 Z.sort((a,b)=>a.length-b.length||cmp(a.flat(),b.flat()));let g=p.reduce(gcd,0);for(let q of Z)g=q.flat().reduce(gcd,g);assert(g>0);if(g!==1){p=p.map(x=>x/g);Z=Z.map(q=>q.map(v=>v.map(x=>x/g)))}
 let val=[...p,...Z.map(q=>q.length),...Z.flat(2)];if(best===null||cmp(val,best)<0){best=val;Bbest=Z;pbest=p}}
 return {key:best.join(','),P:Bbest,p:pbest}}
function part(n,fn,a=[],k=0){if(n===0){if(k>=2)fn(a,k);return}for(let i=0;i<=k;i++)part(n-1,fn,[...a,i],Math.max(k,i+1))}
const seen=new Set(),complete=new Map();let grouped=0,ranktests=0,completeL=0;
for(let source of circ){let {S,w}=source;part(S.length,(a,m)=>{let B=Array.from({length:m},()=>Array(4).fill(0));for(let i=0;i<S.length;i++)for(let j=0;j<4;j++)B[a[i]][j]+=w[i]*rays[S[i]][j];
 if(B.some(r=>!r.some(x=>x)))return;grouped++;
 // Normalize ordered height tuple up to positive scale, and group permutations; label transformations are handled after contact test.
 let g=B.flat().reduce(gcd,0);B=B.map(r=>r.map(x=>x/g)).sort(cmp);let code=B.flat().join(',');if(seen.has(code))return;seen.add(code);ranktests++;
 let data=B.map(r=>fibre(r));if(!isfacet(data.map(q=>q.cells)))return;completeL++;
 let K=key(data.map(q=>q.planes));if(!complete.has(K.key))complete.set(K.key,{K,data,source,partition:a});
})}
console.log('group partitions',grouped,'distinct labelled tuples',ranktests,'complete labelled',completeL,'complete physical',complete.size);
let result=new Map(),deletiontests=0,deletedfacets=0;
for(let {K,data,source,partition} of complete.values()){
 let opts=data.map(q=>[...Array((1<<q.cells.length)-1).keys()].map(x=>x+1).filter(x=>{let n=0;for(;x;x&=x-1)n++;return n>=2}));
 function f(i,S){if(i===data.length){deletiontests++;let C=data.map((q,j)=>q.cells.filter((_,k)=>S[j]>>k&1));let T=isfacet(C);if(T===null)return;deletedfacets++;let P=data.map((q,j)=>q.planes.filter((_,k)=>S[j]>>k&1)),R=key(P);if(!result.has(R.key))result.set(R.key,{...R,T,source,partition,subsets:S,heights:data.map(q=>q.r)});return}
  for(let x of opts[i])f(i+1,[...S,x])
 }f(0,[])
}
let out=[...result.values()].sort((a,b)=>a.P.length-b.P.length||cmp(a.P.map(q=>q.length),b.P.map(q=>q.length))||ordinal(a.key,b.key));
out.forEach((r,i)=>r.id=i+1);console.log('deletion tests',deletiontests,'facet accepted',deletedfacets,'physical',out.length);
let hist={};for(let r of out){let k=r.P.map(q=>q.length).join(',');hist[k]=(hist[k]||0)+1}console.log(hist);
fs.writeFileSync('catalogue.json',JSON.stringify(out,null,2));fs.writeFileSync('complete.json',JSON.stringify([...complete.values()],null,2));fs.writeFileSync('profile-counts.json',JSON.stringify(hist,null,2));
