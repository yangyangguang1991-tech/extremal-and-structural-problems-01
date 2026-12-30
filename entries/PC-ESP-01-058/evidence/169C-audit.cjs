'use strict';
const assert=require('node:assert/strict');
const M=10000000;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const words=new Map();
function saveWord(A,n,period){
 // A necklace is the lexicographically least rotation of a word.
 if(n%period||A[1]===2&&A[n]===2)return;
 let key=1,prod=1;
 for(let i=n;i>=1;i--){key=key*3+(A[i]-2);prod*=A[i]}
 if(!words.has(prod))words.set(prod,[]);
 words.get(prod).push(key);
}
for(let size=3;size<=15;size++){
 const A=[2];
 function necklace(j,p){
   if(j>size){saveWord(A,size,p);return}
   const floor=A[j-p];
   for(let c=floor;c<=4;c++){
     if(j>=2&&c===2&&A[j-1]===2)continue;
     A[j]=c;necklace(j+1,c===floor?p:j);
   }
 }
 necklace(1,1);
}

// Check the necklace counts against an unquotiented word-count DP.
// Sum the minimal periods since each necklace of period p has p rotations.
const multiplicity=Array(16).fill(0);
for(let A of words.values())for(let k of A){
 let digits=[];while(k>1){digits.push(k%3);k=Math.floor(k/3)}
 let n=digits.length,p=1;
 while(!digits.every((x,i)=>x===digits[(i+p)%n]))p++;
 multiplicity[n]+=p;
}
for(let n=3;n<=15;n++){
 let cnt=0;
 for(let x=0;x<=2;x++){
   let a=Number(x===0),b=1-a;
   for(let i=1;i<n;i++)[a,b]=[b,2*(a+b)];
   cnt+=b+(x===0?0:a);
 }
 assert.equal(cnt,multiplicity[n]);
}
const groups=Array.from({length:2750},()=>[]);
for(let [prod,A] of words)for(let q=23;q<2750;q++)
 if(prod%q===1||prod%q===q-1)groups[q].push(A);
const counts={words:0,products:words.size,scanned:0,cycles:0,visits:0,filled:0,checks:0};
for(let H of words.values())counts.words+=H.length;
const exceptions=[],rows=[];
for(let q=23;q<2750;q++){
 if(q>=410&&!groups[q].length)continue;
 let units=[],iv=new Int32Array(q),W=new Int32Array(q);
 const norm=x=>Math.min(x,q-x);
 const Q=BigInt(q*q);
 for(let x=1;2*x<q;x++){
   if(gcd(q,x)===1){
     units.push(x);
     let a=q,b=x,u=0,v=1;
     while(b){const k=Math.floor(a/b);[a,b]=[b,a-k*b];[u,v]=[v,u-k*v]}
     iv[x]=(q+u)%q;assert.equal(iv[x]*x%q,1);
   }
   const z=10n*BigInt(x*x);
   const den=BigInt(x)*(390n*Q**2n-65n*z*Q+3n*z*z);
   let w=Number((390n*BigInt(M)*Q**2n+den-1n)/den);
   W[q-x]=W[x]=x===1?w:Math.min(w,W[x-1]);
 }
 if(units.length<11)continue;
 const N=units.length,isPrime=(2*N===q-1);
 const row={q,cycles:0,visits:0,filled:0,checks:0};
 const R=[],blocked=new Uint8Array(q),order=new Array(q);
 const full=(1n<<BigInt(q))-1n,limit=BigInt(q);
 const X=Array.from(iv,z=>BigInt(norm(z)));
 const tr=(A,y)=>((A<<X[y])&full)|(A>>(limit-X[y]));
 const top=[0];for(let i=1;i<=14;i++)top.push(top.at(-1)+(W[units[i]]||0));
 function prove(){
   row.checks++;
   // Test every signing. The first class has positive sign by simultaneous
   // negation. A proper group must be zero-sum-free; a full group minimal.
   const P=[1],L=[0,1];
   function signs(i){
      if(i===R.length){
         if(!isPrime||L.at(-1)===0)exceptions.push({q,P:P.slice()});
         return;
      }
      const n=L.length;
      for(let a of [iv[R[i]],q-iv[R[i]]]){
        let ok=true;
        for(let j=0;j<n;j++){
          const z=(L[j]+a)%q;
          if(!z&&(i+1<R.length||j+1<n)){ok=false;break}
          L.push(z);
        }
        if(ok){P.push(a);signs(i+1);P.pop()}
        L.length=n;
      }
   }
   signs(1);
 }
 function walk(B,U,offset){
    row.visits++;
    const k=R.length,l=15-k;
    let worst=-1,leader=0;
    for(let i=k-1;i>=0;i--){
      const a=R[i],v=iv[a];let need=M;
      for(let j=0;j<k;j++)if(i!==j)need-=W[v*R[j]%q];
      if(need>top[l])return;
      if(need>worst){worst=need;leader=a}
    }
    if(k>=11&&worst<=0)prove();
    if(!l)return;
    // Maintain residues with exactly one expression for each proper subset.
    for(let i=offset;i<k;i++){
       const y=R[i],moves=tr(B,y);
       U=(U&~moves)|(tr(U,y)&~B);
       if(!U){row.filled++;return}
       B|=moves;
    }
    if(B===full&&k<10){row.filled++;return}
    if(!leader)leader=1;
    const V=order[leader]??=Uint16Array.from(units,y=>norm(leader*y%q));
    const free=[];
    for(let j=1;j<N;j++){
      const y=V[j];if(blocked[y])continue;
      let m=0,z=0;
      for(let i=j;i<N&&m<l;i++)if(!blocked[V[i]]){m++;z+=W[units[i]]}
      if(z<worst||m+k<11)break;
      free.push(y);blocked[y]=1;R.push(y);
      walk(B,U,k);
      R.pop();
    }
    for(let x of free)blocked[x]=0;
 }
 if(q<410){
   blocked.fill(1,1,5);R.push(1);walk(1n,1n,0);R.pop();blocked.fill(0);
 }
 // A shortest 2,3,4 cycle has no consecutive 2's and no shortcut.
 // Its rotation with smallest label word can be scaled to start at 1.
 for(let batch of groups[q])cycle:for(let key of batch){
   counts.scanned++;
   let z=1,C=[];
   while(key>1){
      const t=norm(z);
      if(C.includes(t))continue cycle;
      C.push(t);z=z*(2+key%3)%q;key=Math.floor(key/3);
   }
   assert.equal(norm(z),1);
   for(let x of C){
      let m=0;
      for(let b=2;b<=4;b++)if(C.includes(norm(x*b%q)))m++;
      if(m!==1)continue cycle;
   }
   row.cycles++;
   for(let a of C){blocked[a]=1;R.push(a)}
   walk(1n,1n,0);R.length=0;
   for(let a of C)blocked[a]=0;
 }
 for(let key of ['cycles','visits','filled','checks'])counts[key]+=row[key];
 if(row.visits)rows.push(row);
 if(process.env.PROGRESS&&q%40===1)console.error(q,row.visits,row.checks,counts.visits,exceptions.length);
}
console.log(JSON.stringify({counts,multiplicity,exceptions,rows},null,2));
