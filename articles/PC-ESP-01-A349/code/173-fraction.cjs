'use strict';
// Secondary implementation. Candidate sets are split by the first item of
// the most deficient row's current fractional-knapsack order.
const assert=require('node:assert/strict');
const M=10**8;
const sharp=process.argv.includes('--sharp');
const target=sharp?M-33*M/1000:process.argv.includes('--relax')?M-M/1000:M;
const ceil=(a,b)=>{const n=Math.ceil(a/b);if(!Number.isSafeInteger(n*b)||(n-1)*b>=a||n*b<a)throw Error('rounding');return n};
const by=[],hits=[];
function run(q){
  const N=Math.floor((q-1)/2),B=Math.floor(101*q/100);
  const U=[],inv=new Int32Array(N+1),weight=new Int32Array(N+1);
  for(let k=1;k<=N;k++){
     weight[k]=ceil(M,k)+ceil(3*M*k,q*q);
     if(inv[k])continue;
     for(let j=k;j<q;j++)if(k*j%q===1){inv[k]=j;if(j<=N)inv[j]=k;break}
  }
  for(let k=1;k<=N;k++)if(inv[k]){
    assert.equal(k*inv[k]%q,1);U.push(k);
  }
  const val=(x,y)=>{const r=x*inv[y]%q;return weight[Math.min(r,q-r)]};
  const X=[],occupied=new Uint8Array(N+1),sums=new Float64Array(N+1);
  const avail=[],slack=new Float64Array(N+1),order=[],undo=[];
  let anchors=0,roots=0,visits=0,leaf=0,comparisons=0,deepest=0;
  function rank(x){
     if(order[x])return order[x];
     const p=avail.slice();
     p.sort((u,v)=>val(x,v)*u-val(x,u)*v || v-u);
     return order[x]=p;
  }
  function fits(x,p,start,money,need){
     comparisons++;
     for(let j=start;j<p.length;j++){
        const a=p[j];if(occupied[a])continue;
        const v=val(x,a);
        if(money<a)return money*v>=need*a;
        money-=a;need-=v;if(need<=0)return true;
     }
     return false;
  }
  function visit(room){
     visits++;
     const k=X.length;if(k>deepest)deepest=k;
     let x=X[0];for(const u of X)if(sums[u]<sums[x])x=u;
     const need=target-sums[x];
     if(k>=3&&need<=0){
        leaf++;
        hits.push({q,A:[...X].sort((a,b)=>a-b)});
     }
     if(room<=X[0])return;
     for(const u of X)if(u!==x&&sums[u]<target&&!fits(u,rank(u),0,room,target-sums[u]))return;
     const p=rank(x),blocked=undo[k]??(undo[k]=[]);blocked.length=0;
     for(let j=0;j<p.length;j++){
        const b=p[j];if(occupied[b]||b>room)continue;
        if(need>0&&!fits(x,p,j,room,need))break;
        occupied[b]=1;blocked.push(b);
        let z=0;
        for(const u of X){sums[u]+=val(u,b);z+=val(b,u)}
        sums[b]=z;X.push(b);visit(room-b);X.pop();
        for(const u of X)sums[u]-=val(u,b);
     }
     for(const b of blocked)occupied[b]=0;
  }
  for(let i=0;i+2<U.length;i++){
     const s=U[i];if(s+U[i+1]+U[i+2]>B)break;
     anchors++;
     let gain=(B-q)*M+(q-s)*(M-target);
     for(let j=i+1;j<U.length;j++){
       const b=U[j];slack[b]=val(s,b)*(q-s)-M*b;
       if(slack[b]>0)gain+=slack[b];
     }
     avail.length=0;
     for(let j=i+1;j<U.length;j++)if(slack[U[j]]>=-gain)avail.push(U[j]);
     if(avail.length<2)continue;
     roots++;order.length=0;
     X[0]=s;sums[s]=0;occupied[s]=1;visit(B-s);occupied[s]=0;
  }
  by.push({q,N:U.length,B,anchors,roots,visits,leaf,comparisons,deepest});
}
for(let q=7;q<=(sharp?2047:1023);q++){
  run(q);
  if(q%100===0)console.error(q,hits.length);
}
console.log(JSON.stringify({by,hits}));
