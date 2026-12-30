'use strict';
const assert=require('node:assert/strict');
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
function ceil(a,b){
 const t=Math.ceil(a/b);
 assert.ok(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&Number.isSafeInteger(t*b)&&t*b>=a&&(t-1)*b<a);
 return t
}
// Main proof constants; no floating point square roots are needed.
// 3 sqrt(2) < 17/4.  27^2/16 < 512/9.
// sqrt(123/4) < 111/20. 3(111/20+15/2)^2 < 512.
// Consecutive bracket ratio < (57/8+15/2)/(11/2+15/2)=9/8.
assert.ok(18*16<17**2 && 9*27**2<16*512);
assert.ok(123*100<111**2 && 3*(111+150)**2 < 512*400);
assert.ok(203*16<57**2&&11**2<123);
assert.equal((57+60)*8,(44+60)*9);
assert.ok(7*9**2<9*8**2);
assert.ok(10**2*4<512 && 33**2<2048);
assert.ok(512*3>=36&&512*9>=36*4&&9<4*3);
// Beginning from the last vertex 1, compute actual inverse powers of two.
// Test every possible outside row with no successor in the path, and 1 itself.
// Separately maximize the earlier-row reciprocal sum over divisibility chains.
const S=10000000;
let pathRows=0,chainRows=0,pairs=0,worst={sum:0},splitTests=0;
for(let q=7;q<=511;q++){
 const norm=x=>Math.min(x%q,q-x%q),U=[],inv=new Int32Array(q);
 for(let j=1;2*j<q;j++)if(gcd(q,j)===1){
    let a=1;while(j*a%q!==1)a++;inv[j]=a;U.push(j);
 }
 for(let x of U){
   const best=new Int32Array(x+1);
   for(let y of U){
     if(y>=x)break;
     let r=norm(inv[x]*y),v=best[y]+ceil(S*q,r*x);pairs++;
     if(v>worst.sum)worst={q,x,y,sum:v};
     assert.ok(v<10*S);
     for(let t=y+y;t<x;t+=y)if(v>best[t])best[t]=v;
   }
   chainRows++;
 }
 const P=[1];
 for(let b=1;2**b<=3*q-1;b++){
   if(b>1){
     if(q%2===0)break;
     let r=norm(P.at(-1)*inv[2]);
     if(P.includes(r))break;
     P.push(r);
   }
   if(P.includes(norm(2)))continue;
   for(let x of U){
     if(x!==1&&(P.includes(x)||P.includes(norm(2*x))||2**b>2*q-2))continue;
     let sum=0;
     for(let j=0;j<b;j++){
       if(x===1&&j===0)continue;
       const r=norm(inv[x]*P[j]);assert.ok(r>=3);
       assert.ok((2**j)*x*r>=q-1);
       sum+=ceil(S,r);
     }
     pathRows++;
     for(let h=0;h<=b+2;h++){
        // Cross multiply sum/S <= 2/3 + 2^(h+1)/q + 2^(b-h) x/(q-1).
        const Q=BigInt(q),H=1n<<BigInt(h),Z=BigInt(2**b*x);
        assert.ok(3n*BigInt(sum)*Q*H*(Q-1n)<=BigInt(S)*(2n*Q*H*(Q-1n)+6n*H*H*(Q-1n)+3n*Q*Z));
        splitTests++;
     }
   }
 }
}
console.log(JSON.stringify({qMin:7,qMax:511,pathRows,splitTests,chainRows,pairs,scale:S,worst},null,2));
