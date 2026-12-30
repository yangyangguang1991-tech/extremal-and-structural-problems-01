"use strict";
// Use Node.js with BigInt support. All tests use exact integers.
function check(b){if(!b)throw Error("Invalid integer certificate")}
const add=(...p)=>Array.from({length:Math.max(...p.map(a=>a.length))},
  (_,i)=>p.reduce((s,a)=>s+(a[i]||0n),0n))
const scale=(k,p)=>p.map(x=>k*x)
const sub=(p,q)=>add(p,scale(-1n,q))
const mul=(p,q)=>add(...p.map((x,i)=>[...Array(i).fill(0n),...scale(x,q)]))
const sq=p=>mul(p,p)
const T=[[1n],[0n,1n],[-1n,0n,2n],[0n,-3n,0n,4n]]
const dot=(p,q)=>add(...p.flatMap((x,i)=>q.map((y,j)=>scale(x*y,T[Math.abs(i-j)]))))
function skew(p,q){
  return [p[0]*q[1]-p[1]*q[0]+p[1]*q[2]-p[2]*q[1],2n*(p[0]*q[2]-p[2]*q[0])]
}
function bin(n,k){
  let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i)
  return r
}
// Ascending powers. Substitute X = 2z - 1 and scale Bernstein coefficients by 24.
function positive(p){
  let d=p.length-1;check(d<=4)
  let u=p.map((_,j)=>p.reduce((s,x,i)=>i<j?s:s+x*bin(i,j)*2n**BigInt(j)*(-1n)**BigInt(i-j),0n))
  let b=u.map((_,k)=>u.slice(0,k+1).reduce((s,x,j)=>s+24n*x*bin(k,j)/bin(d,j),0n))
  function ok(a,depth){
    if(a.every(x=>x>0n))return true
    if(!depth||a[0]<=0n||a[d]<=0n)return false
    let left=[],right=[]
    for(let j=d;j>=0;j--){
      left.push(a[0]<<BigInt(j));right.unshift(a[j]<<BigInt(j))
      a=a.slice(1).map((x,i)=>x+a[i])
    }
    return ok(left,depth-1)&&ok(right,depth-1)
  }
  return ok(b,10)
}
function certify(f,degrees){
  let rows=Array.from({length:Math.max(...degrees)+1},(_,i)=>f(BigInt(8+i)))
  for(let k=0;rows.length;k++){
    rows[0].forEach((p,i)=>check(k<=degrees[i]?positive(p):p.every(x=>x===0n)))
    rows=rows.slice(1).map((row,j)=>row.map((p,i)=>sub(p,rows[j][i])))
  }
}
function coeff(n){
  let d=24n*n**3n
  return [(n-1n)*(n-2n)*(n-3n),n*(n-1n)*(n-2n),2n*n*n*(n-1n),d/4n,d]
}
function schur(n,k){
  let [D,a,b,c,d]=coeff(n)
  let v=k===4?[D*7n**4n,-4n*a*7n**3n*2n,6n*b*7n**2n*4n,-4n*c*7n*8n,d*16n]:
    [(n*D-a)*123n**3n,-3n*(n*a-b)*123n**2n*50n,3n*(n*b-c)*123n*50n**2n,-(n*c-d)*50n**3n]
  let out=[]
  while(v.length>1){
    let A=v[0],B=v[v.length-1]
    out.push([A-B],[A+B])
    v=v.slice(0,-1).map((x,i)=>A*x-B*v[v.length-1-i])
  }
  return out
}
const g=1000n
function small(n,r){
  let h=r+20n,[D,a,b,c,d]=coeff(n)
  let V=(x,y,z)=>[x*r*r,-2n*y*r*g,z*g*g]
  let A=scale(n*n,V(D,a,b)),B=scale(n,V(a,b,c)),C=V(b,c,d)
  let G=add(A,scale(-2n,B),C),J=sub(B,A)
  let u=4n*(n-1n)*h,v=3n*(n-1n)*h,m=12n*n*g
  let W=f=>sub(scale(m*m,f(G,J)),scale(u*u,f(J,A)))
  let p=sub(scale(m*m,dot(G,G)),scale(u*u,dot(J,J)))
  let q=sub(scale(m*m,dot(J,J)),scale(u*u,dot(A,A)))
  let R=add(scale(m*m,p),scale(v*v,q))
  let Y=sub(sq(R),scale(4n*v*v*m*m,add(sq(W(dot)),mul([1n,0n,-1n],sq(W(skew))))))
  return [p,R,Y]
}
function large(n,r){
  let h=r+20n,L=r<3000n?0n:r<3200n?3n:5n,[D,a,b,c,d]=coeff(n)
  let V=(x,y,z,w)=>[x*r**3n,-3n*y*r*r*g,3n*z*r*g*g,-w*g**3n]
  let p=V(D,a,b,c),q=V(a,b,c,d),U=sub(scale(n,p),q)
  let m=10000n,H=0n,goal=(h-g)**3n*m*m,den=(3n*g)**3n
  for(let step=16384n;step>0n;step/=2n)
    if((H+step)**2n*den<goal)H+=step
  H+=1n;check((H-1n)**2n*den<goal&&H*H*den>=goal)
  let W=sub(scale(n*m*g*g,dot(U,U)),scale((n-2n)*H,
    add(scale(n*n*g*g-L*r*r,dot(p,p)),scale(L*g*g,dot(q,q)))))
  return [W]
}
certify(n=>schur(n,3),[4,4,8,8,16,16])
certify(n=>schur(n,4),[3,3,6,6,12,12,24,24])
for(let r=2000n;r<2460n;r+=20n)certify(n=>small(n,r),[12,14,28])
for(let r=2460n;r<3500n;r+=20n)certify(n=>large(n,r),[9])
console.log("PASS  Schur 2, small 23, large 52")
