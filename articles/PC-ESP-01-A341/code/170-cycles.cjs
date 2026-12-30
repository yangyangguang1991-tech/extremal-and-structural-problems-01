'use strict';
const assert=require("node:assert/strict");
const N=18, M=10**7;
const gcd=(a,b)=>b?gcd(b,a%b):a;
// F = direct denominator exponents, B = inverse exponents.
// Write a record only for groups with no complete doubling orbit.
const rows=[],hits=[],total={roots:0,visits:0,leaves:0,pruned:0,cyclic:0,rawF:0,rawB:0};
function search(q,seeds,omit){
 const norm=a=>Math.min(a%q,q-a%q);
 const U=[],iv=new Uint16Array(q),weight=new Int32Array(q),Q=BigInt(q*q);
 for(let x=1;2*x<q;x++){
   let z=10n*BigInt(x*x),den=BigInt(x)*(390n*Q*Q-65n*z*Q+3n*z*z);
   const t=Number((390n*BigInt(M)*Q*Q+den-1n)/den);
   weight[q-x]=weight[x]=x===1?t:Math.min(t,weight[x-1]);
   if(gcd(q,x)===1){
     let b=q,c=x,u=0,v=1;
     while(c){let d=Math.floor(b/c);[b,c]=[c,b-c*d];[u,v]=[v,u-d*v]}
     iv[x]=(q+u)%q; assert.equal(x*iv[x]%q,1);
     U.push(x);
   }
 }
 const n=U.length,prime=2*n===q-1;
 if(n<3)return;
 const K=Math.min(N,n),all=(1n<<BigInt(q))-1n;
 const shift=Array.from({length:q},(_,x)=>BigInt(x));
 const move=(f,x)=>((f<<shift[x])&all)|(f>>shift[q-x]);
 const R=[],off=new Uint8Array(q),s=new Int32Array(K),delta=new Int32Array(K*K);
 const cap=U.map(x=>weight[x]),top=[0],order=[];
 for(let i=1;i<K;i++)top.push(top.at(-1)+cap[i]);
 let c={q};for(const k in total)c[k]=0;
 function push(v){
   let k=R.length,x=iv[v],sum=0;
   for(let i=0;i<k;i++){
     let y=R[i],a=weight[v*iv[y]%q];delta[k*K+i]=a;s[i]+=a;
     sum+=weight[y*x%q];
   }
   s[k]=sum;R.push(v);off[v]=1;
 }
 function pop(){R.pop();let k=R.length;for(let i=0;i<k;i++)s[i]-=delta[k*K+i]}
 function orbit(){
   if(q%2===0)return false;
   for(let a of R){
     let b=a;
     do{b=norm(b*2);if(b===a)return true}while(R.includes(b))
   }
   return false;
 }
 function check(A,fullOnly,fullAllowed){
   const T=[0],C=new Uint32Array(q);C[0]=1;
   for(let a of A){
     const m=T.length;
     for(let i=0;i<m;i++){
       let z=(T[i]+a)%q;T.push(z);C[z]++;
     }
   }
   const H=T.at(-1);
   for(let i=0;i<T.length;i++){
     const y=T[i];
     if((!fullOnly&&C[y]===1)||(fullAllowed&&C[y]===2&&2*y%q===H))return i;
   }
   return -1;
 }
 function pass(f,b){
   c.leaves++;
   if(orbit()){c.cyclic++;return}
   let F=f?check(R,false,false):-1;
   let B=b&&R.length>=16?check(R.map(x=>iv[x]),prime,true):-1;
   if(F!==-1)c.rawF++;
   if(B!==-1)c.rawB++;
   if(B!==-1||F!==-1)hits.push({q,X:R.slice(),F,B});
 }
 function walk(A,V,B,W,h){
   c.visits++;let k=R.length,m=K-k,z=k-1;
   for(let i=0;i<k-1;i++)if(s[i]<s[z])z=i;
   const need=M-s[z];
   if(need>top[m])return;
   if(k>=3&&need<=0)pass(V,W);
   if(!m)return;
   // Before adding further points, every proper subset must admit
   // a signing with no nonempty zero sum, even for a final minimal zero sum.
   for(let i=h;i<k;i++){
     const y=R[i];
     if(V){
       let r=move(A,y);V=(V&~r)|(move(V,y)&~A);A|=r;
       if(A===all)V=0n; // the direct condition persists even at final size
     }
     if(W){
       let a=iv[y],r=move(B,a);W=(W&~r)|(move(W,a)&~B);B|=r;
       if(B===all&&k<15)W=0n;
     }
     if(!V&&!W){c.pruned++;return}
   }
   const smallest=V?3:16;
   let O,slack=Infinity,deficit=0;
   for(let i=k-1;i>=0;i--){
     if(s[i]>=M&&need>0)continue;
     const x=R[i],P=order[x]??=Uint16Array.from(U,b=>norm(b*x));
     let a=0,l=0;
     for(let j=1;j<n&&l<m;j++)if(!off[P[j]]){a+=cap[j];l++}
     if(a+s[i]<M||l+k<smallest)return;
     if(s[i]+a<slack){slack=s[i]+a;O=P;deficit=M-s[i]}
   }
   const skipped=[];
   for(let j=1;j<n;j++){
      const y=O[j];if(off[y])continue;
      let a=0,l=0;
      for(let i=j;i<n&&l<m;i++)if(!off[O[i]]){a+=cap[i];l++}
      if(a<deficit||k+l<smallest)break;
      skipped.push(y);push(y);walk(A,V,B,W,k);pop();
   }
   for(let y of skipped)off[y]=0;
 }
 for(let i=2;i<=omit;i++)off[i]=1;
 for(let root of seeds){
   if(root.length>K)continue;
   if(root.some(x=>!iv[x])||new Set(root).size!==root.length)throw Error("invalid root");
   c.roots++;
   for(let x of root)push(x);
   if(!orbit())walk(1n,1n,1n,K>=16?1n:0n,0);
   for(let x of root){pop();off[x]=0}
 }
 for(let k in total)total[k]+=c[k];
 if(c.roots)rows.push(c);
 if(process.env.PROGRESS&&(q%20===1||c.visits>500000||c.rawF||c.rawB))console.error(q,c.roots,c.visits,c.rawF,c.rawB,total.visits,hits.length)
}

