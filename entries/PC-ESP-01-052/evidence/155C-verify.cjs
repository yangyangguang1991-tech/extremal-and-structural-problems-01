"use strict";
// Exact rational checks for 155C. Parser adapted from 149J. No external dependencies.
// Run with node ./155C-verify.cjs
// Accepted inputs are fixed decimal expressions with + - * / ^ ( ).
function gcd(a,b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a,b] = [b,a%b];
  return a;
}
function ratio(a,b=1n) {
  if (b===0n) throw Error("Zero denominator");
  if (b<0n) {a=-a;b=-b;}
  const g=gcd(a,b);
  return [a/g,b/g];
}
function binary([a,b],op,[c,d]) {
  switch(op) {
    case "+": return ratio(a*d+b*c,b*d);
    case "-": return ratio(a*d-b*c,b*d);
    case "*": return ratio(a*c,b*d);
    case "/": return ratio(a*d,b*c);
    case "^":
      if(d!==1n || c<0n) throw Error("Bad exponent");
      return ratio(a**c,b**c);
    default: throw Error("Unexpected operation");
  }
}
const env = {};
function calc(source) {
  const words=source.replace(/\s/g,"").match(/[0-9]*\.[0-9]+|[0-9]+|[a-zA-Z][a-zA-Z0-9]*|./g);
  const priority={"+":1,"-":1,"*":2,"/":2,"^":3};
  let i=0;
  function read(min) {
    const w=words[i++];
    let x;
    if(w==="(") {
      x=read(0);
      if(words[i++]!==")") throw Error(source);
    } else if(w==="-") {
      x=binary(ratio(0n),"-",read(3));
    } else if(env[w]) {
      x=env[w];
    } else {
      const [a,b=""]=w.split(".");
      x=ratio(BigInt(a+b),10n**BigInt(b.length));
    }
    while(priority[words[i]]>=min) {
      const op=words[i++];
      x=binary(x,op,read(priority[op]+1));
    }
    return x;
  }
  const value=read(0);
  if(i!==words.length) throw Error(source);
  return value;
}
function letq(name,s) { env[name]=calc(s); }
let checked=0;
function lt(s) {
  const list=s.split("<");
  if(list.length<2) throw Error(s);
  for(let i=1;i<list.length;i++) {
    if(binary(calc(list[i-1]),"-",calc(list[i]))[0]>=0n) throw Error(s);
    checked++;
  }
}
function sqrtFloor(x) {
  let lo=0n,hi=1n;
  while (hi*hi<=x)hi*=2n;
  while (hi-lo>1n) {
    const m=(lo+hi)/2n;
    if(m*m>x)hi=m;else lo=m;
  }
  if(lo*lo>x||(lo+1n)**2n<=x)throw Error("Bad square root");
  return lo;
}
const scale=10n**14n;
for (const n of [3,4]) {
  letq("n",String(n));letq("d","n+1");
  letq("M",n===3?"0.42":"0.35");
  letq("P","M/(1-M)");letq("H","M/(2*(1-M)^3)");
  lt("P<0.73");lt("P^2<0.54");lt("H<1.08");lt("2<(2+n)*P");
  for(let k=1;k<=12;k++) {
    const f=n===3?6n:24n,lambda=BigInt(k*(k+n-1));
    const l=sqrtFloor((scale*f)**2n/(lambda**BigInt(n)));
    env["lo"+k]=ratio(l,scale);
    env["hi"+k]=ratio(l+1n,scale);
  }
  letq("R","(1-1/d)/(1-M)+1/(d-1)");
  lt("1-1/d<R");lt("0.5<d*lo2");
  letq("L","2/(d+2)*(d*hi2-(d*hi2-0.5)*R/(1-1/d))");
  for(let k=0;k<=11;k++){
    letq("w"+k,k===2?"2":"1");
    letq("v"+k,k===2?"3":"1");
    if(k<2) {letq("e"+k,"0");letq("h"+k,"0");continue;}
    letq("k",String(k));
    letq("U",n===3?"(k+3)*(2*k+3)/(2*k*(k+2)^3)":"4*(k+4)/(k*(k+3)^2)");
    letq("A","(k+n-1)/(2*k+n-1)");
    letq("C","1+(2*P-(k+n)*P^2)*U");
    lt("0<C");
    letq("D","lo"+(k+1)+"*A*C+"+(k===2?"L":"lo"+(k-1)+"*(1-A)"));
    letq("e"+k,"0.26*(2*P+(k+1)*P^2)*U*hi"+(k+1));
    letq("h"+k,"H*U*hi"+(k+1));
    letq("cost","(e"+k+"/w"+k+"+h"+k+"/v"+k+"+e"+(k-2)+"*w"+(k-2)+"+h"+(k-1)+"*v"+(k-1)+")/2");
    letq("rem","(D-cost)/hi"+k);
    lt(k===2?"0.0019<rem":"0.11<rem");
    const [a,b]=env.rem;
    console.log("n="+n,"k="+k,"normalized margin >",(a*1000000n/b).toString()+"e-6");
  }
}
lt("0.54*14*4/100<1");
lt("0.42<12/27");
lt("(12*15/(11*14))^2<1.6");
lt("0.26*(2*0.73+11*0.54)*4/100<0.08");
lt("1.08*4/100<0.044");
lt("(0.08*2.6+2*0.044)/2<0.42");
console.log("155C:",checked,"exact inequalities passed.");
