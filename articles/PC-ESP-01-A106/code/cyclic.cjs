"use strict"
const R=n=>Array.from({length:n},(_,i)=>i)
const abs=a=>a<0n?-a:a
function gcd(x,y){while(y){let z=x%y;x=y;y=z}return abs(x)}
function inv(x,p){
  let a=x,b=p,u=1,v=0
  while(b){let q=Math.floor(a/b),r=a-q*b,s=u-q*v
    a=b;b=r;u=v;v=s
  }
  if(a!==1)throw Error("inverse")
  return (u+p)%p
}
function prime(p){
  if(!(p%2))return false
  for(let j=3;j*j<=p;j+=2)if(!(p%j))return false
  return true
}
function example(m,d,num){
  let n=2*d-1,ix=null,D=1n,Y=R(n+1).map(()=>0n)
  function calc(p){
    let unit=i=>{let z=new Int32Array(n+1);if(i>=0)z[i]=1;return z}
    function combine(x,y,z){
      let q=unit(-1)
      for(let k=0;k<=n;k++){
        let t=x[k]+y[k]-z[k];q[k]=t<0?t+p:t>=p?t-p:t
      }
      return q
    }
    let U=R(m),V=R(m),W=unit(n),Z=unit(-1)
    U[0]=Z;V[0]=Z
    for(let j=1;j<d;j++)U[j]=unit(j-1)
    for(let j=1;j<=d;j++)V[j]=unit(j+d-2)
    U[d]=V[1]
    for(let i=d+1;i<m;i++){
      U[i]=combine(U[i-d],V[i-d+1],V[i-d])
      V[i]=combine(U[i-d-1],V[i-d],U[i])
    }
    let H=[]
    for(let i=0;i<=d;i++){
      let A=combine(U[i],V[i],Z)
      let B=combine(U[(i+m-1)%m],V[(i+m-1-d)%m],Z)
      let C=combine(U[(i+m-1-d)%m],V[(i+m-d)%m],Z)
      if(i===0)A=combine(A,W,Z)
      if(i===2)B=combine(B,W,Z)
      if(i===3)C=combine(C,W,Z)
      H.push(combine(A,Z,B),combine(A,Z,C))
    }
    let I=ix?ix.slice():R(H.length)
    let K=I.map(i=>H[i]),det=1
    for(let j=0;j<n;j++){
      let h=j;while(h<K.length&&!K[h][j])h++
      if(h===K.length)return null
      if(h!==j){
        let a=K[j];K[j]=K[h];K[h]=a
        let i=I[j];I[j]=I[h];I[h]=i
        if(ix)det=p-det
      }
      let a=K[j],e=inv(a[j],p);det=det*a[j]%p
      for(let s=j;s<=n;s++)a[s]=a[s]*e%p
      for(let l=0;l<K.length;l++){
        if(l===j)continue
        let b=K[l],u=b[j]
        if(!u)continue
        for(let k=j;k<=n;k++)b[k]=(b[k]+u*(p-a[k]))%p
      }
    }
    if(!ix)ix=I.slice(0,n)
    return R(n+1).map(j=>j===n?det:((p-K[j][n])*det)%p)
  }
  let q=10000019,good=0
  while(good<num){
    q-=2
    if(!prime(q))continue
    let c=calc(q)
    if(!c)continue
    let b=BigInt(q),u=inv(Number(D%b),q)
    for(let j=0;j<=n;j++){
      let x=(c[j]+q-Number(Y[j]%b))*u%q
      Y[j]+=D*BigInt(x)
    }
    D*=b;good++
  }
  let Z=Y.map(y=>2n*y>D?y-D:y),g=Z.reduce(gcd,0n)
  let w=Z.map(y=>y/g),U=[0n],V=[0n],B=w[n]
  for(let i=1;i<d;i++)U[i]=w[i-1]
  for(let i=1;i<=d;i++)V[i]=w[i+d-2]
  U[d]=V[1]
  for(let i=d+1;i<m;i++){
    U[i]=U[i-d]+V[i-d+1]-V[i-d]
    V[i]=U[i-d-1]+V[i-d]-U[i]
  }
  for(let i=0;i<m;i++){
    let a=U[i]+V[i]+(i===0?B:0n)
    let b=U[(i+m-1)%m]+V[(i+m-d-1)%m]+(i===2?B:0n)
    let c=U[(i+m-d-1)%m]+V[(i+m-d)%m]+(i===3?B:0n)
    if(a!==b||a!==c)throw Error("relation")
    if(i&&(!U[i]||!V[i]))throw Error("zero")
  }
  let S=U[1]+V[1]
  if(!S||!B||gcd(S,B)!==1n)throw Error("primitive")
  return [abs(B),abs(S)]
}
for(let [m,d,num] of [[509,22,36],[4099,33,252]]){
  let [B,S]=example(m,d,num)
  let q=BigInt(m-1)
  let lo=m===509?260400n:262981n
  let hi=m===509?260410n:262982n
  if(B*100000n**q<=lo**q||B*100000n**q>=hi**q)throw Error("bound")
  let b=String(B)
  console.log(m,d,b.length,b.slice(0,16),b.slice(-16),String(gcd(B,S)))
}
