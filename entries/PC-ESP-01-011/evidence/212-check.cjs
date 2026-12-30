'use strict';
// Exact purity for a rank-1407, simple-spectrum test at the endpoint.
const assert=require('node:assert/strict');
const {sum,range,direct}=require('./206-check.cjs');
const gcd=(x,y)=>y?gcd(y,x%y):x;
const dot=x=>sum(x.map(u=>u*u));
const q=range(1405).map(i=>100001n+BigInt(i)),S=dot(q);
const m=3674011n,R=S-m*m,H=S+m*m;
const a=[5n*H,R,...q.map(x=>2n*m*x).reverse()];
assert(a.every((x,i)=>x>0n&&(i===0||x<a[i-1])));
assert.equal(dot(a.slice(1)),H**2n);
assert.equal(dot(a),26n*H**2n);
const M=sum(a.slice(1));
assert(2n*M<75n*H&&10000n*M>14998n*25n*H);
assert(4*1406<=9*625&&4*1407>9*625);
const v=a.concat(range(2048-a.length).map(()=>0n));
const num=direct(v),den=dot(v)**4n,g=gcd(num,den);
assert(num>=v[0]**8n&&num<=den);
console.log(JSON.stringify({rank:a.length,dimension:v.length,S:String(S),m:String(m),R:String(R),H:String(H),
  tailSum:String(M),p:'25/26',tTimesTailSum:M+'/'+(25n*H),purity:(num/g)+'/'+(den/g)},null,2));
