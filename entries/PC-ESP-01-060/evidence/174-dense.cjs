'use strict';
const gcd=(a,b)=>b?gcd(b,a%b):a;
const M=1e8;
const check=require('node:assert/strict');
function search(q,B=q-1){
 const n=(q-1)>>1,Q=3*q*q;
 let U=[],byX=[],value=[],weights=[];
 for(let x=1;x<=n;x++)if(gcd(x,q)===1){
   U.push(x);let den=x*(Q-5*x*x);const w=Math.ceil(Q*M/den);check.ok(Number.isSafeInteger(w*den)&&den*w>=Q*M&&den*(w-1)<Q*M);weights[x]=w;
 }
 const X=[],S=[],hits=[]; let calls=0,work=0,peak=0,steps=0,cand=0;
 function init(x){
    if(byX[x])return;
    let v=value[x]=new Int32Array(n+1);
    for(const i of U){let y=i*x%q;if(y*2>q)y=q-y;v[y]=i===1?0:weights[i]}
    const list=U.filter(y=>x!==y);list.sort((y,z)=>v[z]*y-v[y]*z);
    byX[x]=list
 }
 function can(x,hi,b,need){
   if(need<=0)return true;
   if(!b)return false;
   const v=value[x];calls++;
   for(const a of byX[x]){
     work++;
     if(a>hi)continue;
     if(a>=b)return v[a]*b>=need*a;
     b-=a;need-=v[a];if(need<=0)return true
   }
   return false
 }
 function visit(k,upper,left){
   steps++;
   peak=Math.max(k,peak);
   let full=k>=3;
   for(let j=k-1;j>=0;j--)if(S[j]<M){full=false;break}
   if(full){
      hits.push(X.slice().reverse());
      if(hits.length>100)throw Error('many hits')
   }
   for(let i=upper;i>=0;i--){
     const x=U[i];if(x>left)continue;
     if(i+k<2)return;
     let lo=0;for(let j=0;j<2-k;j++)lo+=U[j];
     if(x+lo>left)continue;
     for(let j=k-1;j>=0;j--)if(!can(X[j],x,left,M-S[j]))return;
     cand++;
     init(x);
     let sum=0;for(let j=0;j<k;j++)sum+=value[x][X[j]];
     if(!can(x,x-1,left-x,M-sum))continue;
     X.push(x);S.push(sum);
     for(let j=0;j<k;j++)S[j]+=value[X[j]][x];
     visit(k+1,i-1,left-x);
     X.pop();S.pop();for(let j=0;j<k;j++)S[j]-=value[X[j]][x];
   }
 }
 visit(0,U.length-1,B);
 return {q,steps,cand,calls,work,peak,hits}
}

const all=[];
for(let q=7;q<=1024;q++){
 const a=search(q);all.push(a);if(q%256===0)console.error(q)
}
console.log(JSON.stringify(all));