// A fixed-length binary string codes the labels 2 and 3 by 0 and 1.
// Only the lexicographically smallest rotation is needed.
const groups=Array.from({length:8800},()=>[]);
let words=0;
for(let k=2;k<=N;k++){
 const list=Array.from({length:k+1},()=>[]);
 for(let w=1;w<2**k;w++){
   const a=w.toString(2).padStart(k,'0'),aa=a+a;
   let ok=true;
   for(let i=1;i<k;i++)if(aa.slice(i,i+k)<a){ok=false;break}
   if(ok){list[a.split('1').length-1].push(a);words++}
 }
 for(let j=1;j<=k;j++){
   let p=2**(k-j)*3**j;
   for(let q=7;q<groups.length;q++)if(p%q===1||p%q===q-1)groups[q].push(list[j])
 }
}
for(let q=7;q<groups.length;q++){
 if(!groups[q].length)continue;
 const norm=x=>Math.min(x%q,q-x%q);
 let roots=[];
 for(const part of groups[q]) word:for(const a of part){
    let x=1;const R=[];
    for(let i=0;i<a.length;i++){
      if(R.includes(x))continue word;
      R.push(x);x=norm(x*(a[i]==='0'?2:3));
    }
    assert.equal(x,1);
    for(let y of R)if(R.includes(norm(2*y))&&R.includes(norm(3*y)))continue word;
    roots.push(R);
 }
 if(roots.length)search(q,roots,1);
}
console.log(JSON.stringify({N,words,total,hits,rows},null,2));
