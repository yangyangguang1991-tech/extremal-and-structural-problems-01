"use strict";
// Integer moment certificate for the two-slope Steinhaus family.
// Run with Node.js 24 using node moments.cjs.
// All data are generated below. The numerical pivot search only selects
// candidate submatrices. The proof checks use exact integer arithmetic.
// Variables x,y,a,b,t represent L-R/2, R/2, A, C, (U-V)/2.
// Each exponent in a monomial occupies one base-sixteen digit. The
// total degree never exceeds eleven, so adding keys multiplies monomials.
const D=11,X=1,Y=16,A=256,B=4096,T=65536,vars=[X,Y,A,B,T];
const key=(x,y,a,b,t)=>x+16*y+256*a+4096*b+65536*t;
const part=(k,u)=>Math.floor(k/u)%16;
const parity=k=>(part(k,X)+part(k,A)+part(k,T))%2;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
const fact=[1n];for(let i=1;i<=D+2;i++)fact.push(fact[i-1]*BigInt(i));
let full=[],basis=[];
for(let d=0;d<=D;d++){
 let mon=[];
 for(let x=0;x<=d;x++)for(let y=0;y<=d-x;y++)for(let a=0;a<=d-x-y;a++)for(let b=0;b<=d-x-y-a;b++)mon.push(key(x,y,a,b,d-x-y-a-b));
 full.push(mon);basis.push(mon.filter(k=>part(k,B)<3&&part(k,T)<2));
}
// For n=6s+3e, interpolate all power sums through degree 11 at
// s=(-1-3e)/6 using s=1,...,14. The common denominator is 13! 6^13.
// Translation by U or V on the edges uses the necessary total law.
function moments(e){
 const den=fact[D+2]*6n**BigInt(D+2),groups=new Map;
 for(let s=1;s<=D+3;s++){
   let mult=fact[D+2]/fact[s-1]/fact[D+3-s]*((D+3-s)%2?-1n:1n);
   for(let j=1;j<=D+3;j++)if(j!==s)mult*=BigInt(-1-3*e-6*j);
   // Group coefficients of a,b,t. Within a group only the x and y
   // coefficients vary. Precompute their mixed powers for all degrees.
   const n=6*s+3*e;
   for(let j=0;j<n;j++)for(let k=0;k<n-j;k++){
     let i=n-1-j-k,h=(k+3*n-j)%3,f=[j-k,k-i,i-j],sign=i%2?-1:1,m=+(j===0)+(k===0);
     let x=BigInt(sign*f[h]),y=BigInt(sign*(f[h]+2*f[(h+1)%3])-(2*e+1)*m);
     let a=sign*[0,1,-1][h],b=sign*[-2,1,1][h]-2*e*m,t=+(j===0)-(k===0),tag=[a,b,t].join();
     if(!groups.has(tag))groups.set(tag,{a:BigInt(a),b:BigInt(b),t:BigInt(t),out:Array(256).fill(0n)});
     const out=groups.get(tag).out;
     let c=mult;
     for(let u=0;u<=D;u++,c*=x){let z=c;for(let v=0;v<=D-u;v++,z*=y)out[u+16*v]+=z}
   }
 }
 // Form each homogeneous moment by the multinomial theorem. Dividing
 // common factors of numerator and denominator removes only primes <=13.
 let M=[];
 for(let d=0;d<=D;d++){
   let m=new Map,common=den;
   for(let k of full[d]){
     let [x,y,a,b,t]=vars.map(u=>part(k,u)),coef=0n;
     for(let g of groups.values())coef+=g.out[x+16*y]*g.a**BigInt(a)*g.b**BigInt(b)*g.t**BigInt(t);
     coef*=fact[d]/fact[x]/fact[y]/fact[a]/fact[b]/fact[t];
     if(!coef)continue;
     if(parity(k))throw Error("reflection");
     common=gcd(common,coef);m.set(k,coef)
   }
   for(let [k,v]of m)m.set(k,v/common);
   if((den/common)!==1n&&d<2)throw Error("unexpected denominator");
   M.push(m);
 }
 if(M[0].size||M[1].size)throw Error("first moments");
 return M;
}
function combine(poly,scaled,from,plus,shift){
 let z=new Map;
 for(let [k,v]of poly)if(v)z.set(k,v*scaled);
 for(let [k,v]of from){let a=k+shift;tally(z,a,v*plus)}
 return z;
}
function tally(m,k,v){let a=(m.get(k)||0n)+v;if(a)m.set(k,a);else m.delete(k)}
const wt=k=>3*part(k,T)+2*part(k,B);
// Give t weight 3 and b weight 2, and all other variables weight 0.
// The quadratic eliminates t^2. Its reduction of the cubic eliminates
// b^3. Each substitution strictly lowers weight. The leading
// coefficients are units for every prime above 31.
function reduction(M){
 let F=M[2],G=M[3];
 function sub(poly,k,head,reln){
  const c=poly.get(k),v=reln.get(head),g=gcd(c,v);
  return combine(poly,v/g,reln,-c/g,k-head)
 }
 for(let k of [...G.keys()])if(part(k,T)>=2&&G.has(k))G=sub(G,k,2*T,F);
 if([...G.keys()].some(k=>part(k,T)>=2))throw Error("unexpected cubic");
 for(let [f,h]of [[F,2*T],[G,3*B]]){
   if(!f.get(h)||[...f.keys()].some(k=>k!==h&&wt(k)>=wt(h)))throw Error("weight");
   let v=f.get(h);
   for(let p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n])while(v%p===0n)v/=p;
   if(v**2n!==1n)throw Error("bad lead");
 }
 function norm(poly){
   let z=poly;
   for(let r=3*D;r>=6;r--){
    for(let k of [...z.keys()])if(wt(k)===r){
     if(part(k,T)>=2)z=sub(z,k,2*T,F);
     else if(part(k,B)>=3)z=sub(z,k,3*B,G);
    }
   }
   return z;
 }
 return {norm,leads:[F.get(2*T),G.get(3*B)]}
}
// For each degree from 4 to 11 take products up to degree 11 with
// the specified parity under (x,a,t) -> (-x,-a,-t). One needs only
// enough products to span the target. A complete ideal basis is unnecessary.
function matrix(e,sgn){
 let M=moments(e),{norm,leads}=reduction(M),cols=basis[D].filter(k=>parity(k)===sgn),rows=[];
 for(let d=4;d<=D;d++){
   for(let u of basis[D-d])if(parity(u)===sgn){
     let z=norm(new Map([...M[d]].map(([k,v])=>[k+u,v])));
     let row=cols.map(k=>z.get(k)||0n);
     if(row.filter(x=>x).length!==z.size)throw Error("outside basis");
     rows.push(row)
   }
 }
 return {cols,rows,leads}
}

