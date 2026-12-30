'use strict';
// Node.js, no dependencies. All pruning and equality tests are integer tests.
// Names A and B stand for directed light edges and unordered top pairs.
const assert = require('node:assert/strict');
const {orbits,wt,cyc} = (()=>{
function wt(x){let a=0;for(;x;x&=x-1)a++;return a}
function orbits(group){let ids=Array(128).fill(-1),reps=[];
for(let v=0;v<=127;v++)if(wt(v)<=3&&ids[v]<0){
 let id=reps.length;reps.push(v);ids[v]=id;let set=new Set([v]);for(let w of set)for(let g of group){
 let y=0;for(let i=0;i<7;i++)if(w>>i&1)y|=1<<g[i];ids[y]=id;set.add(y);
 }}
let A=Array.from({length:7},()=>[]),B=Array.from({length:7},()=>[]);
for(let i=0;i<7;i++)for(let x=0;x<128;x++)if(ids[x]>=0&&!(x>>i&1)){
 let y=x|1<<i;if(ids[y]>=0)A[i].push([ids[x],ids[y]]);
 else if(x<(127^y))B[i].push([ids[x],ids[127^y]]);
}return{ids,reps,A,B,n:reps.length}}
const cyc=[1,2,3,4,5,6,0];return{wt,orbits,cyc};
})();
const g=orbits([]),gc=orbits([cyc]);
assert.equal(g.n,64);
assert.deepEqual(gc.reps,[0,1,3,5,7,9,11,13,19,21]);
for(let i=0;i<7;i++){
 assert.equal(g.A[i].length,22);
 assert.equal(g.B[i].length,10);
}

// Try all cyclic initial fourth roots up to one common phase.
const starts=new Set();
for(let k=0;k<4**9;k++){
 const h=[0,...Array.from({length:9},(_,i)=>(k>>(2*i))&3)];
 let a=[0,0];
 for(let [x,y] of gc.A[0]){
   let d=h[y]-h[x];
   a[d&1]+=d&2?-1:1;
 }
 if(a[0]==10 && a[1]==10)starts.add(h.join(''));
}
assert.equal(starts.size,24);
const reps=['0010201110','0010211111','0011102111'];
const covered=new Set();
for(let s of reps){
 const a=[...s].map(Number);
 for(let k=1;k<7;k++)for(let flip=0;flip<2;flip++){
  let h=gc.reps.map(x=>{
   let y=0;
   for(let j=0;j<7;j++)if((x>>j)&1)y|=1<<((j*k)%7);
   let v=a[gc.ids[y]];
   return flip? (wt(x)-v)&3 : v;
  });
  covered.add(h.join(''));
 }
}
assert.deepEqual(covered,starts);

function checkGraph(h){
 // Contract every saturated edge. Between the ends of the negative
 // edge in direction i there are at least two positive edges of i.
 let c=g.reps.map((x,j)=>j);
 for(let e of g.A)for(let [x,y] of e){
  let d=h[y]-h[x];
  assert([0,1,2].includes(d));
  if(d==1){let a=c[x],b=c[y];c=c.map(t=>t==b?a:t)}
 }
 for(let e of g.A){
  let D=k=>e.filter(([x,y])=>h[y]-h[x]==k);
  assert.equal(D(0).length,11);
  assert.equal(D(1).length,10);
  assert.equal(D(2).length,1);
  const [[x,y]]=D(2);
  let v=c[x],w=c[y];
  assert(D(0).filter(([p,q])=>(c[p]==v&&c[q]==w)||(c[p]==w&&c[q]==v)).length>=2);
 }
}

// At z=1 match two partial 14-vectors. The hash is only a bucket index.
// All collisions are kept, and exact vectors are compared afterwards.
const atOne=(h,g)=>{
 let {n,A,B}=g;
 let D=Array.from({length:n},()=>Array(14).fill(0)),b=Array(14).fill(0);
 for(let i=0;i<7;i++)for(let [x,y] of B[i]){
   let s=(h[x]+h[y])&3,k=i*2+(s&1),v=s&2?-1:1;
   D[x][k]+=v;D[y][k]+=v;b[k]+=v;
 }
 let L=Array.from({length:n},(_,i)=>i).filter(i=>D[i].some(x=>x));
 assert.equal(L.length,35);
 let a=L.slice(0,17),c=L.slice(17),u=b.map(x=>0),M=new Map(),ok=0,rec=[];
 let hash=()=>{let t=0;for(let z of u)t=Math.imul(56347,t)+z|0;return t};
 function collect(v,i,k){
  if(i===v.length){
   let z=hash();
   if(v===a){if(!M.has(z))M.set(z,[]);M.get(z).push(k)}
   else if(M.has(z))for(let j of M.get(z)){
     let l=Array(n).fill(0);
     for(let t=0;t<a.length;t++)l[a[t]]=j>>t&1;
     for(let t=0;t<c.length;t++)l[c[t]]=k>>t&1;
     if(b.some((e,t)=>L.reduce((w,x)=>w+D[x][t]*l[x],0)!=e))continue;
     ++ok;
     rec.push(l);
   }
   return;
  }
  collect(v,i+1,k);let d=D[v[i]],s=v===a?1:-1;
  for(let t=0;t<14;t++)u[t]+=s*d[t];
  collect(v,i+1,k|1<<i);
  for(let t=0;t<14;t++)u[t]-=s*d[t];
 }
 collect(a,0,0);u=b.slice();collect(c,0,0);return {ok,rec};
};

