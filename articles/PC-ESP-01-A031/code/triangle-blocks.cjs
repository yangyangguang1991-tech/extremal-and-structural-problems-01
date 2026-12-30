const A=[0,0,1,1,2,3,2,2,4,2,0,3,-1,-4,0,-2,-6,0,-1,-6,1,1,-4,2]
const X=j=>A[j%24]+Math.floor(j/24)*(A[j%24]+A[23-j%24])
const U=[1,-2,1],V=[-1,-1,2]
const mod=(x,m)=>(x%m+m)%m
function test(x){if(!x)throw Error("certificate mismatch")}
for(let j=0;j<48;j++)test([1,2,3,2,1].reduce((s,k,t)=>s+k*X(j+8*t),0)===0)
for(let a of [3,4]){
 let m=2**a,h=3*m,b=Array.from({length:32+h},(_,i)=>mod(X(i),m))
 for(let i=0;i<h;i++)b=b.slice(1).map((v,j)=>(b[j]+v)%m)
 for(let j=0;j<32;j++){
   test(mod(X(j+h)-X(j)-m/4*U[j%3],m)===0)
   test(mod(b[j]-X(j)-m/4*V[j%3],m)===0)
 }
}
function eq(h){test(h.every(v=>v===h[0]));return h[0]}
for(let m of [2,4]){
 let p=12*m,b=Array.from({length:p},(_,j)=>mod(X(j),m))
 let H=Array(m).fill(0),T=Array(m).fill(0),T0=Array(m).fill(0),c=b.slice()
 for(let i=0;i<p;i++){
  for(let j=0;j<p;j++){H[c[j]]++;if(i+j<=p-2)T[c[j]]++;if(i+j<p)T0[c[j]]++}
  c=c.map((v,j)=>(v+c[(j+1)%p])%m)
 }
 test(c.join()===b.join())
 for(let j=0;j<48;j++)test(mod(X(j+p)-X(j),m)===0)
 console.log([m,eq(H),eq(T),eq(T0)])
}
function Y(j){return ([1,-2,1][j%3]*j+[0,-1,1][j%3])/3}
function row(m,n){
 let u=m;while(u%2===0)u/=2
 return Array.from({length:n},(_,j)=>{
  for(let y=mod(X(j),m/u);y<m;y+=m/u)if(mod(y-Y(j),u)===0)return y
  throw Error("CRT")
 })
}
function check(m,k,delta){
 let n=12*m*k-delta,b=row(m,n),H=Array(m).fill(0)
 for(let w=n;w>0;w--){
   for(let j=0;j<w;j++)H[b[j]]++
   for(let j=0;j<w-1;j++)b[j]=(b[j]+b[j+1])%m
 }
 test(2*m*eq(H)===n*(n+1))
}
for(let m=1;m<=80;m++)for(let k=1;k<=2;k++)for(let delta=0;delta<=1;delta++)check(m,k,delta)
console.log('320 full triangles with both offsets checked')
for(let [d,S,A1,B1] of [[0,'010000100110',[1,1,-2],[0,-1,1]],[1,'000101000101',[-2,1,1],[0,2,-2]]]){
 let s=Array.from(S,Number),l=[0,0,1,1],a=s.slice(),b=l.slice(),delta=new Map()
 for(let i=0;i<12;i++){
  for(let j=0;j<4;j++)if(i+j>=12-d&&b[j]){
   let r=mod(j-i,3)
   let v=(-1)**i*(A1[r]*j+B1[r]-(i-12)*A1[(r+2)%3])/3
   delta.set(v,(delta.get(v)||0)+1-2*a[j])
  }
  a=a.map((x,j)=>(x+a[(j+1)%12])%2)
  b=b.map((x,j)=>(x+(b[j+1]||0))%2)
 }
 test([...delta.values()].every(v=>v===0)&&a.join('')===S&&b.join('')==='0011')
 for(let u=1;u<=41;u+=2)for(let k=1;k<=3;k++){
  let n=12*k*u-d,m=2*u,H=Array(m).fill(0)
  let y=Array.from({length:n},(_,j)=>{
   let v=mod((A1[j%3]*j+B1[j%3])/3,u)
   return v+(v%2===(s[j%12]+(l[j]||0))%2?0:u)
  })
  for(let w=n;w>0;w--){
   for(let j=0;j<w;j++)H[y[j]]++
   for(let j=0;j<w-1;j++)y[j]=(y[j]+y[j+1])%m
  }
  test(2*m*eq(H)===n*(n+1))
  if(u===1)console.log([n,H[0]])
 }
}
