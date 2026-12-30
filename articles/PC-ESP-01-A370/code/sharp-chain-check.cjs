'use strict';
// Second arithmetic check. Uses prime sieve, outward scaled integers,
// and no fractions or routines from 179-check.cjs.
const verify=require('node:assert/strict');
const composite=new Uint8Array(1000001),s=10n**18n;
const up=(v,w)=>(v+w-1n)/w,ratio=(v,w)=>up(v*s,w);
let e=s,lo=s,primeCount=0,countRange=0,values=new Map;
for(let i=2;i<=1000000;i++){
 if(!composite[i]){
   for(let j=i*i;j<=1000000;j+=i)composite[j]=1;
   const a=BigInt(i);e=up(e*a,a-1n);lo=lo*a/(a-1n);
   if(i<=1600){primeCount++;if(i>=29)countRange++}
 }
 if([3,5,7,13,1600,16000,1000000].includes(i))values.set(i,[lo,e]);
}
verify.equal(primeCount,251);verify(countRange<=250);verify(5n*values.get(1600)[1]<66n*s);
for(const [P,k,f,to] of [[1000000n,5000n,512n,26n],[16000n,300n,26n,18n]]){
 const E=values.get(Number(P))[1];
 verify(E*(P+k)<s*P*to);
 verify(s/4n+up(E*k,P)+ratio(2n*(f+20n),k-7n)<972n*s/1000n);
}
const check=(z)=>{verify(1000n*z<999n*s);return String(z)};
function B(D,p){
   const den=D*p-2000n;
   return p*s/1000n+ratio(2n*(141n*p+50000n),10n*den)
}
const costs=[
 check(up(values.get(1600)[1],16n)+56n*s/1000n+ratio(2n*(18n*56n+5000n),3200n*56n-2000n)),
 check(315n*s/1000n+ratio(2n*(18n*315n+5000n),101n*315n)),
 check(B(2048n,70n)+ratio(141n,170n)),
 check(B(1024n,100n)+ratio(141n,190n)),
 check(B(300n,180n)+ratio(141n,290n)),
 check(B(2600n,62n)+values.get(13)[1]-values.get(7)[0]+ratio(141n*24n**4n,10n*143n**4n)),
 check(B(560n,135n)+values.get(7)[1]-values.get(5)[0]+ratio(141n,10n*7n**3n)),
 check(B(1000n,100n)+values.get(5)[1]-values.get(3)[0]+ratio(141n,10n*5n**5n))
];
verify(100n*values.get(1600)[1]*17n<1410n*16n*s);
verify(B(2048n,70n)*1000n<155n*s);
let bound=100n+4096n+300n*250n;
// Round each recurrence further upward.
for(const q of [7801n,1121n,4001n])bound*=q;
verify(bound<2n**52n);
const K=180n,C=1n<<52n,V=1n<<82n;
verify(B(K,250n)*100n<65n*s);
const odd=K*(C+2n*K*(8n*C+1n)+1n);
verify(odd<=18n*K*K*C);
verify(100n*((V+1n)+8n*K*odd)<=192n*V);
console.log(JSON.stringify({primeCount,countRange,scale:String(s),costs,looserHeight:String(bound),oddCoefficient:String(odd)},null,2));
