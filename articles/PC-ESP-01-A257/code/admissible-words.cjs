'use strict';
// Direct test of the two deletion conditions, then a matching in the
// allowed cube with the isolated zero removed.
const assert=require('node:assert/strict');
for(let r=5;r<=18;r++){
 const n=1<<r, wt=new Uint8Array(n),ok=new Uint8Array(n),L=[];
 let odd=0;
 for(let x=1;x<n;x++)wt[x]=wt[x>>1]+(x&1);
 each:for(let x=0;x<n;x++){
    for(let j=0;j<r;j++){
       const b=(1<<((r+j-1)%r))|(1<<((j+1)%r));
       if(wt[(x^b)&~(1<<j)]<2)continue each;
    }
    ok[x]=1;
    if(wt[x]&1)odd++;else if(x)L.push(x);
 }
 assert(ok[0]);for(let i=0;i<r;i++)assert(!ok[1<<i]);
 const mate=new Int32Array(n),D=new Int32Array(n),Q=new Int32Array(n);
 function bfs(){
    let m=0,found=false;
    for(let a of L){D[a]=mate[a]?-1:0;if(!mate[a])Q[m++]=a}
    for(let j=0;j<m;j++){
       const a=Q[j];
       for(let k=0;k<r;k++){
         let b=a^(1<<k);if(!ok[b])continue;
         let x=mate[b];
         if(!x)found=true;
         else if(D[x]<0){D[x]=D[a]+1;Q[m++]=x}
       }
    }
    return found
 }
 function augment(a){
    for(let k=0;k<r;k++){
       const b=a^(1<<k);if(!ok[b])continue;
       const x=mate[b];
       if(!x||(D[x]===D[a]+1&&augment(x))){
          mate[a]=b;mate[b]=a;return true
       }
    }
    D[a]=-1;return false
 }
 let size=0;
 while(bfs())for(let x of L)if(!mate[x]&&augment(x))size++;
 let R=new Set();
 for(let x of L)if(mate[x]){
    let y=mate[x];
    assert(ok[y]&&mate[y]===x&&wt[x^y]===1&&!R.has(y));
    R.add(y)
 }
 assert.equal(R.size,size);
 console.log(r,L.length,odd,size,1+L.length+odd-size);
 if(r<=6){
   let list=Array.from(ok.keys()).filter(x=>ok[x]),ans=0;
   trial:for(let m=0;m<(1<<list.length);m++){
      let a=list.filter((x,j)=>m&(1<<j));
      for(let x of a)for(let y of a)if(x<y&&wt[x^y]<2)continue trial;
      ans=Math.max(ans,a.length)
   }
   assert.equal(ans,1+L.length+odd-size);
   assert.equal(ans,r===5?2:10)
 }
 if(r>=7){
    assert.equal(odd,(n>>1)-r*(r-2));
    assert.equal(L.length,odd-1);assert.equal(size,L.length)
 }
}
