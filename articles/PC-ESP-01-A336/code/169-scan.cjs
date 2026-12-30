'use strict';
const assert=require('node:assert/strict');
const M=10**6,max=13;
const limit=Array.from({length:max+1},(_,n)=>Number(7n**BigInt(n)/4n**BigInt(n)));
const gcd=(a,b)=>b?gcd(b,a%b):a;
const tally=[],solutions=new Map();
const total={nodes:0,lostUnique:0,lostRoom:0,completed:0,signCalls:0,signed:0};
function search(q){
 const inv=new Int32Array(q),W=new Int32Array(q),U=[],abs=x=>Math.min(x,q-x);
 const prime=(()=>{for(let j=2;j*j<=q;j++)if(q%j===0)return false;return true})();
 for(let i=1;2*i<q;i++)if(gcd(q,i)===1){
    U.push(i);
    let j=1;while((j*i)%q!==1)j++;
    inv[i]=j;inv[q-i]=q-j;
 }
 if(U.length<11)return;
 let h=11;while(q>limit[h])h++;
 if(h>U.length)return;
 const n=Math.min(max,U.length);
 const Q=BigInt(q)**2n;
 for(let i=1;2*i<=q;i++){
    const z=10n*BigInt(i*i);
    const d=BigInt(i)*(390n*Q*Q-65n*z*Q+3n*z*z);
    let w=Number((390n*BigInt(M)*Q*Q+d-1n)/d);
    W[q-i]=W[i]=i===1?w:Math.min(w,W[i-1]);
 }
 const L=U.length,rank=new Int32Array(q);
 for(let i=0;i<L;i++)rank[U[i]]=i;
 const w=U.map(i=>W[i]),order=U.map(x=>Uint16Array.from(U,y=>abs(x*y%q)));
 const wSum=[0];for(let j=1;j<Math.min(n+1,L);j++)wSum[j]=wSum[j-1]+w[j];
 const selected=new Int32Array(n+1),S=new Int32Array(n+1),deltas=new Int32Array((n+1)**2);
 selected[0]=1;
 const banned=new Uint8Array(q);banned[1]=banned[2]=1;
 const shifts=Array.from({length:q},(_,i)=>BigInt(i)),all=(1n<<BigInt(q))-1n;
 const b=Int32Array.from(inv,abs);
 function rotate(X,a){return (X<<shifts[a]&all)|(X>>shifts[q-a])}
 const stats={q,nodes:0,lostUnique:0,lostRoom:0,completed:0,signCalls:0,signed:0};
 function signCandidates(k){
    stats.signCalls++;
    const A=[1],sub=[0,1];
    function choose(i){
       if(i===k){
         const s=sub.at(-1);if(s&&prime)return;
         stats.signed++;
         const id=A.map(x=>A.map(y=>inv[x]*y%q).sort((x,y)=>x-y).join(',')).sort()[0];
         solutions.set(q+':'+id,{q,A:id.split(',').map(Number),whole:s===0});return;
       }
       const v=b[selected[i]],len=sub.length;
       for(let y of [v,q-v]){
         let ok=true;
         for(let j=0;j<len;j++){
           let t=sub[j]+y;if(t>=q)t-=q;
           if(!t&&(j<len-1||i!==k-1)){ok=false;break}
           sub.push(t);
         }
         if(ok){A.push(y);choose(i+1);A.pop()}
         sub.length=len;
       }
    }
    choose(1);
 }
 function visit(k,B,V,H){
    stats.nodes++;
    if(stats.nodes>20000000)throw Error('diagnostic cap '+q);
    let m=n-k,pivot=0,score=Infinity,def=0;
    for(let i=0;i<k;i++)if(S[i]<M){
       const a=M-S[i];if(!m||a>wSum[m])return;
       const O=order[rank[selected[i]]];
       let c=0,r=0;
       for(let j=1;j<L&&c<m;j++)if(!banned[O[j]]){r+=w[j];c++}
       if(r<a)return;
       if(r-a<score){score=r-a;pivot=i;def=a}
    }
    if(k>=h&&score===Infinity){
       stats.completed++;
       const y=b[selected[k-1]];
       const t1=(H+y)%q,t2=(H+q-y)%q;
       // Prefix has a unique subset s with 2s = H +/- y, or
       // the entire k-set has a uniquely represented residue.
       let ok=false;
       for(let z of [t1,t2])for(let u=z;u<2*q;u+=q)if(u%2===0&&V>>shifts[u/2]&1n)ok=true;
       if(!ok&&!prime)ok=Boolean((V&~rotate(B,y))|(rotate(V,y)&~B));
       if(ok)signCandidates(k);
    }
    if(!m)return;
    const a=b[selected[k-1]],C=rotate(B,a);
    const nextV=(V&~C)|(rotate(V,a)&~B);
    if(!nextV){stats.lostUnique++;return}
    const nextB=B|C;
    if(h>k+1&&nextB===all){stats.lostRoom++;return}
    let nextH=(H+a)%q;
    const O=order[rank[selected[pivot]]],undo=[];
    for(let j=1;j<L;j++){
       const u=O[j];if(banned[u])continue;
       let high=0,r=0;
       for(let t=j;t<L&&r<m;t++)if(!banned[O[t]]){high+=w[t];r++}
       if(high<def)break;
       if(k+r<h)break;
       banned[u]=1;undo.push(u);
       let sum=0;
       for(let i=0;i<k;i++){
         const v=selected[i];sum+=W[v*inv[u]%q];
         const inc=W[u*inv[v]%q];
         S[i]+=inc;deltas[k*n+i]=inc;
       }
       S[k]=sum;selected[k]=u;visit(k+1,nextB,nextV,nextH);
       for(let i=0;i<k;i++)S[i]-=deltas[k*n+i];
    }
    for(let x of undo)banned[x]=0;
 }
 visit(1,1n,1n,0);
 tally.push(stats);for(let key in total)total[key]+=stats[key];
 if(process.env.PROGRESS&&(q<130||q%100===1||stats.signCalls))console.error(q,stats.nodes,stats.completed,stats.signCalls,stats.signed,solutions.size,total.nodes);
}
for(let q=23;q<=limit[max];q++)search(q);
console.log(JSON.stringify({max,total,solutions:[...solutions.values()],tally},null,2));
