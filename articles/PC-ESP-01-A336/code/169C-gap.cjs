'use strict';
// Independent thresholds for 3..15 points, via inclusion/exclusion.
const assert=require('node:assert/strict');
const M=10000000;
function up(a,b){
 const c=Math.ceil(a/b);
 if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||!Number.isSafeInteger(c*b)||c*b<a||(c-1)*b>=a)throw Error('rounding check');
 return c;
}
const report=[];
function check(D,start){let n=15;
 const C=up(M*3,D*2);
 const u=r=>up(M,r)+C;
 const bound=x=>up(M*2*x,D)+C;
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
 let branch=0,dead=0,largest=1;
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
 search(start);return {D,start,branch,dead,largest};}
report.push(check(2750,3));
report.push(check(410,5));
console.log(JSON.stringify(report,null,2));
