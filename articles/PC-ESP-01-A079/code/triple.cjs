function assert(v){if(!v)throw Error('invalid certificate')}
function quadratic(n,t,s,m,l,k){
 const d=(n-1n)*(n-2n)
 const P=[d*t*t,-2n*n*(n-1n)*t*s,2n*n*n*s*s]
 const Q=[n*(n-1n)*t*t,-4n*n*n*t*s,6n*n*n*s*s]
 function dot([a,b,c],[x,y,z]){
  return [2n*(a*z+c*x),b*(x+z)+y*(a+c),(a-c)*(x-z)+b*y]
 }
 const U=dot(P,P),V=dot(Q,Q),W=dot(P,Q)
 const [A,B,C]=U.map((u,i)=>(m*s*s+l*t*t)*u-s*s*(l*V[i]+k*W[i]))
 return [A,B,C,4n*A*C-B*B]
}
function diff(a){
 let b=[]
 while(a.length){b.push(a[0]);a=a.slice(1).map((v,i)=>v-a[i])}
 assert(b.every(v=>v>0n))
 return b.map(String)
}
for(let params of [[2n,1n,9n,0n,4n],[47n,20n,0n,1n,0n]]){
 let rows=Array.from({length:9},(_,i)=>quadratic(BigInt(7+i),...params))
 console.log(diff(rows.slice(0,5).map(row=>row[0])))
 console.log(diff(rows.map(row=>row[3])))
}
let [a,b,c,d]=quadratic(6n,49n,20n,0n,1n,0n)
assert(a>0n&&d>0n)
let used=Array(10).fill(0)
for(let j=2000n;j<2450n;j++){
 let k=27000000n,m=3n*k-4n*(j+1n)**2n
 for(let i=0n;i<=10n;i++){
  assert(i<10n)
  let [A,B,C,D]=quadratic(6n,j,1000n,m,i*(k/100n),k)
  let abs=B<0n?-B:B
  if((A>0n&&D>0n)||(2n*A<=abs&&A+C>abs)){
   used[Number(i)]++;break
  }
 }
}
console.log(used)
