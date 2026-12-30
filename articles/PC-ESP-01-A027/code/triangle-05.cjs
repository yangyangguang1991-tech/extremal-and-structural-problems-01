"use strict"
let tested=0
for(let m=1;m<=55;m+=2) for(let n=1;n<=325;n+=3) {
  if(n%m&&(n+1)%m) continue
  function value(i,j){
    const h=n-1-i-j
    const t=((j-i)%3+3)%3
    const e=[j-h,h-i,i-j][t]
    return (((i%2?-1:1)*e)%m+m)%m
  }
  const a=Array.from({length:n},(_,j)=>value(0,j)),freq=Array(m).fill(0)
  for(let i=0;i<n;i++) {
    for(let j=0;j<n-i;j++) {
      if(a[j]!==value(i,j)) throw Error("recurrence")
      freq[a[j]]++
    }
    for(let j=0;j<n-i-1;j++) a[j]=(a[j]+a[j+1])%m
  }
  if(freq.some(x=>x*2*m!==n*(n+1))) throw Error("imbalance")
  tested++
}
console.log("Admissible parameter pairs checked",tested)
