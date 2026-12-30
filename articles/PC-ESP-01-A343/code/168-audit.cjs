'use strict';
// Second search. Unknown period is bounded below by the floor (one smaller
// than in 168-prefix). Recompute demands from scratch at every larger set.
// Use binary inclusion/exclusion of a candidate instead of a loop over pivots.
const assert=require('node:assert/strict');
const M=10000000;
function up(a,b){
 const c=Math.ceil(a/b);
 if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||!Number.isSafeInteger(c*b)||c*b<a||(c-1)*b>=a)throw Error('rounding check');
 return c;
}
const report=[];
for(let n=9;n<=30;n++){
 const D=Number(7n**BigInt(n)/4n**BigInt(n));
 const C=up(M*3,D*2);
 const u=r=>up(M,r)+C;
 const bound=x=>up(M*2*x,D)+C;
 const facts=[1,2];for(let i=2;i<=n;i++)facts[i]=facts[i-1]+facts[i-2];
 const tail=facts.map(f=>up(15*M*f,D));tail[0]=0;
 const R=[1];
 function demands(){
   return R.map(x=>{
      let s=M;
      for(const y of R)if(x!==y){
         if(y%x===0){s-=u(y/x);continue}
         let b=x,h=y;while(h){let v=b%h;b=h;h=v}
         // g*D-y >= g*(D-y)
         s-=up(M*x,b*(D-y))+C;
      }
      return s;
   });
 }
 let sorted=0,branch=0,dead=0,largest=1;
 const omit=new Set();
 function search(floor){
   let l=n-R.length,d=demands();
   const undo=[];
   for(;;){
     branch++;
     let pivot=0,priority=-1,candidate;
     for(let i=0;i<R.length;i++){
       const x=R[i],c=bound(x);
       if(d[i]<=c*l)continue;
       let r=Math.max(2,up(floor,x)),best=0;
       while(omit.has(x*r))r++;
       let y=x*r;
       for(let j=0;j<l;j++){
          while(omit.has(x*r))r++;
          best+=Math.max(c,u(r++));
          if(best>=d[i])break;
       }
       if(best<d[i]){pivot=-1;break}
       if(d[i]>=priority){priority=d[i];pivot=x;candidate=y}
     }
     if(pivot===-1){dead++;break}
     if(pivot===0)throw Error('unresolved n='+n+' '+R+' '+d);
     assert.ok(2*candidate<D);
     largest=Math.max(largest,candidate);
     // 'omit' marks both elements already included and previously excluded.
     omit.add(candidate);undo.push(candidate);
     R.push(candidate);search(floor);R.pop();
     // Re-run with this point excluded; any row may become the new pivot.
   }
   for(const v of undo)omit.delete(v);
 }
 const width=n<=13?0:n<=17?23:n<=21?71:n<=24?250:800;
 function prefix(){
   sorted++;
   const l=n-R.length,z=Math.max(R[R.length-1]+1,3);
   if(!width||l===0){search(z);return}
   const d=demands();
   // The first possible new value is in [z,z+width) if some row
   // rules out z+width as a lower endpoint of the entire suffix.
   function excluded(start){
     for(let i=R.length-1;i>=0;i--){
        const x=R[i],c=bound(x);
        let s=d[i],v=up(start,x);
        for(let k=l;k>=0;k--){
           if(s>x*tail[k])return true;
           if(s<=0)break;
           s-=Math.max(c,u(v++));
        }
     }
     return false;
   }
   if(excluded(z))return;
   if(!excluded(z+width)){search(z);return}
   let lo=z,hi=z+width;
   while(hi>lo+1){const mid=Math.floor((lo+hi)/2);if(excluded(mid))hi=mid;else lo=mid}
   assert.ok(2*lo<D);
   largest=Math.max(largest,lo);
   for(let a=lo;a>=z;a--){R.push(a);prefix();R.pop()}
 }
 prefix();
 report.push({n,D,sorted,branch,dead,largest});
 if(process.env.PROGRESS)console.error(n,sorted,branch,dead,largest);
}
console.log(JSON.stringify(report,null,2));
