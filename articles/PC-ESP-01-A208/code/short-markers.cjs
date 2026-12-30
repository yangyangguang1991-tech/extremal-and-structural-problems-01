function check(ok) {
  if (!ok) throw Error("verification failed")
}
function markers(x) {
  const N=x.length, out=[]
  for(let i=0;i<N;i++){
    let w=0
    for(let j=0;j<5;j++) w=2*w+x[(i+j)%N]
    if(w===3 || w===5) out.push([i,w===3?1:-1])
  }
  return out
}
function writeMarker(x,i,h) {
  for(const j of [4,h===1?3:2]) x[(i+j+x.length)%x.length]=1
}
function step(x) {
  const N=x.length, m=new Map(markers(x)), y=Array(N).fill(0)
  for (const [i,h] of m) {
    if ([5,6].some(d => m.get((i+d*h+N)%N)===-h)) continue
    writeMarker(y,i+h,h)
  }
  return y
}
function walk(x,n) {
  const N=x.length, a=markers(x), y=Array(N).fill(0)
  check(2*n+4 < N)
  for (const [i,h] of a) {
    const d=j => ((j-i)*h+N)%N
    let s=0
    for (const [j,w] of a.slice().sort(([j],[k])=>d(j)-d(k))) {
      if (d(j)>2*n+4) break
      s+=h*w
      if (!s) break
    }
    if (s) writeMarker(y,i+h*n,h)
  }
  return y
}
let times=0, windows=0, counts=0
for(let mask=0;mask<1024;mask++) {
  const x=Array(72).fill(0)
  let j=0
  for(let i=0;i<10;i++) { writeMarker(x,j,mask>>i&1?1:-1); j+=[5,6,7,8,9][i%5] }
  let y=x
  for(let n=1;n<=30;n++){
    y=step(y)
    check(y.join("")===walk(x,n).join(""))
    times++
  }
}
for(let m=0;m<2**19;m++){
  const x=Array.from({length:19},(_,i)=>m>>i&1)
  const w=(i,h)=>x.slice(i,i+5).join("")===(h===1?"00011":"00101")
  const alive=(i,h)=>w(i,h)&&![5,6].some(d=>w(i+h*d,-h))
  const bit=alive(5,1)||alive(4,1)||alive(8,-1)||alive(6,-1)
  check(step(x)[9]===Number(bit))
  windows++
}
const C=(n,k)=>k<0||k>n?0:k===0?1:C(n-1,k-1)*n/k
for(let n=1;n<=7;n++) {
  const len=2*n+4, freq=[0,0,0,0,0]
  for(let m=0;m<2**len;m++){
    const x=Array.from({length:len},(_,i)=>m>>i&1)
    let hits=0
    for(let j=0;j+4<len;j++){
      const v=x.slice(j,j+5).join("")
      if(v==="00011"||v==="00101")hits++
    }
    freq[hits]++
  }
  for(let k=0;k*5<=len;k++){
    check(freq.reduce((a,f,m)=>a+f*C(m,k),0)===C(len-4*k,k)*2**(len-4*k))
    counts++
  }
}
console.log(times,windows,counts)
