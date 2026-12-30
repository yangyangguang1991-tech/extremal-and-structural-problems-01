"use strict";
// Exact rational checks for 152F. Parser adapted from 149J. No external dependencies.
// Run with node ./152F-verify.cjs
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
// Bernstein basis of total degree m without the binomial factor.
// z^i (1-z)^(m-i) times z^j (1-z)^(k-j) adds the indices.
function product(a,b) {
  const c=Array(a.length+b.length-1).fill(0n);
  for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++) c[i+j]+=a[i]*b[j];
  return c;
}
const choose=[1n,4n,6n,4n,1n],p=[70n,64n,116n,101n,100n];
const poly=p.map((x,i)=>choose[i]*x);
// q is three times the polynomial (2/3) P - 4(1-z)P'.
const q=p.map((x,i)=>choose[i]*(2n*x-12n*BigInt(4-i)*((p[i+1]??x)-x)));
const pp=product(poly,poly),qq=product(q,q),four=product(pp,pp);
function betaIntegral(a,shift=0,extra=0) {
  let sum=ratio(0n);
  for(let i=0;i<a.length;i++){
    // Divide all beta integrals by B(5/2,13/6).
    const j=i+shift,k=a.length-1-i+extra-shift;
    let t=ratio(a[i]);
    for(let m=0;m<j;m++)t=binary(t,"*",ratio(BigInt(15+6*m)));
    for(let m=0;m<k;m++)t=binary(t,"*",ratio(BigInt(13+6*m)));
    for(let m=k;m<0;m++)t=binary(t,"/",ratio(BigInt(13+6*m)));
    for(let m=0;m<j+k;m++)t=binary(t,"/",ratio(BigInt(28+6*m)));
    sum=binary(sum,"+",t);
  }
  return sum;
}
env.W=betaIntegral(four);
env.B=betaIntegral(product(pp,qq),1);
env.J=betaIntegral(product(qq,qq),2);
lt("0<W");lt("B/(9*W)<1.166<5/3");lt("J/(81*W)<11.665<35/3");
letq("lower","1.74110");
lt("lower^5<2^4");
let c=ratio(1n),sum=ratio(0n);
for(let j=0;j<=48;j++){
  // Only one additional z in z (1-(1-z))^(-1/5).
  const a=betaIntegral([0n].concat(four),0,j);
  sum=binary(sum,"+",binary(a,"*",c));
  c=binary(c,"*",ratio(BigInt(5*j+1),BigInt(5*j+5)));
}
env.T=sum;
lt("1.148<lower*T/W");
lt("7.8924^5*27^5*1024^4<1280^5*77^4*4");
letq("a","1.09952");
lt("16<a^5+10/3*a^3+7.8924*1.148*a");
lt("a^5<1.607");
console.log("152F PASS",checked,"rational comparisons");
