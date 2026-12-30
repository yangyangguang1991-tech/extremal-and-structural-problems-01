"use strict";
// Exact rational checks for 149K. Parser adapted from 149J. No external dependencies.
// Run with node ./149K-verify.cjs
// Accepted inputs are fixed decimal expressions with + - * / ^ ( ).
// Bounds for pi and gamma are standard input constants.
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
// Approximations to exp(x) for x>=0 via a Taylor sum and a geometric tail.
function expBounds(source,N=24) {
  const x=calc(source);
  let part=ratio(1n), term=ratio(1n);
  if(x[0]<0n || x[0]>=BigInt(N)*x[1]) throw Error("Bad Taylor argument");
  for(let j=1;j<=N;j++) {
    term=binary(binary(term,"*",x),"/",ratio(BigInt(j)));
    part=binary(part,"+",term);
  }
  env.expLo=part;
  env.expHi=binary(part,"+",binary(binary(term,"*",x),"/",binary(ratio(BigInt(N+1)),"-",x)));
}
letq("piLo","3.14159"); letq("piHi","3.14160");

// Two analytic moments. The square root is cleared after checking its sign.
letq("V",".24675"); letq("W",".3654"); letq("eta",".802");
lt(".30*piHi^2/12<V"); lt(".30*piHi^4/80<W");
lt("eta<1-piHi^2/50");
letq("R",".175-V/2-3*.2^2*W/(4*eta)");
lt("0<R");lt(".2^2*V*W/(4*eta^2)<R^2");
lt("5.5<2*piLo/1.142");lt("2*piHi/1.1419*1.007<5.55");
lt("1+1.07^2/2.63^2<1.08^2");
for(const y of [".38","1.07"]){
  letq("Y",y);
  lt(".175/25<.0072<(1/6-.113)*Y^2-(1/180+3.5/(4*2.63^4))*Y^4");
}
expBounds("2.14");lt("1.007/(1-1/expLo)<1.1419");
// Root moment, odd part and first pass
letq("M",".828");letq("Y",".38");
lt(".1658<1/6-Y^2/180");
expBounds("piHi+.578-2");lt(".178<1/expHi");
lt("0<4/5.5*(5/6-.178*(1+1/10))");
lt("4/5.5*(6/7-.178*(1+1/12))<.4832");
lt(".4832^2<4/5.5*((5/6)^2+.178/2)");
lt(".5/(1-.4832/6)^6<M");
lt("0<1/M-Y");lt("Y/(1/M-Y)<.46");
lt("M^2<.686");lt("M^2*Y^2<.099");lt(".686*Y^2<.1");
lt(".686*Y*(1+.1/.8)*(1+.46^2)<.356");
lt("1<(1/M^2-Y^2)/(1+2*Y*.356)");
lt(".686*Y*(1+.1/.8)*(1+.38^2)<.336");lt(".336/5<.068");
lt(".25+(.068/4+2*.336+3*M^2*Y-.5)*.068<.317");
lt("2*Y*M*.068<.043");lt("Y^2*M<.120");lt("2*(1+Y)/(1-Y)<4.5");
for (const [x,y,z] of [["4.5","6",".764"],[".764",".52",".106"],[".106",".36",".087"]]){
 letq("x",x);letq("y",y);letq("z",z);
 lt("(.317+x^2/4)/.901<y"); lt(".043+.120*y<z");
}
lt(".38^2/(3*(1-.38^2))<.057");
lt("3+(.38*(4*1.38^2-2))^2/16<3.29");
lt(".25+.087^2/4+(3.29*M^2*Y-.5+.068/4)*.068+.557*.099*.36<.30");
lt("-.021<(.1658-.30/2-.2*.686*1.125)*Y^2");
// Outer moment comparison
letq("a",".55");letq("D",".8101");
lt("1.0543<1.1*(1-.021-.18*a^2*(1/3+a^2/(10*(1-a^2))))");
lt("1-1.0543/5.55<D");
expBounds(".2");lt("1/M<expLo");lt("1/M<1.04^5");lt(".2^2*1.04<.042");
expBounds(".9"); lt("expHi*.485*D<1");lt(".16<D*.9^2/4");
for (const [n,x,y,z] of [["6","1.03195",".90517",".87569"],["5","1.03846",".88731",".88943"]]){
 letq("n",n);letq("x",x);letq("y",y);letq("z",z);
 lt("x^n*M<1");lt("a<y^n"); lt("D^(2*n)<(.485*D)*z^(2*n)");
 lt(".001<x-.2*y/(1+1/n)-z");
}
// Last pass
lt(".485*Y^2<.071");lt(".485*Y*(1+.38^2)*(1+.071/.858)<.230");
lt(".25+(.046/4+2*.230+3*M^2*Y-.5)*.046<.285");
lt("(.285+.087^2/4)/.901<.321");
lt("2*Y*M*.046<.029"); lt(".029+.120*.321<.068");
lt(".553<piLo*.979/5.55");
lt(".553*(1-.553)+.068^2/4+(3.29*M^2*Y-.553)*.046+.557*.099*.321<.281");
lt(".281/2+.2*.485*(1/6+.071/.858)<.165<.1658");
console.log("149K PASS",checked,"rational comparisons.");
