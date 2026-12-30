'use strict';
// Exact binomial moment tests. No floating point root estimates are used.
function check(ok,msg='certificate mismatch'){if(!ok)throw Error(msg);}
function range(n){return Array.from({length:n+1},(_,i)=>i);}
function masses(n){
 const B=[1n];
 for(let i=1;i<=n;i++)B.push(B[i-1]*BigInt(n+1-i)/BigInt(i));
 return B;
}
function value(B,I,extra=0,skip=-1){
 let sum=0n;
 for(let x=0;x<B.length;x++){
   let p=B[x]*BigInt(x)**BigInt(extra);
   for(const t of I)if(t!==skip){p*=BigInt(x-t);if(!p)break;}
   sum+=p;
 }
 return sum;
}
function certify(n,Y,I,k){
 // Direct Lagrange formula at the proposed nodes. If needed, also verify
 // the moments of x^s times their monic product after polynomial division.
 const B=masses(n),r=I.length;
 check(r>0 && r<=k+1 && new Set(I).size===r && I.every(i=>Y.includes(i)));
 const W=[];
 for(const t of I){
   let num=value(B,I,0,t),den=1n;
   for(const j of I)if(t!==j)den*=BigInt(t-j);
   check(num*den>=0n,'negative mass');
   W.push([num,den<<BigInt(n)]);
 }
 for(let e=0;e<=k-r;e++)check(!value(B,I,e));
 if(k<n){
   // Witness of failure at the very next degree.
   const e=k+1-r, delta=value(B,I,e);check(delta!==0n);
   for(let y of Y){
     let p=BigInt(y)**BigInt(e);
     for(const t of I)p*=BigInt(y-t);
     check(delta*p<=0n,'separator');
   }
 }
 return W;
}
const trace=[];
function optimum(n,Y){
 check(Y.length>0);
 const B=masses(n);
 let I=[],N=[],p=0;
 const abs=x=>x<0n?-x:x;
 const finish=k=>{const W=certify(n,Y,I,k);trace.push([n,Y,k,I.slice()]);return {k,p,I,W};};
 for(let r=0;r<=n;r++){
   let delta=value(B,I,r-I.length);
   for(;;){
     if(++p>2000000)throw Error('pivot budget exhausted');
     let j,loc=0;
     for(let y of Y){
       while(loc<I.length && I[loc]<y)loc++;
       if(I[loc]===y)continue;
       if((I.length-loc)%2?delta<=0n:delta>=0n){j=y;break;}
     }
     if(j===undefined&&delta!==0n)return finish(r-1);
     if(j===undefined)break;
     let e=-1,best=abs(delta);
     if(delta!==0n){
       for(let l=0;l<I.length;l++){
         const t=I[l];
         const isNegative=((I.length-1-l+(t<j?1:0))%2)===1;
         if(isNegative!==(delta>0n))continue;
         const val=abs(BigInt(t-j)*N[l]);
         if(val<best){best=val;e=l;}
       }
     }
     if(e<0){
       N=N.map((a,i)=>delta+BigInt(I[i]-j)*a);
       N.splice(loc,0,delta);I.splice(loc,0,j);
       break;
     }
     const y=I[e], u=N[e], t=BigInt(y-j)*u;
     delta+=t;
     N=N.map((a,i)=>i===e?a:(BigInt(I[i]-j)*a-t)/BigInt(I[i]-y));
     I.splice(e,1);N.splice(e,1);
     if(e<loc)loc--;
     I.splice(loc,0,j);N.splice(loc,0,u);
   }
 }
 return finish(n);
}
function bound(n,k,shift){
 if(k%2===0){n--;k--;}
 const d=(k-1)/2;
 function test(a){
   const diag=j=>BigInt(n-2*a)*BigInt(shift?n+1-2*j:1);
   let v=1n,u=diag(0);
   for(let j=1;j<=d;j++){
     if(u<=0n)return false;
     let x=BigInt(j)*BigInt(n+1-j+(shift?1:0));
     if(shift)x*=BigInt(n+2-2*j)**2n;
     [u,v]=[diag(j)*u-x*v,u];
   }
   return u>=0n;
 }
 let a=0,b=Math.floor(n/2)+1;
 while(b>a+1){let c=(a+b)>>1;if(test(c))a=c;else b=c;}
 return a;
}
function radius(limit){
 let R=[],S=[],count=0,gaps=0,lower=[],upper=[],intervals=0;
 for(let n=1;n<=limit;n++){
   R[n]=range(n).map(()=>0); S[n]=range(n).map(()=>0);
   for(let a=1;2*a<=n;a++){
     const arr=range(n).slice(a);
     let r=optimum(n,arr).k,s=optimum(n,arr.filter(j=>j<=n-a)).k;
     for(let j=1;j<=r;j++)R[n][j]=a;
     for(let j=1;j<=s;j++)S[n][j]=a;
     intervals+=2;
   }
   for(let k=1;k<=n;k++){
     count++;
     let a=R[n][k],lo=bound(n,k,true),hi=bound(n,k,false);
     check(lo<=a && a<=hi && hi-lo<=1,'radius');
     if(k%2===0)check(a===R[n-1][k-1],'even');
     check(S[n][k]===(k%2===1?a:k===n?0:R[n][k+1]),'symmetric');
     if(lo!==hi){
       gaps++;
       (a===lo?lower:upper).push([n,k,lo,hi,a]);
     }
   }
 }
 return {limit,count,intervals,gaps,firstLower:lower.slice(0,5),firstUpper:upper.slice(0,5),
         lower:lower.length,upper:upper.length};
}
function mods(queries){
 for(const [n,m] of queries){
   let single=[],avoid=[];
   for(let c=0;c<m;c++){
     single.push(optimum(n,range(n).filter(x=>x%m===c)).k);
     avoid.push(optimum(n,range(n).filter(x=>x%m!==c)).k);
   }
   // Queries have already been recorded.
 }
}
radius(64);mods([[30,3],[60,3],[90,3],[120,3],[120,4],[120,5]]);
console.log(JSON.stringify(trace));
