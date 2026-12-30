// Exact outward interval arithmetic. Common scale B.
const B=10n**36n
const point=x=>[x*B,x*B]
const val=(x,d=1n)=>[x*B/d,(x*B+d-1n)/d]
const add=([x,y],[u,v])=>[x+u,y+v]
const sub=([x,y],[u,v])=>{if(x<v)throw 'negative';return [x-v,y-u]}
const mul=([x,y],[u,v])=>[x*u/B,(y*v+B-1n)/B]
function isqrt(n){
 let l=0n,h=n+1n
 while(h-l>1n){let t=(l+h)/2n;if(t*t<=n)l=t;else h=t}
 return l
}
const rt=([x,y])=>[isqrt(x*B),isqrt(y*B)+1n]
const sq=x=>mul(x,x), cube=x=>mul(sq(x),x)
const half=x=>mul(x,val(1n,2n)),power=x=>mul(x,rt(x))
function eig(T,D){
 let gap=rt(sub(sq(T),mul(point(4n),D)))
 return [half(add(T,gap)),half(sub(T,gap))]
}
function cert(k){
 let [x,u,y,z,b,v]=[462801184n,7164997n,1004186n,3210468n,564455n,6931700n].map(i=>val(i,10n**8n))
 let one=point(1n),s=add(one,u),w=add(y,b)
 let ds=sub(mul(s,y),sq(z)), dr=sub(mul(u,w),sq(z))
 let T=add(add(mul(s,u),mul(y,w)),mul(point(2n),sq(z)))
 let [t1,t2]=eig(T,mul(ds,dr)), [s1,s2]=eig(add(s,y),ds)
 let N=power(rt(mul(x,add(x,one)))),D=power(x),h=one
 let fn=add(power(rt(t1)),power(rt(t2))),fd=add(power(s1),power(s2))
 for(let i=0;i<k;i++){N=add(N,mul(fn,h));D=add(D,mul(fd,h));h=mul(h,power(b))}
 N=add(N,mul(h,power(rt(mul(v,add(v,one))))))
 D=add(D,mul(h,power(add(v,one))))
 let r=[0n,1036437086000n,1036437095868n,1036437095872n][k]
 let L=val(r,10n**12n),U=val(r+[0n,1000n,1n,1n][k],10n**12n)
 if(sq(N)[0]<=mul(cube(L),sq(D))[1]||sq(N)[1]>=mul(cube(U),sq(D))[0])throw 'interval'
 return [k,2*k+2,String(L[0]),String(U[1])]
}
for(let k of [1,2,3]) console.log(cert(k))
