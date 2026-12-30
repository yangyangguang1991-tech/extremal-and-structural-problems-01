"use strict";
// Exact rational checks for 152G. Parser adapted from 149J. No external dependencies.
// Run with node ./152G-verify.cjs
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
const choose=[1n,4n,6n,4n,1n];
function row(p,A,D,I,lo,hi) {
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
lt("0<W");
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
letq("A",A);letq("D",D);letq("I",I);letq("l",lo);letq("h",hi);
lt("A<7.8924*lower*T/W");
lt("D<35/3-J/(81*W)");
lt("I<14/5*(5/3-B/(9*W))");
lt("0<20*I-7*1.19*h^2");
for(let t of [lo,hi]){
 letq("t",t);
 lt("9.019<A+D*t-1.19*t^3-(1.5*1.19)^2/(4*(20*I-7*1.19*h^2))");
}
}
row([70n,64n,116n,101n,100n],"9.0604","0","1.40","0","0.2");
row([71n,73n,117n,100n,100n],"8.908","0.776","1.50","0.2","0.3");
row([72n,88n,117n,99n,100n],"8.68","1.69","1.52","0.3","1");
// Verify both halves of the scalar inequality. t in [i/4,(i+1)/4].
let count=0;
for(const p of [[10n,-18n,2n,2n,2n,5n],[1n,-2n,-2n,-2n,18n,-10n]]) {
 for(let i=0n;i<4n;i++) {
  const q=Array(6).fill(0n);
  for(let j=0;j<=5;j++) {
   let t=[p[j]];
   for(let k=0;k<5;k++)t=product(t,k<j?[i,i+1n]:[4n,4n]);
   t.forEach((a,k)=>q[k]+=a);
  }
  for(const a of q){if(a<=0n)throw Error("polynomial");count++;}
 }
}
lt("7.8924^5*27^5*1024^4<1280^5*77^4*4");
letq("a","1.05548");
lt("1.3195^5<4");
lt("10/3*0.3195*a^2<1.19");
lt("16<a^5+10/3*1.3195*a^3+9.019*a");
lt("a^5<1.31");
console.log("152G PASS",checked,"comparisons and",count,"positive coefficients");
