"use strict";
const assert=b=>{if(!b)throw Error('Failed')};
function subcodes(){
 const patterns=[],edge=[];
 for(let a=0;a<6;a++)for(let b=0;b<a;b++)edge.push([a,b]);
 const wg=m=>{let n=0;for(;m;m&=m-1)n++;return n};
 function part(v,k){if(v.length===6){
  let mask=0;edge.forEach(([a,b],i)=>{if(v[a]===v[b])mask|=1<<i});
  if(wg(mask)<=6)patterns.push({mask,v});
  return;
 }
 for(let i=0;i<=Math.min(2,k+1);i++)part([...v,i],Math.max(k,i))}
 part([],-1);
 patterns.sort((a,b)=>wg(a.mask)-wg(b.mask)||a.mask-b.mask);
 const trans=[];
 function perm(P){if(P.length===6){
   const find=new Map(patterns.map((v,i)=>[v.mask,i]));
   trans.push(patterns.map(({v})=>{
    let mask=0;edge.forEach(([a,b],i)=>{if(v[P[a]]===v[P[b]])mask|=1<<i});
    return find.get(mask);
   }));return
 }
 for(let j=0;j<6;j++)if(!P.includes(j))perm([...P,j])}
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
  if(v.length===9){res.push(v.map(i=>patterns[i].v));return}
  for(let i=v[v.length-1]||0;i<patterns.length;i++){
   const m=patterns[i].mask,extra=wg(m)-3;
   if(extra*(9-v.length)>left)break;
   if(m&m2)continue;
   const w=[...v,i];if(canon(w))rec(w,m1|m,m2|(m1&m),left-extra)
  }
 }
 rec([],0,0,3);
 return res;
}
function extensions(A){
 const V=[],cnt=Array(6).fill(0);
 function rec(v){if(v.length===9){V.push(v);return}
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
function search(V){
 const adj=V.map(x=>Uint8Array.from(V,y=>agree(x,y)));
 let nodes=0,deep=0;
 function add(A,B,a,b){
  nodes++;
  deep=Math.max(deep,10-a-b);
  if(a===0&&b===0)throw Error("unexpected extension");
  if(A.length<a||B.length<b)return;
  if(!a||(b&&B.length-b<A.length-a)){[A,B]=[B,A];[a,b]=[b,a]}
  for(let j=0;j<=A.length-a;j++){
    let row=adj[A[j]];
    let X=a>1?A.slice(j+1).filter(k=>row[k]<=2):[];
    if(X.length<a-1)continue;
    let Y=b>0?B.filter(k=>row[k]<=3):[];
    if(Y.length>=b)add(X,Y,a-1,b)
  }
 }
 const cand=V.map((_,i)=>i);
 add(cand,cand,6,4);
 add(cand,cand,5,5);
 return [V.length,nodes,deep]
}
const out=subcodes().map(a=>search(extensions(a)));
assert(out.length===14);
console.log(JSON.stringify(out));
console.log("total extension calls",out.reduce((a,x)=>a+x[1],0));
const ab=[];
for(let h=7;h<=16;h++){
 let val=Math.floor(h*(1+Math.sqrt(4*h-3))/4)+(16-h)*Math.floor((h-1)/2)+Math.floor((16-h)**2/3);
 ab.push(val);
 assert(val<75);
}
console.log("orthogonality bounds",JSON.stringify(ab));
function necktest(seeds){let rows=[],n=seeds[0].length,freq=Array(n+1).fill(0),trip=new Map(),hist={};for(let s of seeds)for(let i=0;i<n;i++)rows.push(s.slice(i)+s.slice(0,i));
for(let x of rows)for(let y of rows)if(x<y){let z=[];for(let i=0;i<n;i++)if(x[i]===y[i])z.push(i);freq[z.length]++;if(z.length===3)trip.set(z.join(),(trip.get(z.join())||0)+1)}
for(let v of trip.values())hist[v]=(hist[v]||0)+1;return {n,R:rows.length,distinct:new Set(rows).size,freq,trip:trip.size,hist}}
const z=necktest(["00010223121","00303110132","33302212321"]);
console.log(JSON.stringify(z));
assert(z.R===33&&z.distinct===33&&z.freq.slice(4).every(a=>!a)&&z.trip===165);