// Two deterministic orders give different candidate minors.
function orderrows(m,seed){
 const perm=Array.from({length:m},(_,j)=>j);
 if(seed===0)return perm;
 if(seed===-1)return perm.reverse();
 for(let j=m-1;j>0;j--){
   seed=(seed*1664525+1013904223)>>>0;
   const i=seed%(j+1);
   [perm[j],perm[i]]=[perm[i],perm[j]];
 }
 return perm
}
function select(rows,p,seed){
 const P=BigInt(p), piv=Array(rows[0].length).fill(null),pick=[];
 for(let i of orderrows(rows.length,seed)){
  let z=Float64Array.from(rows[i],v=>Number(v%P));
  for(let j=0;j<z.length;j++){
   z[j]%=p;if(!z[j])continue;
   if(piv[j]===null){
    let a=z[j],y=1,b=p-2;
    while(b){if(b&1)y=y*a%p;a=a*a%p;b>>>=1}
    for(let h=j;h<z.length;h++)z[h]=(z[h]%p*y)%p;
    piv[j]=z;pick.push([i,j]);break;
   }
   let r=piv[j],mul=z[j];for(let h=j;h<z.length;h++)z[h]-=mul*r[h]
  }
 }
 return pick
}
// Exact fraction-free elimination. The selected minor has determinant
// d. The target is the last row. Every minor extending the selected
// minor by this row and one extra column must be zero. Thus the target
// belongs to the row span in every characteristic prime to d.
function cert({cols,rows},tar,seed){
 let n=rows[0].length,pick=select(rows,65521,seed),rank=pick.length;
 let target=cols.map(k=>k===tar?1n:0n);
 if(!target.includes(1n))throw Error("target");
 let U=pick.map(([i,j])=>rows[i].slice());U.push(target);
 let active=cols.map((c,j)=>j),d=1n;
 for(let j=0;j<rank;j++){
   let a=pick[j][1],T=U[j],pivot=T[a];if(!pivot)throw Error("pivot");
   active=active.filter(k=>k!==a);
   for(let h=j+1;h<=rank;h++){
    let V=U[h],b=V[a];
    for(let k of active){
     let v=V[k]*pivot-b*T[k];
     const q=v/d;
     if(q*d!==v)throw Error("division");
     V[k]=q;
    }
   }
   d=pivot;
 }
 if(active.some(k=>U[rank][k]))throw Error("augmented determinant");
 return {d,rank};
}
function strip(v){
 for(let p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n])while(v%p===0n)v/=p;
 return v<0n?-v:v
}

// For remaining prime divisors of p, eliminate using unit pivots.
// A nonzero nonunit splits the modulus into smaller factors. The two
// factors together cover every prime divisor even if they overlap.
function certifyResidue({cols,rows},tar,p) {
  if(p===1n)return true;
  const basis=Array(cols.length).fill(null);
  function cancel(w){
    const v=w.map(x=>x%p);
    for(let j=0;j<v.length;j++){
      if(!v[j])continue;
      let u=basis[j];if(!u)return [j,v];
      let c=v[j],a=u[j];for(let k=j;k<v.length;k++)v[k]=(v[k]*a-u[k]*c)%p;
    }
    return [-1,v];
  }
  for(let original of rows){
    let [j,v]=cancel(original);
    if(j<0)continue;
    let g=gcd(v[j],p);
    if(g>1n)return certifyResidue({cols,rows},tar,g)&&certifyResidue({cols,rows},tar,p/g);
    basis[j]=v
  }
  let target=cols.map(k=>k===tar?1n:0n);
  if(!target.includes(1n))throw Error("target");
  return cancel(target)[0]===-1;
}

for(const e of [0,1])for(const block of [0,1]){
 const m=matrix(e,block);
 const tar=block?D*X:D*Y;
 let rem=0n;
 console.log("parity",e,"reflection",block,"rows",m.rows.length,"columns",m.cols.length,"target",block?"x^11":"y^11");
 console.log("leading coefficients",m.leads.map(String).join(" "));
 for(const seed of [0,1]){
   const {d,rank}=cert(m,tar,seed);
   if(!d)throw Error("vanishing determinant");
   console.log("seed",seed,"minor size",rank,"absolute determinant digits",String(d<0n?-d:d).length);
   rem=gcd(rem,d);
 }
 rem=strip(rem);
 console.log("common divisor outside small primes",String(rem));
 if(!certifyResidue(m,tar,rem))throw Error("residual target");
 console.log("all residual characteristics verified");
}
console.log("Both slopes vanish in every characteristic greater than 31.");
