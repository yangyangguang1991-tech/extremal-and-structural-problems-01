"use strict";
// Exact rational checks for 155B. No external dependencies.
// Run with node 155B-verify.cjs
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
lt("(15/8)^3<2.6^2");
lt("(18/10)^2<3.3");
lt("36/8^3<0.266^2");
lt("36/15^3<0.104^2");
lt("24/18^2<0.075");
for (const n of [3,4]) {
  letq("n",String(n));
  letq("d","n+1");
  letq("b","2/5");
  letq("H","2/(n+3/(n+2))");
  letq("U",n===3?"(1+2.6)/2":"(1+3.3)/2");
  letq("g2",n===3?"0.266":"24/10^2");
  letq("g3",n===3?"0.104":"0.075");
  letq("z","2*b*(2+d/2)-4*d/(n+3)");
  lt("2*b*((d+b+d*U)/(2*n^2)+H)<1");
  lt("0<z");
  lt("2*d*g2+z*g3<d*(d-b)/(d+2)");
}
console.log("155B: "+checked+" exact strict comparisons passed.");
