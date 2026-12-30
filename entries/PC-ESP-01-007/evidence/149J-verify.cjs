"use strict";
// Exact rational checks for 149G, 149I and 149J. No external dependencies.
// Run with node ./149J-verify.cjs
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
// G and I rounding checks.
lt(".095*(1+.034/.932-.67)<.03482<.0349");
lt(".25+.024^2/4+(.525-.5+.0075)*.03+.52*.034*.333<.2571<.2572");
lt(".2572/2+.0349<.164");
lt(".095*(.32+.045/.91)<.035098<.0351");
lt(".25+.028^2/4+(.604-.5+.025/4)*.025+.53*.045*.329<.260799<.2608");
lt(".26081/2+.03511<.1656");
lt(".126/2<.251^2");
lt(".126+1.26*.251/8<.166");
lt(".095*.23*(1+.045/.91)/(1-.269^2/(1-.269^2))<.025");
lt("3.1*.92^2*.23<.604");
lt(".269*(4*1.611-2)<1.20");
lt("1-(1-2*.394/3+(.394^2-.172)/5+2*.394*.086/7+.086^2/9)/1.05<.30");
// J, section 1.
lt(".965<1-piHi^2/288");
lt("piHi^2/(8*.965)<1.28");
lt(".128/2<.253^2"); lt(".128+1.28*.253/6<.183");
lt("5.5<2*piLo/1.142");lt("2*piHi/1.1419*(1+.183/36)<5.55");
lt("1+1.07^2/2.63^2<1.08^2");
for(const y of [".32","1.07"]) {
  letq("Y",y);
  lt(".183/36<.0052<(1/6-.113)*Y^2-(1/180+3.5/(4*2.63^4))*Y^4");
}
expBounds("2.14");lt("(1+.183/36)/(1-1/expLo)<1.1419");
// Sections 2 and 3.
letq("M",".847");letq("Y",".32");
lt(".166<1/6-Y^2/180");
expBounds("piHi+.578-2");lt(".178<1/expHi");
lt("4/5.5*(8/9-.178*(1+1/16))<.509");
lt(".509^2<4/5.5*((6/7)^2+.178/2)");
lt(".5/(1-.509/8)^8<M");
lt(".86<1/M-Y");lt("Y/(1/M-Y)<.373");
lt("M^2<.718");lt(".718*Y^2<.074");
lt(".718*Y*(1+.074/.852)/(1-.373^2/(1-.373^2))<.30");
lt("1<(1/M^2-Y^2)/(1+2*Y*.30)");
lt("3*M^2*Y<.69");lt("2*Y*M*.05<.0272");lt("Y^2*M<.087");
lt("2*(1+Y)/(1-Y)<4");
letq("v","4");
for(const [s,t] of [["4.64",".432"],[".365",".059"],[".32",".056"]]) {
  lt("(.25+v^2/4+(.60+.69-.5+.0125)*.05)/.926<"+s);
  lt(".0272+.087*"+s+"<"+t);
  letq("v",t);
}
lt("(1+.32)^2<1.743");
lt(".32^2/(3*(1-.32^2))<.04");lt("3+(.32*(4*1.743-2))^2/16<3.16");
lt("3.16*M^2*Y<.726");
lt(".25+.056^2/4+(.726-.5+.0125)*.05+.54*.074*.32<.277");
lt("(.277/2+.718/6*(1+.074/.852)-.166)*Y^2<.011");
// Section 4.
letq("a",".55");letq("D","1-1.067/5.55");letq("A",".492");
lt("1.067<1.1*(1-.011-.16*a^2*(1/3+a^2/(10*(1-a^2))))");
expBounds(".167");lt("1/M<expLo");
lt("1/M<1.03^6");lt(".167^2*1.03<.031");
expBounds(".90");lt("expHi<1/(A*D)");lt(".15<D*.90^2/4");
for(const [j,x,y,z] of [["8","1.02097",".92800",".85571"],["6","1.02806",".90517",".87232"]]) {
  letq("j",j);letq("x",x);letq("y",y);letq("z",z);
  lt("x^j*M<1");lt("a<y^j");lt("D^(2*j-1)<A*z^(2*j)");
  lt((j==="8"?".00028":".00056")+"<x-.2*y/(1+1/j)-z");
}
// Section 5.
lt("A*Y^2<.051");
lt("A*Y*(1+.051/.898)/(1-.32^2/(1-.32^2))<.19");
lt(".19/6<.032");lt(".559<piLo*(1-.011)/5.55");
lt(".559*(1-.559)<.247");
lt(".247+.056^2/4+(.726-.559)*.032+.54*.074*.32<.266");
lt(".67<8/9");lt(".68<8/9");lt(".66<6/7");
lt(".133+A/6*(.34+.051/.898)<.1656<.166");
console.log("PASS",checked,"rational comparisons");
