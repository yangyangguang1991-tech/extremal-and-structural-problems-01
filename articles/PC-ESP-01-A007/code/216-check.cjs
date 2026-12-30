'use strict';
// Exact rational checks for the numerical inequalities in manuscript 216.
// Inputs from 215 are checked against both outward sums, not assumed equal.
const assert = require('node:assert/strict');
const evidence = [require('./215-integrals.json'),require('./215-check.json')];
for (const e of evidence) {
  assert.equal(e.scale,10000000);
  assert.equal(e.upper.length,4);
  assert(e.upper.every((v,i)=>Number.isSafeInteger(v) && v>0 &&
    v < [8800000,27000000,65000000,8000000][i]));
}
function frac(a,b) {
  assert(b>0n);
  let x=a<0n?-a:a,y=b;
  while(y)[x,y]=[y,x%y];
  return [a/x,b/x];
}
function r(v) {
  if (Array.isArray(v))return v;
  const [a,b='']=String(v).split('.');
  return frac(BigInt(a+b),10n**BigInt(b.length));
}
const add=(...xs)=>xs.map(r).reduce(([a,b],[c,d])=>frac(a*d+b*c,b*d));
const mul=(...xs)=>xs.map(r).reduce(([a,b],[c,d])=>frac(a*c,b*d));
const sub=(u,v)=>add(u,mul(-1,v));
const div=(u,v)=>{const [a,b]=r(v);return mul(u,frac(b,a));};
const pow=(u,n)=>{const [a,b]=r(u); return frac(a**BigInt(n),b**BigInt(n));};
const sq=x=>pow(x,2);
let tests=0;
function lt(a,b) {
  assert(sub(b,a)[0]>0n,'expected '+r(a).join('/')+' < '+r(b).join('/'));
  tests++;
}
function series(x,start,step,last=44) {
  // Sum x^j/j! and majorize the remainder using the next term.
  let s=r(0),term=r(1);
  for(let j=0;j<=last;j++){
    if(j>=start && (j-start)%step===0)s=add(s,term);
    term=div(mul(term,x),j+1);
  }
  return [s,add(s,div(term,sub(1,div(x,last+2))))];
}
const expL=x=>series(x,0,1)[0],expU=x=>series(x,0,1)[1];
const scU=x=>div(series(x,1,2)[1],x);
const p='1.99',t=div(1,99),s=add(1,t),q=add(2,t);
const h='1.6',a='0.4';
lt(sq(scU(a)),'1.055');
lt(scU(a),'1.027');
lt(div(sub(series(a,0,2)[1],1),sq(a)),'0.50675');
lt(div(sub(scU('0.8'),1),sq(a)),'0.70');
const de=series(h,1,1),d3=series(h,3,1),d5=series(h,5,1);
const D=div(sub(div(d3[0],12),div(d5[1],120)),de[1]);
lt('0.0223',D);
assert.deepEqual(div('0.0223',sq(a)),r('0.139375'));
let H=r(0);
for(let i=1;i<=100;i++)H=add(H,div(1,i));
lt(101,expL('4.616'));lt('0.57',sub(H,'4.616'));
lt(add('0.43',mul('0.01','0.88')),'0.44');
lt(add('0.0044','0.44'),'0.45');
lt(1, mul('0.45',expL('0.8')));
lt(div(mul(div(29,11),sq(div(22,7))),12),sq('1.4732'));
lt(div(sq('0.45'),mul(2,sub(1,sq('0.45')))),sq('0.3564'));
lt(add('1.4732','0.3564'),'1.83');
lt(sq('1.83'),'3.36');
lt('2.9',expL('1.07'));lt(expU(div('2.9',99)),'1.031');
const high=sub('0.0223',div(add('0.88',mul('1.031','3.36')),198));
lt('0.00035',high);
lt(expU(mul(s,div(sq('0.8'),6))),'1.12');
lt(mul('1.12',s,div(4,6)),'0.76');
lt(mul('1.12',div(4,6)),'0.75');
lt(div(q,2),'1.006');
lt(mul(expU(div('0.027',99)),add('0.027',mul('1.006',sq('0.027')))),'0.03');
const cost=add(mul('0.88','0.76'),mul(2,'0.45','0.75'),mul('1.006','2.7'),mul('0.03','0.70'));
lt(cost,'4.1');
lt(pow(div(25,3),10),pow('3.14',19));
lt(add(2,div('1.0044','0.88')),'3.2');
const delta=div('0.01',p),rho=sub(div(1,2),delta);
lt('0.4949',rho);
assert.deepEqual(mul(10,p,rho),r('9.85'));
lt(1,mul('0.000053',expL('9.85')));
const tail=div(mul('3.2','0.000053',add(div(2,sq(rho)),div(mul(2,delta),pow(rho,3)))),sq(p));
lt(tail,'0.0004');
lt(mul(10,expU('0.1')),'11.1');
lt('0.88',sq('0.94'));
lt(sq('0.96'),mul(sq('0.97'),sub(1,sq('0.111'))));
lt(add(1,sq(mul(a,'1.027','0.5'))),pow('1.001',198));
const derivative=x=>sub(mul('0.82',add(1,sq(x))),mul(2,x));
lt(derivative('1.91'),0);lt(0,derivative('1.92'));
lt(add(1,sq('1.92')),expL(mul('1.91','0.82')));
lt(mul(pow(mul('1.006','1.001','0.82'),4),pow('0.8',3)),pow('0.70',4));
lt(add(1,mul('0.169',sq(a)),mul(a,'1.027','0.5')),'1.24');
lt('1.24',expL('0.216'));
lt(mul(add(3,t,mul(2,'0.216')),expU(mul('0.216',t))),'3.6');
lt(add(1,sq(div('0.8','3.14'))),expL('0.08'));
lt(1,mul('0.4',expL(1)));
lt(add('3.6',mul(2,add('0.04','1.4'))),'6.7');
lt(mul('6.5',sq('0.97')),sq('2.5'));
lt(div('0.97',99),sq('0.099'));
const low=sub(sub('0.139375',mul('0.70','0.099')),div(add('2.05','2.5'),99));
lt('0.023',low);
lt('0.0003',div('0.023','1.12'));lt('0.0003',high);
function floorUnits(x) {const [n,d]=mul(x,1000000);return Number(n/d);}
console.log(JSON.stringify({
  rationalComparisons:tests,
  certificates215:evidence.map(x=>x.cells),
  scale:1000000,
  D_lower:floorUnits(D),
  high_log_margin_lower:floorUnits(high),
  low_power_margin_lower:floorUnits(low),
  uniform_log_coefficient:300
},null,2));
