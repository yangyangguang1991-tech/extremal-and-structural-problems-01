'use strict';
// Independent arithmetic checks for 161. No libraries beyond Node.js.
// All modular products are bounded by (5*10^7)^2 < 2^53.
const assert=require('node:assert/strict');

function gcd(a,b){while(b){let c=a%b;a=b;b=c}return a}
const lcm=(a,b)=>a/gcd(a,b)*b;
function power(a,b,p){let u=1;while(b>0){if(b%2)u=u*a%p;b=Math.floor(b/2);a=a*a%p}return u}
function prime(x){if(x<2)return false;for(let i=2;i*i<=x;i++)if(x%i==0)return false;return true}
function pp(x){let f=[];for(let i=2;i<=x;i++)if(x%i==0){
 let u=1;while(x%i==0){x/=i;u*=i}f.push([i,u]);}return f}
function primitive(d,q){
 let ps=pp(d).map(x=>x[0]);for(let g=2;g<q;g++)if(power(g,d,q)==1&&ps.every(p=>power(g,d/p,q)!=1))return g;
 if(d==1)return 1;throw Error("primitive");
}
let ar=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function datum(q){
 let moduli=pp(q),gen=[];
 for(let [p,u]of moduli){
   let enc=x=>{let b=q/u,v=power(b,u-u/p-1,u);return ((x-1)*v%u*b+1)%q};
   if(p==2){if(u>2)gen.push([enc(u-1),2]);if(u>4)gen.push([enc(5),u/4])}
   else gen.push([enc(primitive(u-u/p,u)),u-u/p]);
 }
 let n=gen.reduce((u,v)=>u*v[1],1),lambda=gen.reduce((u,v)=>lcm(u,v[1]),1),g=gcd(q,lambda),m=lcm(q,lambda);
 let coord=ar(n,j=>gen.map(([t,o])=>{let k=j%o;j=(j-k)/o;return k}));
 let elem=coord.map(z=>z.reduce((u,r,i)=>u*power(gen[i][0],r,q)%q,1));
 let ind=new Int32Array(q).fill(-1);elem.forEach((x,j)=>ind[x]=j);
 let minus=ind[q-1];
 let pairing=(j,i)=>coord[j].reduce((s,v,t)=>s+v*coord[i][t]*(lambda/gen[t][1]),0)%lambda;
 let odd=ar(n,j=>j).filter(j=>pairing(j,minus)!=0);
 let H=ar(n,j=>j).filter(j=>(elem[j]-1)%g==0);
 let blocks=new Map();
 for(let j of odd){
  let key=H.map(i=>pairing(j,i)).join(',');if(!blocks.has(key))blocks.set(key,[]);
  blocks.get(key).push(j);
 }
 function chpow(j,b){let k=0;for(let t=gen.length-1;t>=0;t--){let f=gen[t][1];k=k*f+coord[j][t]*b%f}return k}
 return {q,n,lambda,g,m,gen,coord,elem,ind,odd,H,blocks:[...blocks.values()],pairing,chpow};
}

let perm=0, lifts=0, dual=0, vanish=0, overlap=0;
function choices(Q){
  const {n,elem}=datum(Q),m=lcm(n,Q);
  const moduli=pp(m).map(([p,u])=>[u,gcd(u,Q)]);
  const exp=elem.map(b=>{
    for(let v=b;v<m;v+=Q)if(moduli.every(([w,f])=>v%w===(f===1?1:b%f))){
      assert.equal(gcd(v,m),1);++lifts;return v;
    }
    throw Error('no CRT lift')
  });
  return {n,elem,m,exp};
}
for(let Q=3;Q<=220;Q++){
  const {n,elem,m,exp}=choices(Q), seen=new Int32Array(Q);
  const inv=elem.map(b=>power(b,n-1,Q));
  for(let w of elem){
    ++perm;
    for(let j=0;j<n;j++){
      const x=power(w*inv[j]%Q,exp[j],Q);
      assert.notEqual(seen[x],w);seen[x]=w;
    }
  }
}

// R_{q,k}=P_k(z)/((z-1)^k*2*q^k*(k-1)!).
// P_{k+1}=z(k P_k-(z-1)P'_k).
function poly(k){
 let a=[1,1];
 for(let s=1;s<k;s++){
  let b=Array(a.length+1).fill(0);
  a.forEach((v,i)=>{b[i+1]+=(s-i)*v;b[i]+=i*v});
  a=b;
 }
 return a;
}
function value(q,k,z,p){
 let c=0;
 for(let t of poly(k).reverse())c=(c*z+t)%p;
 let d=2;for(let j=1;j<=k;j++)d=d*q%p*(z+p-1)%p*Math.max(j-1,1)%p;
 assert(d!==0);
 return c*power(d,p-2,p)%p;
}
for(let Q of [8,9,16,20,21,24,25,27,32,36,40,45,56,63,70,72,81,96,105,120]){
 let {n,elem,m,exp}=choices(Q);
 let p=m*Math.ceil(500/m)+1;while(!prime(p))p+=m;
 assert(p<50000000);
 let z=power(primitive(p-1,p),(p-1)/m,p);
 assert.equal(power(z,m,p),1);
 for(let [l]of pp(m))assert.notEqual(power(z,m/l,p),1);
 let divisors=ar(Q+1,i=>i).filter(i=>i>=2&&Q%i===0).map(datum);
 if(divisors.some(a=>divisors.some(b=>a.q!==b.q && gcd(a.q,b.q)>1)))overlap++;
 for(let k=1;k<=6;k++){
  let used=new Set();
  for(let {q,n:r,lambda:L,elem:A,ind,pairing} of divisors){
   let root=power(z,m/q,p),chi=power(z,m/L,p);
   let tab=A.map(a=>value(q,k,power(root,a,p),p));
   for(let j=0;j<r;j++){
    if(pairing(j,ind[q-1])*2!==L*(k%2))continue;
    let label=elem.map(b=>power(chi,pairing(j,ind[b%q]),p)).join(' ');
    if(used.has(label))continue;
    used.add(label);
    for(let i=0;i<n;i++){
      let b=elem[i],t=exp[i],l=0,v=0;
      // The left evaluation substitutes z -> z^t in the finite sum.
      // The right one uses the permuted character and the b factor.
      let bi=power(b%q,r-1,q);
      for(let h=0;h<r;h++){
        let u=power(chi,pairing(j,h)*t%L,p);
        l=(l+u*tab[ind[A[h]*b%q]])%p;
        v=(v+power(chi,pairing(j,ind[bi*A[h]%q])*t%L,p)*tab[h])%p;
      }
      assert.equal(l,v);dual++;
    }
    for(let w=1;w<=Q;w++){
      if(gcd(w,q)!==1)continue;
      let W=elem.find(x=>x%q===w%q&&pp(Q).every(([l,pow])=>x%pow===(w%l?w%pow:1)));
      assert(W!==undefined);vanish++;
    }
   }
  }
 }
}
console.log('PASS: moduli 3..220; finite field CRT tests', {perm,lifts,dual,vanish,overlap});
