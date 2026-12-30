'use strict';
// Run with node verify-121.cjs. All acceptance checks are integer identities or inequalities.
const check = (b,msg='verification failed') => { if (!b) throw Error(msg); };
const abs = x=>x<0n?-x:x;
const gcd = (a,b)=>{while(b){[a,b]=[b,a%b];}return abs(a);};
const div = (a,b)=>{check(b!==0n && a%b===0n,'division');return a/b;};
const choose = (n,k)=>{
  if(k<0 || k>n)return 0n;
  let s=1n;
  for(let t=1;t<=Math.min(k,n-k);t++)s=s*BigInt(n-t+1)/BigInt(t);
  return s;
};
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0n);
function gram(n,d){
 const h=[],V=[];
 let den=1n;
 for(let j=0;j<=d;j++){
   // Unscaled discrete Gram polynomials, evaluated along the integer grid.
   let u=[choose(n,j)];
   for(let x=0;x<n;x++){
     let a=BigInt((x+1)*(n-x)), b=BigInt(x*(n-x+1));
     u.push(u[x]+div(b*(u[x]-(u[x-1]||0n))-BigInt(j*(j+1))*u[x],a));
   }
   let norm=dot(u,u);
   check(norm===choose(n+j+1,2*j+1)*choose(2*j,j),'norm');
   for(const v of V)check(dot(u,v)===0n,'orthogonality');
   if(j){
     const w=V[j-1], mixed=dot(u,w.map((x,i)=>x*BigInt(i)));
     check(mixed*mixed*BigInt(4*(4*j*j-1)) ===
       BigInt(j*j*((n+1)**2-j*j))*norm*h[j-1],'Jacobi coefficient');
   }
   V.push(u); h.push(norm); den=den/gcd(den,norm)*norm;
 }
 const mult=h.map(x=>den/x);
 return seq(n+1,x=>seq(n+1,y=>V.reduce((s,v,i)=>s+v[x]*v[y]*mult[i],0n)));
}
function solve(M){
 let z=1n;
 const r=M.length;
 for(let i=0;i<r;i++){
  const u=M[i][i];check(u>0n,'pivot');
  for(let j=i+1;j<r;j++)
   for(let k=i+1;k<=r;k++)
    M[j][k]=div(M[j][k]*u-M[i][k]*M[j][i],z);
  z=u;
 }
 let ans=[];
 for(let i=r-1;i>=0;i--){
   let t=M[i][r]*z;
   for(let j=i+1;j<r;j++)t-=M[i][j]*ans[j];
   ans[i]=div(t,M[i][i]);
 }
 return [ans,z];
}
const parity=x=>x%2===0?1n:-1n;
function certificate(n,m,c,d,K){
 const H=seq(n+1,x=>x).filter(x=>x%m===c);
 const [v,den]=solve(H.map(x=>[...H.map(y=>K[x][y]),parity(x)]));
 const W=seq(n+1,x=>den-parity(x)*dot(v,H.map(y=>K[x][y])));
 check(H.every(x=>W[x]===0n),'forbidden');
 if(W.some(x=>x<0n))return false;
 // Each specified pattern of n-d-1 bits has exactly the right probability.
 const k=n-d-1;
 const B=seq(n-k+1,i=>choose(n-k,i));
 for(let s=0;s<=k;s++)
   check(dot(B,W.slice(s,s+B.length))===den*(1n<<BigInt(n-k)),'marginal');
 return true;
}
// Projection kernel interpolation on forbidden weights, a finite alternative to the sinc construction.
for(const [n,m,d] of [[12,3,6],[30,3,14],[60,3,29],[90,3,45],[120,3,60],
                     [60,5,19],[90,5,28],[120,5,38],[100,7,24],[120,11,21]]){
  const K=gram(n,d);
  for(let c=0;c<m;c++)check(certificate(n,m,c,d,K),'positivity');
  console.log({n,m,k:n-d-1,residueClassesChecked:m});
}
