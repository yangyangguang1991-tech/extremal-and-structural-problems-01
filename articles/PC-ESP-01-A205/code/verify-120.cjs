// Run with no arguments to cover all groups. Use 0 for lower bound and enumeration only.
// Arguments 6 0 100 select the first 100 groups of size six. Index ranges are half open.
'use strict'
const text = x => console.log(JSON.stringify(x))
function check(test, msg){if(!test)throw Error(msg)}
function lower(){
 const S=new Set()
 for(let a=0;a<7;a++)for(let b=0;b<7;b++)if(a||b){
  let w=[]
  for(let x=0;x<8;x++)w.push(((x===7?a:a*x+b)%7)**3%7)
  S.add(w.join(''))
 }
 const A=[...S], T=new Set()
 check(A.length===16,'row count for the lower bound')
 for(let i=1;i<A.length;i++)for(let j=0;j<i;j++){
  let p=[]
  for(let k=0;k<8;k++)if(A[i][k]===A[j][k])p.push(k)
  check(p.length<=3,'too many agreements in a pair')
  if(p.length===3)T.add(p.join(','))
 }
 check(T.size===56,'uncovered triple in eight columns')
 text(['eight-column lower bound',A.length,T.size])
}

function rows(type){
 let A=Array.from({length:3},(_,i)=>[0,...Array(7).fill(i)])
 if(type===4){A[0][1]=A[1][1]=A[2][1]=0}
 else for(let i=0;i<type;i++)for(let j=0;j<3;j++)A[j][1+i]=i===j?1:0
 return A
}
function agree(a,b){let s=0;for(let i=0;i<a.length;i++)s+=a[i]===b[i];return s}
let W=Array.from({length:6561},(_,v)=>Array.from({length:8},(_,i)=>Math.floor(v/3**i)%3))
function makeGroup(type,iter){
 let A=rows(type)
 let B=W.filter(w=>w[0]&&A.every(u=>agree(u,w)<=2))
 let S=B.map((w,i)=>i),P=B.map((w,i)=>Uint8Array.from(B,u=>agree(u,w)<=2)),ct=Array(10).fill(0)
 function f(S){
 ct[A.length]++
 if(A.length>=5&&iter)iter(A)
 for(let j=0;j<S.length;j++){
 let k=S[j];if(A.length===3&&B[k][0]!==1)continue
 let G=[];for(let z=j+1;z<S.length;z++)if(P[k][S[z]])G.push(S[z])
 A.push(B[k]);f(G);A.pop()
 }
 }
 f(S)
 text([type,B.length,ct.slice(3)])
}

function key(A,pi){
 let n=A.length,h=[]
 for(let j=0;j<8;j++){let map=[-1,-1,-1],z=0,w=0
 for(let i=0;i<n;i++){let v=A[pi?pi[i]:i][j];if(map[v]<0)map[v]=z++;w=w*3+map[v]}
 h.push(w)
 }
 return h.sort((x,y)=>x-y).join(".")
}
function gs(){
 let map=Array.from({length:10},()=>new Map())
 for(let t=0;t<5;t++)makeGroup(t,A=>{let m=map[A.length],k=key(A);if(!m.has(k))m.set(k,A.slice())})
 text(map.map(m=>m.size))
 return map
}

function perms(n){let p=[],L=[]
function f(m){if(p.length===n){L.push(p.slice());return}
for(let j=0;j<n;j++)if(!(m>>j&1)){p.push(j);f(m|1<<j);p.pop()}}
f(0);return L}
function quick(groups){
 let Q=[]
 for(let n=5;n<=9;n++){
 let A=groups[n],M=new Map(A.map((g,i)=>[key(g),i])),P=perms(n-3).map(p=>[0,1,2,...p.map(i=>i+3)])
 let K=[]
 for(let a of A){
 if(!M.has(key(a)))continue
 K.push(a);Q.push(a)
 for(let p of P)M.delete(key(a,p))
 }
 text([n,K.length])
 }
 return Q
}

function can(A,seed){
 let n=A.length
 let ids=[...seed],used=seed.reduce((z,i)=>z|1<<i,0),bs=null
 function f(used,prefix){
 let d=ids.length
 if(d===n){if(bs===null||prefix<bs)bs=prefix;return}
 let best=null,K=[]
 for(let j=0;j<n;j++)if(!(used>>j&1)){
 ids.push(j)
 let q=key(A.slice(0,d+1).map((_,i)=>A[ids[i]]))+';'
 ids.pop()
 if(best===null||q<best){best=q;K=[]}
 if(q===best)K.push(j)
 }
 let g=prefix+best
 if(bs!==null&&g>bs)return
 for(let j of K){ids.push(j);f(used|1<<j,g);ids.pop()}
 }
 f(used,'');return bs
}
function anchorReduce(Q){
 let S=new Set(),K=[]
 for(let A of Q){
 let k=can(A,[0,1,2])
 if(S.has(k))continue
 K.push(A);S.add(k)
 for(let p of perms(3))S.add(can(A,p))
 }
 let ct=[];for(let a of K)ct[a.length]=(ct[a.length]||0)+1
 text(ct);return K
}

