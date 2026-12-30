// Run using node. No libraries required.
const table=[["31","516023701430","3556731431527710","04626442","04262446"],["32","730057154673","7715335177153351","74670000","70720000"],["47","215074507360","3732515473761510","64264042","24624046"],["63","000172341653","1132173415361330","04244622","04644266"]]
function check(v){if(!v)throw Error("certificate mismatch")}
const digits=s=>Array.from(s,Number)
function iterate(a,k,cyclic=true){
 while(k--) a=a.map((x,i)=>(x+(cyclic?a[(i+1)%a.length]:(a[i+1]||0)))%8)
 return a
}
function triangle(a){
 let h=Array(8).fill(0),s=a.slice()
 while(s.length){
  for(let x of s) h[x]++
  s=s.slice(1).map((x,i)=>(x+s[i])%8)
 }
 check(h.every(x=>16*x===a.length*(a.length+1)))
 return h[0]
}
function uniform(a){
 let h=Array(8).fill(0)
 for(let v of a)h[v]++
 check(h.every(v=>8*v===a.length))
}
for(let [B,S,Q,L,R] of table){
 let b=Number(B),s=digits(S),q=digits(Q),l=digits(L),r=digits(R)
 check(s.length===12&&q.length===16&&l.length===8&&r.length===8)
 check(iterate(s,48).join("")===S&&iterate(q,8).every(x=>x===0))
 check(iterate(l,48,false).join("")===L&&iterate(r,48,false).join("")===R)
 if(b!==32)check(l.every((x,i)=>3*x%8===r[i]))
 const row=n=>Array.from({length:n},(_,j)=>(s[j%12]+q[j%16]+(l[j]||0)+(r[n-1-j]||0))%8)
 for(let k=0;k<=5;k++){
  let n=b+48*k,y=row(n)
  console.log([n,triangle(y)])
  if(b!==47&&b!==63)continue
  let x=[b===47?0:k%2?2:3]
  for(let v of y)x.push((v-x.at(-1)+8)%8)
  uniform(x);triangle(x)
  let ins=[x[8]]
  for(let j=8;j<104;j++)ins.push((s[j%12]+q[j%16]-ins.at(-1)+8)%8)
  check(ins[96]===x[8]);uniform(ins.slice(0,96))
  check(x[8]===(b===47?4:k%2?5:6))
 }
}
for(let S of ["754100547003475","6314302006014312"])console.log([S.length,triangle(digits(S))])
