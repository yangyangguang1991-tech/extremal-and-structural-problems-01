'use strict';
// Check the inequality V > 14Z and the strict sign of
// V(V - 14Z)^3 - y^2 (14+8y+y^2)^3 Z^4.
// Use y=Y/H, with Y,H linear in a nonnegative parameter.
// Each interval has width 1/64 up to 2, followed by the entire ray.
// Case -1 uses A051. Cases 0 and 1 use t=0 and t=1/5 in A052.
// V below is multiplied by R*H^2. L denotes R*Z.
const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||0n)+(b[j]||0n))
const mul=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);a.forEach((v,i)=>b.forEach((w,j)=>{c[i+j]+=v*w}));return c}
const times=(q,a)=>a.map(x=>x*q)
const sq=a=>mul(a,a), cube=a=>mul(a,sq(a))
const D=25000n, R=12n*D**2n
for(const k of [-1n,0n,1n]){
 const w=5001n*k,z=25n*(1937n-400n*k),d=14n*R-141n*R*k/125n
 const L=k<0n?R:12n*z*z
 let n=0
 for(let i=0n;i<=64n;i++){
  const Y=i===64n?[2n,1n]:[64n+i,65n+i], H=i===64n?[1n]:[64n,64n]
  const h=sq(H),y=sq(Y),p=mul(Y,H),A=add(times(6n,h),y),B=add(add(times(14n,h),times(8n,p)),y)
  const V=k<0n?times((320943n*R)/100000n,A):add(times(d-R/12n,A),add(times(-168n*(D*D+6n*w*w+4n*w*z),h),times(-96n*w*z,p)))
  const U=add(V,times(-14n*L,h))
  const P=add(mul(V,cube(U)),times(-(L**4n),mul(y,cube(B))))
  if([...U,...P].some(v=>v<=0n))throw Error([k,i])
  n+=U.length+P.length
 }
 console.log('Case',Number(k),'positive coefficients',n)
}
