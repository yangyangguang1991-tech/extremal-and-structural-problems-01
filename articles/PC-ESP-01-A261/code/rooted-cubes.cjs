'use strict';
// node rooted-cubes.cjs
// Independent finite audit on products of simplices and face truncations.
// Each maximal dual simplex (bit mask) encodes one vertex of the simple P.
const assert=require('node:assert/strict');
function bits(x){const a=[]; for(;x;x&=x-1)a.push(x&-x); return a;}
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;};
let seed=90215;
const pick=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed%n;};
function product(dims){
 let a=[0],n=0;
 for(const b of dims){
   const B=((1<<(b+1))-1)<<n;
   a=a.flatMap(v=>bits(B).map(h=>v|(B^h)));n+=b+1;
 }
 return {d:dims.reduce((s,x)=>s+x,0),n,a};
}
function cut(P,R){
 const a=[];
 for(const v of P.a){
  if((v&R)===R){for(const h of bits(R))a.push((v^h)|(1<<P.n));}
  else a.push(v);
 }
 return {d:P.d,n:P.n+1,a};
}
const choose=(n,k)=>{let v=1; for(let i=1;i<=k;i++)v=v*(n+1-i)/i;return v;};
const fact=n=>n>0?n*fact(n-1):1;
function graphCube(nodes,k,adj){
 if(nodes.length!==2**k)return false;
 const sets=new Set(nodes),start=nodes[0],neigh=adj.get(start).filter(v=>sets.has(v));
 assert.equal(neigh.length,k);
 function dist(v){
  const q=[v],z=new Map([[v,0]]);
  for(const u of q)for(const w of adj.get(u))if(sets.has(w)&&!z.has(w)){
    z.set(w,z.get(u)+1); q.push(w);
  }
  assert.equal(z.size,nodes.length);return z;
 }
 const a=dist(start),b=neigh.map(dist),coord=new Map();
 for(const u of nodes){
  let code=0;
  for(let i=0;i<k;i++)if(b[i].get(u)<a.get(u))code|=1<<i;
  coord.set(u,code);
 }
 if(new Set(coord.values()).size!==nodes.length)return false;
 for(const u of nodes)for(const w of adj.get(u))if(sets.has(w)&&pop(coord.get(u)^coord.get(w))!==1)return false;
 return true;
}
const out={minimal:0,squareOnly:0,examples:0,faces:0,incidences:0,exceptions:0,flag:0,cubes:0};
function audit({a,d,n},flag=false){
 assert(n<=30&&d<=8);
 assert.equal(a.length,new Set(a).size);
 const F=new Map(),adj=new Map(),entries=new Map(),opp=new Map();
 for(const v of a){
   assert.equal(pop(v),d);
   for(let s=v;;s=(s-1)&v){
     if(!F.has(s))F.set(s,[]);
     F.get(s).push(v);
     if(s===0)break;
   }
 }
 let L=0;
 for(const v of a){
   const ns=[],o=new Map(),r=new Map();
   for(const h of bits(v)){
     const pair=F.get(v^h);assert.equal(pair.length,2);
     const u=pair[0]^pair[1]^v;ns.push(u);
     const g=u&~v;assert.equal(pop(g),1);o.set(h,g);
     r.set(g,1+(r.get(g)||0));
   }
   L=Math.max(L,...r.values());adj.set(v,ns);opp.set(v,o);entries.set(v,new Map());
 }
 const sq=new Set();
 for(const [T,V] of F)if(d-pop(T)===2&&V.length===4)sq.add(T);
 const forbidden=new Map()
 for(const v of a){
   const ob=[]
   for(let m=v;m;m=(m-1)&v){
     const gs=bits(m).map(i=>opp.get(v).get(i))
     const A=(v^m)|gs.reduce((x,y)=>x|y,0)
     if(pop(A)===d&&!F.has(A))ob.push(m)
   }
   const minimal=ob.filter(S=>pop(S)>=3&&
     !ob.some(T=>T!==S&&(S&T)===T)&&
     bits(S).every(i=>bits(S).every(j=>j<=i||sq.has(v^i^j))))
   out.minimal+=minimal.length
   forbidden.set(v,minimal)
 }
 const f=Array(d+1).fill(0),exceptions=new Map();
 for(const [T,V] of F){
  const k=d-pop(T),N=pop(V.reduce((s,v)=>s|v,0)&~T);
  f[k]++;
  const cube=graphCube(V,k,adj);
  if(cube){assert.equal(N,2*k);out.cubes++;}
  let W=0,rhs=0;
  let scale=fact(2*k);while(scale%2===0)scale/=2;
  for(const v of V){
    const o=opp.get(v),S=bits(v^T),group=new Map();
    for(const h of S)group.set(o.get(h),1+(group.get(o.get(h))||0));
    const c=k-group.size;
    let den=1;
    for(const b of group.values())den*=b+1;
    const weight=scale*2**k/den;
    assert(Number.isSafeInteger(weight));
    W+=weight;assert(N>=2*k-c);
    const bad=N===2*k&&!cube&&!c;
    if(bad){
     let hit=0;
     for(const h of S)if(F.has(T|h|o.get(h))){hit=h;break;}
     assert(hit!==0);
     const newFace=T|hit,ext=F.get(newFace).reduce((u,w)=>u|w,0)&~v;
     let expected=0;
     for(const h of S)if(h!==hit)expected|=o.get(h);
     assert.equal(ext&~expected,o.get(hit));
     const map=entries.get(v);
     map.set(newFace,(map.get(newFace)||0)+1);
     assert(map.get(newFace)<=L);out.exceptions++;
     exceptions.set(k,(exceptions.get(k)||0)+1);
    }
    rhs+=2*c*weight+Number(bad)*scale;
    {
      let ok=true;
      for(const h of S)for(const g of S)if(h<g&&!sq.has(v^h^g))ok=false;
      if(ok&&!cube)out.squareOnly++
      if(flag)assert.equal(ok,cube)
      assert.equal(cube,ok&&!forbidden.get(v).some(K=>(K&(v^T))===K))
    }
  }
  assert(Number.isSafeInteger(W));assert(Number.isSafeInteger(rhs));
  assert(W>=scale*2**k);
  assert(rhs>=scale*2**k*(2*k+1-N-Number(cube)));
  out.faces++;out.incidences+=V.length;
 }
 for(let k=1;k<=d;k++){
   assert(2*k*f[k]>=(d-2*k+2)*f[k-1]);
   assert((exceptions.get(k)||0)<=L*choose(d,k-1)*a.length);
 }
 if(flag){assert.equal(L,1);out.flag++;}
 out.examples++;
}

audit(cut(product([2,1]),(1<<0)|(1<<1)|(1<<3)));
for(let d=2;d<=7;d++){
 for(let j=0;j<5;j++){
  let P=product(Array(d).fill(1));audit(P,true);
  for(let i=0;i<5;i++){
   const a=bits(P.a[pick(P.a.length)]),x=a.splice(pick(d),1)[0],y=a[pick(a.length)];
   P=cut(P,x|y);audit(P,true);
  }
 }
 for(let j=0;j<14;j++){
   let left=d,dims=[];
   while(left>0){const u=1+pick(left);dims.push(u);left-=u;}
   let P=product(dims);audit(P);
   for(let i=0;i<5;i++){
     const a=bits(P.a[pick(P.a.length)]),z=2+pick(d-1);
     let S=0;for(let h=0;h<z;h++)S|=a.splice(pick(a.length),1)[0];
     P=cut(P,S);audit(P);
   }
 }
}
assert(out.exceptions>0);console.log(out);