// Identify shifts and reflections of the stations and parity complements.
const representatives=(g,wt,rec)=>{
 let top=g.reps.map((x,i)=>wt(x)==3?i:-1).filter(i=>i>=0),canon=new Map();
 let perms=[];for(let s=0;s<7;s++)for(let d of [1,-1])perms.push(top.map(j=>{let x=g.reps[j],y=0;for(let i=0;i<7;i++)if(x>>i&1)y|=1<<((7+s+d*i)%7);return g.ids[y]}));
 for(let l of rec){let key='';for(let p of perms)for(let f of [0,1]){let z=p.map(x=>l[x]^f).join('');if(!key||z<key)key=z}if(!canon.has(key))canon.set(key,l)}
 return [...canon.values()]
};

// Solve a binary affine system. Each BigInt is a row of 64 bits.
const gf2=(eq,n=64)=>{
 let piv=[],m=eq.map(([A,b])=>[A.reduce((a,k)=>a^(1n<<BigInt(k)),0n),b&1]);
 let mask=(1n<<BigInt(n))-1n;
 for(let i=0;i<m.length;i++){
   let [a,b]=m[i];
   if(!a){if(b)return null;continue}
   let t=a&-a;piv.push([i,t]);mask^=t;
   for(let k=0;k<m.length;k++)if(k!=i&&(m[k][0]&t)){m[k][0]^=a;m[k][1]^=b}
 }
 let base=0n,vec=[];for(let [i,t]of piv)if(m[i][1])base|=t;
 while(mask){let t=mask&-mask,u=t;mask^=t;for(let [i,r]of piv)if(t&m[i][0])u|=r;vec.push(u)}
 return [base,vec]
};

// At z=i the second bits obey 28 signed sums. Reduce mod 4 first.
// The recursive walk visits each translate of the binary nullspace once.
const atI=(g,wt,h,p,gf,check)=>{
 let top=g.reps.map((x,i)=>wt(x)==3?i:-1).filter(i=>i>=0),j0=top.find(j=>!p[j]),j1=top.find(j=>p[j]);
 let E=Array.from({length:28},()=>[]),eq=[];
 for(let i=0;i<7;i++)for(let [x,y]of g.B[i]){
   let m=4*i+2*((h[x]+h[y])&1)+(p[x]^p[y]),w=((h[x]+h[y])&2?-1:1)*(p[x]&p[y]?-1:1);
   E[m].push([x,y,w]);
 }
 for(let j=0;j<g.n;j++)if(!top.includes(j)||j==j0||j==j1)eq.push([[j],0]);
 if(E.some(row=>row.length%2))return {cnt:0,num:0};
 for(let r of E)if(r.length)eq.push([r.flatMap(([x,y])=>[x,y]),r.reduce((a,t)=>a+t[2],0)>>1]);
 let sol=gf(eq,g.n);if(!sol)return {cnt:0,num:0};
 let [base,vec]=sol,N=1<<vec.length,num=0;
 assert(vec.length<30);
 let expand=x=>top.filter(i=>x>>BigInt(i)&1n),l=p.slice(),V=vec.map(expand);
 for(let j of expand(base))l[j]^=2;
 let data=E.filter(e=>e.length).map(e=>e.flat());
 function visit(i){
   if(i===V.length){
     for(let t=0;t<data.length;t++){let e=data[t],z=0;for(let j=0;j<e.length;j+=3)z+=((l[e[j]]^l[e[j+1]])&2)?-e[j+2]:e[j+2];if(z)return}
     num++;check(l);return
   }
   visit(i+1);
   for(let j of V[i])l[j]^=2;
   visit(i+1)
 }
 visit(0);return{cnt:N,num};
};

