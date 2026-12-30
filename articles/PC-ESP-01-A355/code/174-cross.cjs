'use strict';
const ok=require('node:assert/strict');
const Q=10n**30n,DEN=10n**15n,bottom=3141592653589793n,top=bottom+1n;
// Exact Taylor terms for sin(pi * n / d), n/d in [0,1/2].
// The close bounds on pi also follow from the independent Machin check.
function sin(n,d){
  ok.ok(n>=0n&&2n*n<=d);
  let a=bottom*n,b=top*n,h=DEN*d,lo=0n,hi=0n;
  for(let j=0;j<=14;j++){
    const u=Q*a/h,v=Q*b/h+1n;
    if(j%2){lo-=v;hi-=u}
    else{if(j<14)lo+=u;hi+=v}
    a*=bottom*n*bottom*n;b*=top*n*top*n;
    h*=DEN*d*DEN*d*BigInt((2*j+2)*(2*j+3));
  }
  return [lo,hi];
}
function independentBound(k){
  const q=(2n**BigInt(k)-1n)/3n;
  const T=l=>2n**BigInt(l),A=[];
  for(let l=1;l<k;l++){
     let r=T(k-l)%q;if(2n*r>q)r=q-r;
     A[l]=sin(r,q);ok.ok(A[l][0]>0n);
  }
  const right=2n*Q*Q/A[1][0]+1n;
  const B=[],C=[];
  let base=0n,slope=0n;
  for(let l=2;l<k-1;l++){
    const t=sin(1n,T(l))[0];
    B[l]=2n*t*t/A[l][1];
    C[l]=2n*top*sin(2n,T(l))[1]*Q/(DEN*A[l][0])+1n;
    base+=B[l];slope+=C[l];
  }
  function one(l,d,delta){
    const u=delta*q-d*T(l);
    if(u<=0n)return 0n;
    let a=sin(u,q*T(l))[0];return 2n*a*a/A[l][1];
  }
  // Necessity from a tangent lower bound for 1-cos(2*pi*t) on [0,1/4].
  let cap=0n;
  for(let d=1n;d<=80n*BigInt(k)&&10n*d<q;d+=2n){
    if(285n*Q*d*d+100n*q*base<=100n*(q*right+d*slope))cap=d;
  }
  let initial=Number(cap);
  ok.ok(cap>=1n);
  if(k===12){
    for(let d=11n;d<=cap;d+=2n){
      const t=sin(d,q)[0];
      let m=2n*t*t/A[k-1][1];
      for(let l=2;l<k-1;l++)m+=one(l,d,1n);
      ok.ok(m>right);
    }
    cap=9n;
  }
  let bits=null;
  if(k>=12){
    for(let l=3;l<k-1;l++){
      if(T(l)<=3n*cap+3n)continue;
      let cost=(base-B[l]+one(l,cap,3n))*q-cap*(slope-C[l]);
      if(k===12){
        cost=0n;
        for(let i=2;i<k;i++)cost+=q*one(i,cap,i===l?3n:1n);
      }
      if(cost>q*right){bits=l;break}
    }
    ok.ok(bits!==null);
  }
  return {k,initial,cap:Number(cap),bits};
}
// Build a different prime-field witness. A projected linear functional
// on the group-ring geometric sums suffices to rule out exact zeros.
function mod(x,p){return (x%p+p)%p}
function field(q){
  let p=Math.ceil(7000000/q)*q+1;
  function isprime(x){for(let a=2;a*a<=x;a++)if(x%a===0)return false;return true}
  while(!isprime(p))p+=q;
  ok.ok(p*p<Number.MAX_SAFE_INTEGER);
  function root(){
     for(let a=3;a<p;a++){
       let r=1;
       for(let j=0;j<(p-1)/q;j++)r=r*a%p;
       let v=1,z=[];
       do{z.push(v);v=v*r%p}while(v!==1&&z.length<=q);
       if(z.length===q)return z;
     }
     throw Error('primitive root');
  }
  const Z=root();
  // (1-z)/(1-z^u) is the sum of z^(ju) over 0<=j<1/u mod q.
  const tables=new Map();
  function value(u,v){
     u=mod(u,q);v=mod(v,q);let A=tables.get(u);
     if(!A){
       let inv=1;while(inv*u%q!==1){inv++;ok.ok(inv<q)}
       A=Array.from({length:q},(_,v)=>{
         let a=0,b=0;
         for(let j=0;j<inv;j++){
           a+=Z[(v+j*u)%q];b+=Z[2*(v+j*u)%q];
         }
         return (a%p+(b%p)*7919)%p;
       });
       tables.set(u,A);
     }
     return A[v];
  }
  return {p,z:Z[1],value};
}
function run(k,bound){
 const q=(2**k+(k%2?1:-1))/3, {p,z,value}=field(q);
 const h=Math.ceil(k/2),table=new Map();
 let first=0,second=0,matches=0;const hits=[];
 const H=(q+1)/2;
 function key(r,t){return mod(r,p)*q+mod(t,q)}
 function left(i,phase,sum,id){
   if(i===h){
      const t=key(sum,phase);let L=table.get(t);if(!L)table.set(t,L=[]);L.push(id);first++;return;
   }
   if(bound){
     const s=sum+value(2**i,phase+H*2**i);
     for(let d=-bound;d<=bound;d+=2)left(i+1,phase+d*2**i,s,id*(bound+1)+(d+bound)/2);
   }else{
     if(i===0){left(1,0,value(1,H),0);return}
     for(let b=0;b<2*q;b++)left(i+1,0,sum+value(b<q?2**i:-(2**i),b%q),id*2*q+b);
   }
 }
 function right(i,phase,sum,id){
   if(i<h){
     second++;const L=table.get(key(-sum,phase));if(!L)return;
     for(const j of L){matches++;hits.push([j,id])}
     return;
   }
   if(bound){
     for(let d=-bound;d<=bound;d+=2){
       const c=phase-d*2**i;
       right(i-1,c,sum+value(2**i,c+H*2**i),id*(bound+1)+(d+bound)/2);
     }
   }else{
     for(let b=0;b<2*q;b++)right(i-1,0,sum+value(b<q?2**i:-(2**i),b%q),id*2*q+b);
   }
 }
 // Tiny cases split the k-1 non-anchor terms evenly with the larger
 // half on the right. Rebalance odd k by putting the anchor in the first half.
 left(0,0,0,0);right(k-1,0,0,0);
 const expected=[];
 for(const sign of k%2?[]:(bound?[-1,1]:[-1,0,1])){
   let a=0,b=0;
   for(let i=0;i<h;i++){
     if(bound)a=a*(bound+1)+(sign*(-1)**i+bound)/2;
     else if(i)a=a*2*q+mod(H*2**i+sign*(1-(-2)**i)/3,q);
   }
   for(let i=k-1;i>=h;i--){
     if(bound)b=b*(bound+1)+(sign*(-1)**i+bound)/2;
     else b=b*2*q+mod(H*2**i+sign*(1-(-2)**i)/3,q);
   }
   expected.push([a,b]);
 }
 // Filter collisions by checking the conjugates with a second, uncombined
 // geometric sum. Use the polynomial formula directly at this root.
 function survives(pair){
   const v=[],u=[],diff=[];
   let [a,b]=pair,radix=bound?bound+1:2*q;
   function digit(i,x){
     if(bound)diff[i]=2*x-bound;
     else{v[i]=x%q;u[i]=x<q?2**i:-(2**i)}
   }
   for(let i=h-1;i>=(bound?0:1);i--){digit(i,a%radix);a=Math.floor(a/radix)}
   for(let i=h;i<k;i++){digit(i,b%radix);b=Math.floor(b/radix)}
   if(!bound){v[0]=H;u[0]=1}
   else{
     let c=0;for(let i=0;i<k;i++){
        u[i]=2**i;v[i]=mod(c+u[i]*H,q);c+=diff[i]*u[i];
     }ok.equal(mod(c,q),0);
   }
   let Z=[1];for(let i=1;i<q;i++)Z[i]=Z[i-1]*z%p;
   for(let e=1;e<q;e++){
     let g=e,t=q;while(t){[g,t]=[t,g%t]}if(g!==1)continue;
     let val=0;
     for(let i=0;i<k;i++){
        let prod=Z[v[i]*e%q];
        for(let j=0;j<k;j++)if(i!==j)prod=mod(prod*(1-Z[mod(u[j]*e,q)]),p);
        val+=prod;
     }
     if(val%p)return false;
   }
   return true;
 }
 const reduced=hits.filter(survives);
 const exact=reduced.filter(a=>expected.some(b=>a[0]===b[0]&&a[1]===b[1]));
 ok.equal(exact.length,expected.length);
 ok.equal(reduced.length,expected.length);return {k,q,p,z,first,second,matches,validated:exact.length};
}

const bounds=[];for(let k=8;k<=38;k+=2)bounds.push(independentBound(k));
const reductions=[5,6,7,8,10].map(k=>run(k,k<8?0:bounds[(k-8)/2].cap));
console.log(JSON.stringify({bounds,reductions},null,2));
