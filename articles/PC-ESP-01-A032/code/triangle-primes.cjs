const data=[
 [11,21,66,1,[0,4,7,7,4,4,7,7,4,0,0,0,7,4,4,7,7,4,4,7,0,0],[0,8,5,5,8,7],10],
 [11,54,66,7,[2,9],[10,4],1],
 [13,12,78,2,[7,6],[6,5],1],
 [13,51,156,[9,0,4,5,11,7,8,0,5,6,2,8],3,[8],2],
 [13,129,156,[1,5,6,5,0,8,7,8,12,0,0,0],6,[8],2]
]
function assert(c){if(!c)throw Error("invalid certificate")}
for(let [p,b,P,c,v,l,d] of data){
 const mod=x=>(x%p+p)%p
 function it(a,k,cyclic=true){
  while(k--)a=a.map((v,j)=>mod(v+(cyclic?a[(j+1)%a.length]:a[j+1]||0)))
  return a
 }
 let s=[],q=[]
 for(let j=0;j<P;j++){
  let t=2*j+1-b
  s.push(mod(Array.isArray(c)?t+c[j%12]:[1,-2,1][j%3]*j+[c,b-1,1-b-c][j%3]))
  q.push(mod(Array.isArray(c)?(-1)**j*v*t:v[j%v.length]))
 }
 assert(it(s,P).join()===s.join())
 assert(it(q,d).every(x=>x===0))
 assert(it(l,P,false).join()===l.join())
 assert(b>=d+2*l.length-1)
 let counts=[]
 for(let k=0;k<6;k++){
  let n=b+k*P,a=Array.from({length:n},(_,j)=>mod(s[j%P]+q[j%P]+(l[j]||0)-(l[n-1-j]||0)))
  let H=Array(p).fill(0)
  for(let w=n;w>0;w--){
   for(let j=0;j<w;j++)H[a[j]]++
   for(let j=0;j<w-1;j++)a[j]=(a[j]+a[j+1])%p
  }
  assert(H.every(x=>2*p*x===n*(n+1)))
  counts.push(H[0])
 }
 console.log([p,b,counts])
}
for(let p of [11,13]){
 for(let n=1;n<=12*p;n++)
  if(n%p===p-1&&n%3===0)assert(data.some(([m,b,P])=>m===p&&n>=b&&(n-b)%P===0))
}
for (const p of [11,13]) {
  let cases=0
  for (let n=1;n<=18*p;n++) {
    if (n%p!==0 && ((n+1)%p!==0 || n%3===0))continue
    const mod=x=>(x%p+p)%p
    const u=n%3===0?1:0
    function val(i,j) {
      const h=n-1-i-j
      return mod((-1)**i*[j-h,h-i+u,i-j-u][(2*j+h)%3])
    }
    const a=Array.from({length:n},(_,j)=>val(0,j)),freq=Array(p).fill(0)
    for(let i=0;i<n;i++) {
      for(let j=0;j<n-i;j++){
        assert(val(i,j)===a[j])
        freq[a[j]]++
      }
      for(let j=0;j<n-i-1;j++)a[j]=mod(a[j]+a[j+1])
    }
    assert(freq.every(v=>2*p*v===n*(n+1)))
    cases++
  }
  assert(cases===30)
  console.log("Additional direct tests",p,cases)
}
