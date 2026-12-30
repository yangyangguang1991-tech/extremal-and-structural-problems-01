"use strict";
// Exact rational checks for 152C. Parser adapted from 149J. No external dependencies.
// Run with node ./152C-verify.cjs
// Accepted inputs are fixed decimal expressions with + - * / ^ ( ).
// The pi bound below is checked using Machin and alternating series.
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
function atanBound(n,count) {
  let a=ratio(0n);
  for(let j=0n;j<count;j++) {
    a=binary(a,j%2n===0n?"+":"-",ratio(1n,(2n*j+1n)*(n**(2n*j+1n))));
  }
  return a;
}
env.u=atanBound(5n,8n);
env.v=atanBound(239n,3n);
lt("3.14159265<16*u-4*v");
lt("5.226^8*81^6*3^3<27^8*(5*3.14159265)^6");
lt("7.8924^5*27^5*1024^4<1280^5*77^4*4");
letq("a","1.07136");
letq("t","5.226/(2*a)");
letq("r","2.6360020");
lt("r^2<1+t^2");
lt("8<a^4+2*a^2*(r+1/(1+r))");
lt("a^4<1.318");
letq("b","1.14472");
lt("16<b^5+10/3*b^3+7.8924*b");
lt("b^5<1.966");
console.log("152C PASS, exact inequalities checked =",checked);
