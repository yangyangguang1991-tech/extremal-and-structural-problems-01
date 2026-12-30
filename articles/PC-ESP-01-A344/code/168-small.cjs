'use strict';
// Exhaust fixed small moduli using integer majorants U in the first search.
// An independent sorted-combination check uses a Taylor majorant for n<=8.
const assert=require('node:assert/strict');
const report=[];
const M=10000000;
const gcd=(x,y)=>y?gcd(y,x%y):x;
const F=[0,1];for(let i=2;i<20;i++)F[i]=F[i-1]+F[i-2];
const max=10;
 for(let n=3;n<=max;n++){
 const D=Number(7n**BigInt(n)/4n**BigInt(n))+1,Q=15*F[n+1];let hits=[],nodes=0;
 for(let q=D;q<=Q;q++){
  const U=[],iv=new Int32Array(q),W=new Int32Array(q);
  for(let i=1;2*i<=q;i++){
    const b=BigInt(i)*(3n*BigInt(q*q)-5n*BigInt(i*i));
    const w=Number((3n*BigInt(M)*BigInt(q*q)+b-1n)/b);
    W[q-i]=W[i]=i===1?w:Math.min(w,W[i-1]);
    if(gcd(i,q)===1){
      U.push(i);
      for(let k=1;k<q;k++)if(k*i%q===1){iv[i]=k;break}
      assert.equal(iv[i]*i%q,1);
    }
  }
  const R=[1],ban=new Uint8Array(q);ban[1]=ban[2]=1;
  function extend(){
    nodes++;let need=-Infinity,a,free=n-R.length;
    for(let x of R){
       let s=M;for(let y of R)if(y!==x)s-=W[y*iv[x]%q];
       if(s>need){a=x;need=s}
    }
    if(free===0){if(need<=0)hits.push([q,R.slice().sort((a,b)=>a-b)]);return}
    const K=[];
    for(let j=1;j<=U.length-free;j++){
       let high=0;for(let i=j;i<j+free;i++)high+=W[U[i]];
       if(high<need)break;
       const v=a*U[j]%q,b=Math.min(v,q-v);
       if(ban[b])continue;ban[b]=1;K.push(b);
       R.push(b);extend();R.pop();
    }
    for(let x of K)ban[x]=0;
  }
  extend();
 }

 assert.deepEqual(hits,n===4?[[11,[1,3,4,5]]]:[]);
 report.push({n,D,Q,nodes,hits});
}
// For 0<=z<=5/2, use sin(sqrt z)/sqrt z >= 1-z/6+z^2/130.
const second=[];
for(let n=3;n<=8;n++){
 let count=0;
 for(let q=Number((7n**BigInt(n))/(4n**BigInt(n)))+1;q<=15*F[n+1];q++){
   const W=new Int32Array(q),inv=new Int32Array(q),C=[],b=BigInt(q)**2n;
   for(let j=1;j*2<=q;j++){
     const a=10n*BigInt(j*j);
     const den=BigInt(j)*(390n*b*b-65n*a*b+3n*a*a);
     const h=Number((390n*b*b*BigInt(M)+den-1n)/den);
     W[j]=W[q-j]=j>1?Math.min(h,W[j-1]):h;
   }
   for(let i=1;i<q;i++)for(let j=1;j*2<q;j++)if(i*j%q===1)inv[j]=i;
   for(let j=3;j*2<q;j++)if(inv[j])C.push(j);
   const A=[1];
   function visit(at,sum){
      count++;
      let left=n-A.length;if(!left){
         if(sum<M)return;
         const fail=A.some(v=>A.reduce((s,y)=>s+(v===y?0:W[inv[v]*y%q]),0)<M);
         assert.ok(fail,'small solution at '+q+' '+A);
         return;
      }
      for(let i=at;i+left<=C.length;i++){
        let bound=sum;for(let j=i;j<i+left;j++)bound+=W[C[j]];
        if(bound<M)break;
        A.push(C[i]);visit(i+1,sum+W[C[i]]);A.pop();
      }
   }
   visit(0,0);
 }
 second.push({n,count});
}
const n30=Array.from({length:29},(_,i)=>i+1);
const B=n30.reduce(([a,b],i)=>[a*BigInt(i)+2n*b,b*BigInt(i)],[7n,1n]);
assert.ok(B[0]<15n*B[1]);
assert.ok(B[0]*30n+2n*B[1]<15n*B[1]*30n);
const f=[0n,1n];while(f.length<=32)f.push(f.at(-1)+f.at(-2));
assert.ok(15n*f[32]*4n**31n<7n**31n);
console.log(JSON.stringify({report,second},null,2));