// Extend from triples to pairs, singletons, and the empty set.
const lower=(g,wt,h,r)=>{
 let n=0,v=0,num=0,used=0,ans=0;
 let sing=Array.from({length:7},(_,i)=>g.ids[1<<i]);
 let II=g.A.map(e=>e.filter(([x,y])=>wt(g.reps[x])==2&&((h[y]-h[x])&1)).flat()),RR=g.A.map(e=>e.filter(([x,y])=>!((h[y]-h[x])&1)).flatMap(([x,y])=>[x,y,h[y]-h[x]==2?-1:1]));
 let pairs=g.reps.map((x,j)=>wt(x)==2?{j,x,out:g.A.flatMap((A,i)=>A.filter(([u,w])=>u===j).map(([u,w])=>[w,i,h[w]-h[u]])),opts:[],b:0}:null).filter(o=>o);
 let B=pairs.filter(a=>a.out.some(e=>e[2]==2)),F=pairs.filter(a=>!B.includes(a));

 let adj=g.A.map(e=>e.filter(([x,y])=>wt(g.reps[x])==1&&h[y]-h[x]==1).flat());
 let l,seq;
 // The seven singleton slopes enter the imaginary derivative linearly mod 4.
 // A base-4 table lists every preimage, including all kernel translates.
 let table=Array.from({length:16384},()=>[]);
 for(let k=0;k<16384;k++){
    let y=0;
    for(let i=0;i<7;i++){
     let w=adj[i],t=0;
     for(let j=0;j<w.length;j+=2)t+=k>>(2*sing.indexOf(w[j]))&3;
     y|=(t&3)<<(2*i)
    }
    table[y].push(k)
 }
 // With all pairs assigned, use the table, then the real derivative
 // in direction zero to recover the empty-set entry.
 function test(){
   v++;
   let val=0;
   for(let i=0;i<7;i++){
    let q=II[i],a=adj[i],z=0;
    for(let k=1;k<a.length;k+=2)z+=l[a[k]];
    for(let k=0;k<q.length;k+=2)z+=l[q[k+1]]-l[q[k]];
    val|=(z&3)<<(2*i)
   }
   if(!table[val].length)return;
   n++;
   for(let w of table[val]){
    for(let j=0;j<7;j++)l[sing[j]]=w>>(2*j)&3;
    let ok=true;
    for(let i=0;i<7;i++){
      let q=RR[i],a=adj[i];
      for(let j=0;j<a.length;j+=2)if(((l[a[j+1]]-l[a[j]])&3)==2)ok=false;
      if(!ok)break;
      let u=0;for(let k=0;k<q.length;k+=3)u+=q[k+2]*(l[q[k+1]]-l[q[k]]);
      if(i==0)l[0]=(l[0]+u)&3; // u has coefficient -1 on l[0]
      else if(u&3){ok=false;break}
    }
    if(!ok)continue;
    num++;
    for(let i=0;i<7;i++){
     let y=0,p=0;
     for(let [a,b]of g.A[i]){
       let f=h[b]-h[a],c=(l[b]-l[a])&3;
       if(!c)continue;
       if(c==2){y+=(f==2?-1:1)}
       else if(f&1)p+=c==1?1:-1;
     }
     if(y||p){ok=false;break}
    }
    if(ok)ans++
   }
 }
 // P,N record sites with a real positive, respectively negative, d=2 mod 4.
 // T records sites at which the sole negative edge has been assigned.
 function go(z,P,N,T){
    if(z==21){test();return}
    let a=seq[z],t=T|a.b;
    for(let e=0;e<a.opts.length;e+=3){
     let p=a.opts[e+1],q=a.opts[e+2];
     if(p&P||((P|p)&t&~(N|q)))continue;
     l[a.j]=a.opts[e];go(z+1,p|P,q|N,t);
    }
 }
 assert.equal(B.length,7);
 for(let a of B)assert.equal(a.out.filter(e=>e[2]==2).length,1);
 outer:for(let x of r){
   l=x.slice();
   for(let a of pairs){
    a.opts.length=0;
    for(let t=0;t<4;t++){
     let p=0,q=0,bad=false;
     for(let [w,i,f]of a.out){
       if(f==2)a.b=1<<i;
       if(((l[w]-t)&3)==2){if(f&1){bad=true;break}if(f==2)q|=1<<i;else p|=1<<i}
     }
     if(!bad)a.opts.push(t,p,q);
    }
    if(!a.opts.length)continue outer;
   }
   used++;B.sort((a,b)=>a.opts.length-b.opts.length);F.sort((a,b)=>a.opts.length-b.opts.length);
   seq=B.concat(F);go(0,0,0,0);
 }
 return {used,v,n,num,ans}
};

const expected=[
 [2048,74,18688,768,344,3959218,3959218,6163,0],
 [3572,142,598016,10496,4246,175180,88423,4,0],
 [0,0,0,0,0,0,0,0,0]
];
for(let j=0;j<3;j++){
 let a=[...reps[j]].map(Number),h=g.reps.map(x=>a[gc.ids[x]]);
 checkGraph(h);
 const {rec}=atOne(h,g);
 if(j<2){
  for(let x of g.reps){
   let y=0;
   for(let i=0;i<7;i++)if(x>>i&1)y|=1<<((7-i)%7);
   assert.equal(h[g.ids[x]],h[g.ids[y]]);
  }
 }else assert.equal(rec.length,0);
 let patterns=representatives(g,wt,rec),r=[],cnt=0;
 for(let p of patterns)cnt+=atI(g,wt,h,p,gf2,l=>r.push(l.slice())).cnt;
 if(require.main!==module){
  // Supply raw top tuples to the optional cross-check in 159-audit.
  module.exports[j]=r.map(l=>g.reps.map((x,k)=>[x,l[k]])
    .filter(([x])=>wt(x)===3).map(([,y])=>y));
 }
 let {used,v,n,num,ans}=lower(g,wt,h,r);
 let row=[rec.length,patterns.length,cnt,r.length,used,v,n,num,ans];
 console.log(reps[j],row.join(' '));
 assert.deepEqual(row,expected[j]);
}
console.log('PASS: no cyclic fourth-root start with arbitrary affine slopes in the stated gauge.');
