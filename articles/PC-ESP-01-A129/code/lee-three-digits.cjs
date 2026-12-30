const B=10n**160n
function gh(x) {
 const v=x*x+x*B+B*B, w=v*v-x*x*x*B,
       b=(x*x+B*B)*(x+B),f=b+2n*x*x*B
 return [v**9n,x**3n*w*w*b*b*B,
         (x+B)**4n*f*f,16n*x**3n*v**3n*B]
}
function gp(y) {
 return [y**3n,(y+B)*B*B,(2n*y+B)**4n,16n*y**3n*(y+B)]
}
const cmp=(a,b,i=0)=>a[i]*b[i+1]-a[i+1]*b[i]
function sign(x) {
 const a=gh(x)
 let l=0n,r=20n*B
 if(cmp(a,gp(l))<=0n||cmp(a,gp(r))>=0n)throw "X range"
 while(r-l>1n){let h=(l+r)/2n;if(cmp(a,gp(h))>0n)l=h;else r=h}
 if(cmp(a,gp(l),2)>0n)return 1
 if(cmp(a,gp(r),2)<0n)return -1
 throw "roundoff"
}
let a=7n*B,b=13n*B
if(sign(a)>=0||sign(b)<=0)throw "bracket"
while(b-a>B/10n**78n){
 let x=(a+b)/2n
 if(sign(x)>0)b=x;else a=x
}
let S=10n**60n,l=S,r=2n*S
if(cmp(gh(a),[0n,0n,l**6n,S**6n],2)<=0n)throw "low"
while(r-l>1n){
 let h=(l+r)/2n
 if(cmp(gh(a),[0n,0n,h**6n,S**6n],2)>0n)l=h;else r=h
}
if(cmp(gh(b),[0n,0n,r**6n,S**6n],2)>=0n)throw "high"
console.log(String(l))
