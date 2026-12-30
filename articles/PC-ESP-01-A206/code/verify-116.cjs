"use strict";
const assert=b=>{if(!b)throw Error('Failed')};
function subcodes(m){
 const patterns=[],edge=[];
 for(let a=0;a<m;a++)for(let b=0;b<a;b++)edge.push([a,b]);
 const wg=m=>{let n=0;for(;m;m&=m-1)n++;return n};
 function part(v,k){if(v.length===m){
  let mask=0;edge.forEach(([a,b],i)=>{if(v[a]===v[b])mask|=1<<i});
  if(wg(mask)<=(m===6?9:6))patterns.push({mask,v});
  return;
 }
 for(let i=0;i<=Math.min(2,k+1);i++)part([...v,i],Math.max(k,i))}
 part([],-1);
 patterns.sort((a,b)=>wg(a.mask)-wg(b.mask)||a.mask-b.mask);
 const trans=[];
 function perm(P){if(P.length===m){
   const find=new Map(patterns.map((v,i)=>[v.mask,i]));
   trans.push(patterns.map(({v})=>{
    let mask=0;edge.forEach(([a,b],i)=>{if(v[P[a]]===v[P[b]])mask|=1<<i});
    return find.get(mask);
   }));return
 }
 for(let j=0;j<m;j++)if(!P.includes(j))perm([...P,j])}
 perm([]);
 const res=[];
 const canon=v=>{
    for(let p of trans){
     let w=v.map(a=>p[a]).sort((a,b)=>a-b);
     for(let i=0;i<v.length;i++){if(v[i]<w[i])break;if(v[i]>w[i])return false}
    }
    return true
 };
 function rec(v,m1,m2,left){
  if(v.length===8){res.push(v.map(i=>patterns[i].v));return}
  for(let i=v[v.length-1]||0;i<patterns.length;i++){
   const m=patterns[i].mask,extra=wg(m)-(patterns[0].v.length===6?3:2);
   if(extra*(8-v.length)>left)break;
   if(m&m2)continue;
   const w=[...v,i];if(canon(w))rec(w,m1|m,m2|(m1&m),left-extra)
  }
 }
 rec([],0,0,m===6?6:4);
 return res;
}

function extensions(A){
 const V=[],cnt=Array(6).fill(0);
 function rec(v){if(v.length===8){V.push(v);return}
 for(let c=0;c<3;c++){
 const column=A[v.length];
 let ok=true;
 for(let j=0;j<6;j++)if(column[j]===c&&++cnt[j]>3)ok=false;
 if(ok)rec([...v,c]);
 for(let j=0;j<6;j++)if(column[j]===c)cnt[j]--;
 }}
 rec([]);return V;
}
const agree=(x,y)=>x.reduce((t,v,i)=>t+Number(v===y[i]),0);

function normalizeA(){
 let AA=subcodes(6).slice(),res=AA.slice();
 for(let A of AA){
 let a=6, cand=extensions(A).filter(x=>A[0].every((_,i)=>x.reduce((v,b,j)=>v+(b===A[j][i]),0)<=2));
 function rec(M,C){
 for(let k=0;k<C.length;k++){
 let y=C[k],Z=M.map((r,i)=>[...r,y[i]]);res.push(Z);
 rec(Z,C.slice(0,k).filter(z=>agree(z,y)<=2))}}
 rec(A,cand)
 }
 return res
}
function canonA(A){
 let n=A[0].length;
 let sheets=A.map(r=>[0,1,2].map(c=>r.map((v,i)=>v===c?i:-1).filter(i=>i>=0)).sort((a,b)=>b.length-a.length));
 let best='';
 const norm=(r,P)=>{let c=[-1,-1,-1],k=0,v=0;for(let i of P)v=3*v+(c[r[i]]<0?c[r[i]]=k++:c[r[i]]);return v};
 const z0=Math.min(...sheets.map(s=>s.reduce((w,g,k)=>w+g.reduce(v=>v*3+k,0)*3**s.slice(k+1).flat().length,0)));
 function rec(G,u,idx,P){
 if(idx===n){let v=A.map(r=>norm(r,P)).sort((a,b)=>a-b); if(v[0]!==z0)throw Error();let key=String.fromCharCode(...v);if(!best||best>key){best=key}return}
 let g=G[u];for(let j=0;j<g.length;j++){let i=g[j];if(i<0)continue;g[j]=-1;P.push(i);
 rec(G,idx+1===(G[0].length+(u>0?G[1].length:0)+(u>1?G[2].length:0))?u+1:u,idx+1,P);P.pop();g[j]=i;
 }}
 for(let S of sheets){
 let m=S.reduce((w,g,k)=>w+g.reduce(v=>v*3+k,0)*3**S.slice(k+1).flat().length,0);if(m!==z0)continue;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j&&S[i].length===S[0].length&&S[j].length===S[1].length&&S[3-i-j].length===S[2].length)rec([S[i],S[j],S[3-i-j]],0,0,[]);
 }
 assert(best);return n+'-'+best;
}
function agreeSet(A){let f={},p=0;for(let i=0;i<A[0].length;i++)for(let j=0;j<i;j++){let x=0;for(let k=0;k<8;k++)if(A[k][i]===A[k][j])x|=1<<k;if(x&(x-1)){f[x]=1;p++}}return Object.keys(f).length}
function anchors(){
 const M=new Map();
 for(const A of normalizeA()){
  const key=canonA(A);
  if(!M.has(key))M.set(key,A)
 }
 const small=subcodes(5);
 assert(small.length===179);
 const A=[...M.values(),...small.filter(Z=>agreeSet(Z)===10)];
 assert([2,298,65,22,9].every((v,i)=>A.filter(S=>S[0].length===i+5).length===v));
 return A;
}

