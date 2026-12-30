function check(ok) {
  if (!ok) throw Error("verification failed")
}
function markers(x) {
  const N = x.length, at = i => x[(i+N)%N], out = []
  for (let i=0; i<N; ++i) {
    if (!at(i-2) && !at(i-1) && at(i) && at(i+3) &&
        !at(i+4) && !at(i+5) && at(i+1)!==at(i+2))
      out.push([i, at(i+1) ? -1 : 1])
  }
  return out
}
function writeMarker(x,i,h) {
  for (const j of [0,h===1?2:1,3]) x[(i+j+x.length)%x.length] = 1
}
function step(x) {
  const N=x.length, m=new Map(markers(x)), y=Array(N).fill(0)
  for (const [i,h] of m) {
    if ([6,7].some(d => m.get((i+d*h+N)%N)===-h)) continue
    writeMarker(y,i+h,h)
  }
  return y
}
function walk(x,n) {
  const N=x.length, a=markers(x), y=Array(N).fill(0)
  check(2*n+5 < N)
  for (const [i,h] of a) {
    const d=j => ((j-i)*h+N)%N
    let s=0
    for (const [j,w] of a.slice().sort(([j],[k])=>d(j)-d(k))) {
      if (d(j)>2*n+5) break
      s+=h*w
      if (!s) break
    }
    if (s) writeMarker(y,i+h*n,h)
  }
  return y
}
let timeChecks=0, wordChecks=0
for (let mask=0; mask<1024; ++mask) {
  const x=Array(80).fill(0)
  for (let i=0;i<10;i++) writeMarker(x,8*i+(i%3), ((mask>>i)&1)?1:-1)
  let y=x
  for (let n=1;n<=24;n++) {
    y=step(y)
    check(y.join("")===walk(x,n).join(""))
    timeChecks++
  }
}
function formula(x,n) {
  const U=i=>{
    for (let j=0;j<=i;j++) if (!x[n-i+2*j]) return 0
    return 1
  }
  const P=i=>{
    if (!i) return x[n]
    let v=1
    for (let j=0;j<=i;j++) if ((j&i)===j) v^=x[n-i+2*j]
    return v
  }
  if (U(n)) return 1
  if (U(n-1)) return P(n)
  for (let i=1;i<n;i++)
    if (!U(i) && U(i-1) && !x[n-i-1] && !x[n+i+1]) return P(i)
  return 0
}
for (let n=1;n<=8;n++) {
  for (let m=0;m<2**(2*n+1);m++) {
    const x=Array.from({length:2*n+1},(_,i)=>(m>>i)&1)
    let z=m
    for (let t=0;t<n;t++) {
      const a=z,b=z>>1,c=z>>2
      z=(a&c)|(b&~a&~c)
    }
    check((z&1)===formula(x,n))
    wordChecks++
  }
}
console.log(timeChecks,wordChecks)
