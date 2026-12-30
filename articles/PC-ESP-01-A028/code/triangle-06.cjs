function rows(s,L,m=8){let z=[s],a=s;for(let i=0;i<L;i++){a=a.map((v,j)=>(v+a[(j+1)%a.length])%m);z.push(a)}return z}
function hist(r,L,m=8){let h=Array(m).fill(0);for(let i=0;i<L;i++)for(let j=0;j<r[i].length;j++)h[r[i][j]]++;return h}
function balanced(h){return h.every(x=>x===h[0])}
const L=48,m=8,w=4
function vec(x){return Array.from({length:w},(_,i)=>x>>(3*i)&7)}
function tri(n,seed,l=0,r=0,t=0,first=false){
 let a=[],u=vec(l),v=vec(r),z=vec(t)
 for(let j=0;j<n;j++){
  a.push((seed[j%seed.length]+(u[j]||0)+(v[n-1-j]||0)+z[0])&7)
  for(let k=0;k<w;k++)z[k]=((z[k+1]||0)-z[k])&7
 }
 if(first)return a
 let h=Array(m).fill(0)
 while(a.length){
  for(let i=0;i<a.length;i++){h[a[i]]++;if(i+1<a.length)a[i]=(a[i]+a[i+1])&7}
  a.pop()
 }
 return h
}

const s=Array.from("730057154673",Number), table=rows(s,48)
if(table[48].join("")!==s.join("")||!balanced(hist(table,48)))throw Error("tile")
for(let n=32;n<=320;n+=48){
 const h=tri(n,s,4007,1479,2487)
 if(!balanced(h))throw Error("unbalanced")
 console.log([n,h])
}
