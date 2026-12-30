"use strict"
const data=[[6,1,5,-14],[5,4,0,-36],[4,5,6,-76],[4,3,2,35],[1,4,6,31],[5,0,3,-23],[6,2,1,-7],[6,5,3,17],[1,6,5,-45],[2,0,1,-7],[0,4,2,-36],[3,0,2,-6],[6,3,4,-41]]
function det(matrix) {
  let a=matrix.map(r=>r.map(BigInt)),p=1n,sign=1n
  for(let i=0;i<a.length-1;i++){
    let h=i
    while(h<a.length&&a[h][i]===0n)h++
    if(h===a.length)return 0n
    if(h!==i){[a[h],a[i]]=[a[i],a[h]];sign=-sign}
    for(let r=i+1;r<a.length;r++)for(let j=i+1;j<a.length;j++){
      const t=a[i][i]*a[r][j]-a[i][j]*a[r][i]
      if(t%p!==0n)throw Error("division")
      a[r][j]=t/p
    }
    p=a[i][i]
  }
  return sign*a[a.length-1][a.length-1]
}
const cols=data.map(row=>Array.from({length:12},(_,i)=>
 Number(row[Math.floor(i/6)]===i%6)-Number(row[2]===i%6)))
const minors=cols.map((_,i)=>det(cols.filter((c,j)=>i!==j)))
if(!minors.every((d,i)=>d===BigInt(data[i][3])*(i%2?-1n:1n)))throw Error("minor")
const sums=[0,1,2].map(i=>data.reduce((s,row)=>s+(row[i]===2?row[3]:0),0))
if(!sums.every(x=>x===-7))throw Error("sums")
console.log(minors.join(" "),sums.join(" "))
