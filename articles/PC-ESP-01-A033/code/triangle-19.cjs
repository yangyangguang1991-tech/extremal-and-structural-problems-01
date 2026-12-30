function tritest(m,n,word){
 let h=Array(m).fill(0),a=Array.from({length:n},(_,j)=>((word(j)%m)+m)%m)
 for(let k=n;k>0;k--){
  for(let j=0;j<k;j++)h[a[j]]++
  for(let j=0;j<k-1;j++)a[j]=(a[j]+a[j+1])%m
 }
 if(!h.every(t=>2*m*t===n*(n+1)))throw Error('not balanced')
 console.log([m,n,h[0]])
}
for(let [m,L] of [[13,364],[37,2812],[169,4732],[73,10804],[97,19012]]){
 let c=[2,m-3]
 while(c.length<L)c.push((4*m-3*c.at(-1)-c.at(-2))%m)
 tritest(m,L-1,j=>j*c[j])
}
function pow(a,j,p){
 let u=1
 while(j){if(j%2)u=u*a%p;a=a*a%p;j=Math.floor(j/2)}
 return u
}
for(let [m,k,a] of [[29,35,23],[53,65,15],[67,22,14],[79,13,21]]){
 if(pow(a,k,m)!==1||pow(a+1,k,m)!==1)throw Error('order')
 tritest(m,m*k-1,j=>j*pow(a,j,m))
}
tritest(41,1434,j=>j*[2,14,30,37,37,30,14][j%7])
let n=4062
tritest(239,n,j=>j*pow(216,j,239)-(n-1-j)*pow(216,n-1-j,239))