function allReduce(Q){
 let S=new Set(),K=[]
 for(let A of Q){
 let k=can(A,[0,1,2])
 if(S.has(k))continue
 K.push(A);S.add(k)
 let anchors=new Map()
 for(let i=0;i<8;i++)for(let b=0;b<3;b++){
 let p=[];for(let j=0;j<A.length;j++)if(A[j][i]===b)p.push(j)
 if(p.length===3)anchors.set(p.join(''),p)
 }
 for(let p of anchors.values())for(let t of perms(3))S.add(can(A,t.map(i=>p[i])))
 }
 let ct=[];for(let a of K)ct[a.length]=(ct[a.length]||0)+1
 text(ct);return K
}

function sixes(){
 let A=[],B=[],h=Array(6).fill(-1)
 function create(j,m){let i=h.indexOf(-1);if(i<0){A.push([h.slice(),m]);return}
 h[i]=j
 for(let k=i+1;k<6;k++)if(h[k]<0){h[k]=j;create(j+1,m|1<<(i*9-i*i+2*k-2>>1));h[k]=-1}
 h[i]=-1
 }
 create(0,0)
 let M=new Set(),Q=[],K=[],P=perms(6)
 function f(start,a,b){
 if(K.length===8){
 let G=h.map((_,i)=>K.map(t=>A[t][0][i])),id=key(G)
 if(!M.has(id)){Q.push(G);for(let p of P)M.add(key(G,p))}
 return
 }
 for(let t=start;t<A.length;t++){let m=A[t][1];if(m&b)continue;K.push(t);f(t,a|m,b|(a&m));K.pop()}
 }
 f(0,0,0);text([A.length,M.size,Q.length]);return Q
}

function pop(x){x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return (x+(x>>>4)&0xf0f0f0f)*0x01010101>>>24}
const L=W
const pack=w=>w.reduce((v,k,i)=>v|k<<(i*2),0)
const compact=x=>{x=~(x|x>>1)&0x5555;x=(x|x>>>1)&0x3333;x=(x|x>>>2)&0xf0f;return(x|x>>>4)&255}
const lab=Uint16Array.from(L,pack),num=Uint8Array.from({length:256},(_,i)=>pop(i)),match=(v,w)=>compact(v^w)
const pairs=Array.from({length:256},(_,i)=>i).filter(i=>num[i]===2),tri=Array.from({length:256},(_,i)=>i).filter(i=>num[i]===3)
function data(A){
 let a=A.length,H=A.map(pack),U=new Set()
 for(let j=0;j<a;j++)for(let k=0;k<j;k++){
 let m=match(H[j],H[k]);if(num[m]===2)U.add(m)
 }
 let D=pairs.filter(p=>!U.has(p)),P=[],E=[],F=[]
 outer:for(let v=0;v<6561;v++){
 let x=lab[v],s=[]
 for(let j=0;j<a;j++){
 let m=match(x,H[j]);if(num[m]>3)continue outer;if(num[m]===3)s.push(m)
 }
 P.push(x);E.push(s);F.push(v)
 }
 return {a,H,U,D,P,E,F}
}