const pc=[0],p2=new Uint32Array(256),lo=new Uint32Array(256),hi=new Uint32Array(256);
let m2=0,m3=0;
for(let i=1;i<256;i++){pc[i]=(i&1)+pc[i>>1];if(pc[i]===2)p2[i]=1<<m2++;if(pc[i]===3){if(m3<28)lo[i]=1<<m3;else hi[i]=1<<(m3-28);m3++}}
function bitcount(y){y=y-((y>>>1)&0x55555555);y=(y&0x33333333)+((y>>>2)&0x33333333);return ((y+(y>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
const F=(1<<28)-1, choose=n=>n*(n-1)/2;
// The outer recursion selects the second group by increasing row id.
// The inner recursion branches on the first still uncovered triple.
function decide(A){
const a=A[0].length,idA=A[0].map((_,j)=>A.map(r=>r[j]));
const V=[],ct=Array(a).fill(0);
function ext(v){if(v.length===8){V.push(v);return}
 for(let c=0;c<3;c++){
 const col=A[v.length];let ok=true;
 for(let j=0;j<a;j++)if(col[j]===c&&++ct[j]>3)ok=false;
 if(ok)ext([...v,c]);
 for(let j=0;j<a;j++)if(col[j]===c)ct[j]--;
 }}
ext([]);let n=V.length,rows=V.concat(idA),T=rows.length,k=(n+31)>>5;
const x=rows.map(v=>v.reduce((m,c,i)=>m|((c&1)<<i),0)),y=rows.map(v=>v.reduce((m,c,i)=>m|((c>>1)<<i),0));
const mask=(i,j)=>255^((x[i]^x[j])|(y[i]^y[j]));
let start=0;for(let i=n;i<T;i++)for(let j=n;j<i;j++)start|=p2[mask(i,j)];
let d0=bitcount(start),bcalls=0,calls=0,deep=0,valid=0;
if(d0+2*Math.max(d0,choose(a-1))<28)return [n,0,0,0,0]
const E=V.map((_,i)=>Uint8Array.from({length:n},(_,j)=>mask(i,j)));
const GU=V.map(()=>new Uint32Array(k)),GV=V.map(()=>new Uint32Array(k));
const P=new Uint32Array(n),Q=new Uint32Array(n),bs=new Int32Array(10),cs=new Int32Array(10);
for(let i=0;i<n;i++){
 for(let j=0;j<n;j++){let d=pc[E[i][j]];if(d<=3)GV[i][j>>5]|=1<<(j&31);if(d<=2)GU[i][j>>5]|=1<<(j&31)}
 for(let j=n;j<T;j++){let m=mask(i,j);P[i]|=lo[m];Q[i]|=hi[m]}
}
let bmin=Math.max(0,Math.ceil((14-a)/2));while(bmin<a&&d0+2*choose(bmin)<28)bmin++;
const bufs=()=>Array.from({length:11},()=>new Uint32Array(k)),UU=bufs(),VV=bufs(),WW=bufs(),PP=new Uint32Array(n),QQ=new Uint32Array(n);
for(let i=0;i<n;i++){UU[0][i>>5]|=1<<(i&31);VV[0][i>>5]|=1<<(i&31)}
const done=(c,b)=>{let val=[idA.map(y=>'0'+y.join('')),Array.from(bs.slice(0,b),i=>'1'+V[i].join('')),Array.from(cs.slice(0,c),i=>'2'+V[i].join(''))];throw Error(JSON.stringify(val))}
function partner(b,need,L,H){
 if(bitcount(need)>choose(b)||bitcount(L)+bitcount(H)>b*(a+b))return;
 let U=VV[b],r0=0,r1=0,max=0,avail=0;
 valid++;
 for(let t=0;t<k;t++)for(let w=U[t];w;w&=w-1){
 let i=(t<<5)+31-Math.clz32(w&-w),p=P[i],q=Q[i],row=E[i];
 for(let j=0;j<b;j++){let m=row[bs[j]];p|=lo[m];q|=hi[m]}
 PP[i]=p&L;QQ[i]=q&H;
 r0|=p;r1|=q;max=Math.max(max,bitcount(p&L)+bitcount(q&H));avail++
 }
 if((r0&L)!==L||(r1&H)!==H||avail<14-a-b||max*b<bitcount(L)+bitcount(H))return;
 WW[0].set(U);cover(0,b,need,L,H)
}
function cover(c,b,need,L,H){
 calls++;deep=Math.max(c,deep);
 if(!(need|L|H))done(c,b);
 if(c===b||bitcount(need)>choose(b)-choose(c)||bitcount(L)+bitcount(H)>(b-c)*(a+b))return;
 const U=WW[c],W=WW[c+1];
 let side=L?PP:QQ,bit=L?L&-L:H&-H;
 for(let t=0;t<k;t++)for(let w=U[t];w;w&=w-1){
 let i=(t<<5)+31-Math.clz32(w&-w);
 if(bit&&!(side[i]&bit))continue;
 U[t]^=1<<(i&31);cs[c]=i;
 let p=need,row=E[i];for(let j=0;j<c;j++)p&=~p2[row[cs[j]]];
 if(bitcount(p)>choose(b)-choose(c+1))continue;
 for(let j=0;j<k;j++)W[j]=U[j]&GU[i][j];
 cover(c+1,b,p,L&~PP[i],H&~QQ[i])
 }}
function rec(b,need,L,H){
 bcalls++;
 if(b>=bmin)partner(b,need,L,H);
 if(b>=a)return;
 const U=UU[b],V0=VV[b],X=UU[b+1],Y=VV[b+1];
 for(let t=0;t<k;t++)for(let w=U[t];w;w&=w-1){
 let i=(t<<5)+31-Math.clz32(w&-w);U[t]^=1<<(i&31);bs[b]=i;
 let p=need,row=E[i];for(let j=0;j<b;j++)p&=~p2[row[bs[j]]];
 if(bitcount(p)>choose(a)*2-choose(b+1))continue;
 let g=GU[i],v=GV[i],r=0;
 for(let j=0;j<k;j++){let y=U[j]&g[j];X[j]=y;if(b+1<bmin)r+=bitcount(y);Y[j]=V0[j]&v[j]}
 if(b+1+r>=bmin)rec(b+1,p,L&~P[i],H&~Q[i])
 }}
 rec(0,F&~start,F,F);
 return [n,bcalls,valid,calls,deep]
}

function positive(){
 const words=["11111110","66666660","11616601","66161106","16601161","61106616","11066166","66011611","16166011","61611066","16110666","61660111","10661616","60116161","01161661","06616116"];
 const sets=new Set();
 for(let x of words)for(let y of words)if(x<y){
  const z=Array.from(x,(v,i)=>v===y[i]?1<<i:0).reduce((p,q)=>p|q,0);
  assert(pc[z]===1||pc[z]===3);
  if(pc[z]===3)sets.add(z)
 }
 assert(new Set(words).size===16&&sets.size===56);
}
positive();
const cases=anchors(),begin=Number(process.argv[2]||0),end=Number(process.argv[3]||cases.length);
assert(Number.isInteger(begin)&&Number.isInteger(end)&&begin>=0&&end<=396&&begin<end);
const totals={};
for(let i=begin;i<end;i++){
 const A=cases[i],v=decide(A),a=A[0].length;
 if(!totals[a])totals[a]=[0,0,0,0,0,0];
 const row=totals[a];
 row[0]++;
 for(let j=0;j<4;j++)row[j+1]+=v[j];
 row[5]=Math.max(row[5],v[4]);
 if(i%20===19)console.log("checked through",i);
}
console.log({begin,end,totals});
if(begin===0&&end===396)console.log("All cases excluded. f(3,4) = 8.");
