'use strict';
// Search for nonstandard maximal-period groups of sizes 14..15.
// The gap certificate restricts the no-2-and-no-3 search to q<660,
// and the other search to q<2100. No input from the first search.
const assert=require('node:assert/strict');
const scale=10000000;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const res=[],potentials=[],totals={no23:0,withCycle:0,cycles:0,leaves:0,deadPrefixes:0};
for(let q=29;q<2100;q++){
 const mod=x=>Math.min(x%q,q-x%q),units=[],V=new Uint16Array(q);
 for(let a=1;2*a<q;a++)if(gcd(q,a)===1)units.push(a);
 const N=units.length;if(N<14)continue;
 const isPrime=2*N===q-1;
 for(let a of units){
   let b=1,x=a;
   for(let e=2*N-1;e;e>>=1){if(e&1)b=b*x%q;x=x*x%q}
   assert.equal(a*b%q,1);V[a]=b;V[q-a]=q-b;
 }
 const R=[],ban=new Uint8Array(q),S=new Int32Array(15),changes=new Int32Array(225);
 const W=new Int32Array(q),Q=BigInt(q)**2n;
 for(let i=1;2*i<q;i++){
    // Different, weaker majorant U and a prefix minimum.
    let den=BigInt(i)*(3n*Q-5n*BigInt(i*i));
    let v=Number((3n*Q*BigInt(scale)+den-1n)/den);
    W[q-i]=W[i]=i===1?v:Math.min(W[i-1],v);
 }
 const order=[],rank=new Int32Array(q);
 for(let a of units){rank[a]=order.length;order.push(Uint16Array.from(units,b=>mod(a*b)))}
 const cap=units.map(a=>W[a]);
 let top=[0];for(let j=1;j<=14;j++)top.push(top.at(-1)+(cap[j]||0));
 const ones=(1n<<BigInt(q))-1n;
 const left=Array.from(V,v=>BigInt(v)),right=Array.from(V,v=>BigInt(q-v));
 const move=(f,x)=>((f<<left[x])&ones)|(f>>right[x]);
 let stats={q,no23:0,withCycle:0,cycles:0,leaves:0,deadPrefixes:0};
 // Full subset multiplicity table. No sign chosen beforehand.
 function finish(){
    stats.leaves++;
    const A=R.map(x=>V[x]),T=[0],C=new Uint16Array(q);C[0]=1;
    for(let a of A){
      const m=T.length;
      for(let i=0;i<m;i++){
        const r=(T[i]+a)%q;T.push(r);C[r]++;
      }
    }
    let H=T.at(-1);
    for(let mask=0;mask<T.length;mask++){
       let s=T[mask];
       if((!isPrime&&C[s]===1)||(C[s]===2&&2*s%q===H)){
          potentials.push({q,A,mask,s});break;
       }
    }
 }
 function push(a){
    const k=R.length;let row=0;
    for(let j=0;j<k;j++){
       const x=R[j];
       const val=W[a*V[x]%q];changes[15*k+j]=val;S[j]+=val;
       row+=W[x*V[a]%q];
    }
    R.push(a);S[k]=row;
 }
 function pop(){
    R.pop();const k=R.length;for(let j=0;j<k;j++)S[j]-=changes[15*k+j];
 }
 // B=attained residues. C=residues with two or more representations.
 function grow(B,C,cyc){
    if(cyc)stats.withCycle++;else stats.no23++;
    let k=R.length,m=15-k,z=k-1;
    for(let j=0;j<k-1;j++)if(S[j]<S[z])z=j;
    const need=scale-S[z];
    if(need>top[m])return;
    if(k>=14&&need<=0)finish();
    if(!m)return;
    if(B===C||(B===ones&&k<13)){stats.deadPrefixes++;return}
    const P=order[rank[R[z]]];
    // Prune also on every other row's best remaining contributions.
    for(let j=k-1;j>=0;j--)if(S[j]<scale){
       const K=order[rank[R[j]]];let high=S[j],used=0;
       for(let i=1;i<N&&used<m&&high<scale;i++)if(!ban[K[i]]){used++;high+=cap[i]}
       if(high<scale)return;
    }
    const removed=[];
    for(let i=1;i<N;i++){
      const y=P[i];if(ban[y])continue;
      let h=0,l=0;
      for(let j=i;j<N&&l<m;j++)if(!ban[P[j]]){h+=cap[j];l++}
      if(h<need||k+l<14)break;
      ban[y]=1;removed.push(y);
      push(y);
      if(k===14)grow(0n,0n,cyc);
      else{
        const G=move(B,y);
        grow(B|G,C|move(C,y)|(G&B),cyc);
      }
      pop();
    }
    for(let x of removed)ban[x]=0;
 }
 function run(root,cyc){
    let B=1n,C=0n;
    for(let x of root){
       push(x);ban[x]=1;
       const G=move(B,x);
       C|=move(C,x)|(G&B);B|=G;
    }
    grow(B,C,cyc);
    for(let x of root){pop();ban[x]=0}
 }
 if(q<660){
    ban[2]=ban[3]=1;
    run([1],false);
    ban[2]=ban[3]=0;
 }
 // If every row contains 2 or 3, take a shortest directed cycle.
 // No other edge can join two points of this cycle.
 const labels=[2,3].filter(x=>V[x]);
 if(V[3]){
   const path=[1],seen=new Set();
   function trace(has3){
     const v=path.at(-1);
     for(let a of labels){
        const w=mod(v*a);
        if(w===1){
           if(!has3&&a!==3)continue;
           if(path.some(x=>labels.filter(f=>path.includes(mod(x*f))).length!==1))continue;
           const key=path.map(x=>path.map(y=>mod(y*V[x])).sort((a,b)=>a-b).join(',')).sort()[0];
           if(seen.has(key))continue;
           seen.add(key);stats.cycles++;
           run(key.split(',').map(Number),true);
        }else if(path.length<15&&!path.includes(w)){
           path.push(w);trace(has3||a===3);path.pop();
        }
     }
   }
   trace(false);
 }
 for(let key in totals)totals[key]+=stats[key];
 if(stats.no23||stats.cycles)res.push(stats);
 if(process.env.PROGRESS&&(q%20===1||stats.leaves>1000||potentials.length&&stats.leaves))console.error(q,stats.no23,stats.withCycle,stats.leaves,potentials.length,totals.no23,totals.withCycle);
}
console.log(JSON.stringify({totals,potentials,res},null,2));