function search(A){
 let {a,H,U,D,P,E,F}=data(A),n=P.length
 let G=P.map((v,i)=>Uint8Array.from(P,w=>match(v,w)))
 let R=[],cov=new Uint16Array(256),nodes=0,counts=Array(21).fill(0),stat=Array(21).fill(0)
 let needY=14-a
 let S=F.map((_,i)=>i)
function state(C){
 let r=R.length;counts[r]++
 nodes++
 if(C.length+r<needY)return false
 let cls=new Int8Array(r),col=new Uint8Array(r),u=0
 for(let i=0;i<r;i++)if(!cls[i]){
 let stack=[i],b=0,y=0;u++
 cls[i]=u
 for(let j=0;j<stack.length;j++){
 let k=stack[j];if(col[k])y++;else b++
 for(let z=0;z<r;z++)if(num[G[R[k]][R[z]]]===3){
 if(cls[z]){if(col[z]===col[k])return false;continue}
 cls[z]=u;col[z]=1-col[k];stack.push(z)
 }
 }
 if(b>a||y>a)return false

 }
let V=[],sig=[],mask=[]
 for(let i of C){
 let m0=0,m1=0
 for(let k=0;k<r;k++)if(num[G[i][R[k]]]===3){if(col[k])m1|=1<<cls[k];else m0|=1<<cls[k]}
 if(m0&m1)continue
 V.push(i);sig.push(m0);mask.push(m1)
 }
 if(V.length+r<needY)return false
 let p=0;for(let t of tri)if(!cov[t])p++
 if(!p)throw Error('unresolved prefix '+JSON.stringify([A,R.map(i=>L[F[i]])]))
 if(r>=2*a)return false
let val=new Uint32Array(256)
 for(let i=0;i<V.length;i++){
 let k=V[i]
 for(let t of E[k])val[t]++
 for(let j=0;j<i;j++){
 let z=G[k][V[j]]
 if(num[z]!==3||sig[i]&sig[j]||mask[i]&mask[j])continue
 val[z]++
 }
 }
 let t=-1,best=1e9;for(let z of tri)if(!cov[z]&&val[z]<best){best=val[z];t=z}
 if(best===0)return false
 stat[r]++
 let H1=[],H2=[]
 for(let i=0;i<V.length;i++)if(E[V[i]].includes(t))H1.push([V[i]]);else H2.push(i)
function branch(Q,W){
 let L=[]
 for(let i of Q){R.push(i);for(let z of E[i])cov[z]++}
 if(Q.length===2)cov[t]++
 outer:for(let v of W){
 for(let i of Q)if(num[G[i][v]]>3)continue outer
 for(let i of Q)if(num[G[i][v]]===3)E[v].push(G[i][v])
 L.push(v)
 }
 if(state(L))return true
 for(let v of L)for(let i of Q)if(num[G[i][v]]===3)E[v].pop()
 if(Q.length===2)cov[t]--
 for(let i of Q){R.pop();for(let z of E[i])cov[z]--}
 return false
 }
let W=H2.map(i=>V[i])
 for(let Q of H1){if(branch(Q,V))return true}
 for(let k=0;k<H2.length;k++)for(let l=0;l<k;l++){
 let i=H2[k],j=H2[l]
 if(G[V[i]][V[j]]===t&&!(sig[i]&sig[j])&&!(mask[i]&mask[j]))if(branch([V[i],V[j]],W))return true
 }
 return false
 }
 state(S)
 return {nodes,counts,stat}
}


function main(args){
 lower()
 for(let x=0;x<65536;x++){
  let y=0
  for(let j=0;j<8;j++)if(((x>>(2*j))&3)===0)y|=1<<j
  check(compact(x)===y,'bit packing error')
 }
 for(let m=0;m<256;m++)check(num[m]===m.toString(2).split('1').length-1,'population count error')
 let raw=gs().map(m=>[...m.values()])
 let Q=allReduce(anchorReduce(quick(raw))).concat(sixes())
 const expected=[136,298,65,22,9]
 for(let n=5;n<=9;n++){
  let H=Q.filter(A=>A.length===n)
  check(H.length===expected[n-5],'number of initial groups '+n)
  for(let A of H)for(let i=1;i<n;i++)for(let j=0;j<i;j++)check(agree(A[i],A[j])<=2,'incompatible initial group')
  if(n===5){H=H.filter(A=>data(A).U.size===10);check(H.length===2,'five-row filter')}
  if(args.length&&+args[0]!==n)continue
  const lo=args.length>=2?+args[1]:0, hi=args.length>=3?+args[2]:H.length
  check(Number.isInteger(lo)&&Number.isInteger(hi)&&0<=lo&&lo<hi&&hi<=H.length,'index range')
  if(n===5){
   for(let i=lo;i<hi;i++){
    const A=H[i],P=W.filter(w=>A.every(v=>agree(w,v)<=3))
    const clean=P.filter(w=>A.every(v=>agree(w,v)%3===0))
    check(clean.length===0,'an external row has no one- or two-position match')
    text({n,i,tried:W.length,eligible:P.length,clean:clean.length})
   }
   continue
  }
  let total=0,counts=Array(21).fill(0),stat=Array(21).fill(0)
  for(let i=lo;i<hi;i++){
   const r=search(H[i]);total+=r.nodes
   for(let j=0;j<21;j++){counts[j]+=r.counts[j];stat[j]+=r.stat[j]}
   text(['initial group',n,i,r.nodes])
  }
  check(total===counts.reduce((x,y)=>x+y,0),'total node count')
  text({n,lo,hi,total,counts,stat})
 }
}
main(process.argv.slice(2))
