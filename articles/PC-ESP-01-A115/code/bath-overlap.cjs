function binomial(n,p){
 let a=new Float64Array(n+1);a[0]=1
 for(let j=0;j<n;j++)for(let k=j+1;k>=0;k--)
   a[k]=(1-p)*a[k]+(k?p*a[k-1]:0)
 return a
}
function measured(n,h){
 const p=2/3, s=p*(1-h)+(1-p)*h
 const p1=p*(1-h)/s,p0=p*h/(1-s),m=binomial(n,s)
 let mass=0,dist=0
 for(let j=0;j<=n;j++){
   let a=binomial(j,p1),b=binomial(n-j,p0),c=new Float64Array(n+2)
   for(let x=0;x<=j;x++)for(let y=0;y<=n-j;y++)c[x+y]+=a[x]*b[y]
   for(let k=0;k<=n+1;k++){
     mass+=m[j]*c[k]
     dist+=m[j]*(Math.sqrt(c[k])-Math.sqrt(k?c[k-1]:0))**2
   }
 }
 if(Math.abs(mass-1)>1e-10||dist>2+1e-10)throw Error("mass")
 if(h===0&&Math.abs(dist-2)>1e-10)throw Error("aligned")
 if(h>0&&dist>1/((n+1)*s*p1*(1-p1))+1e-10)throw Error("bound")
 return dist
}
for(let n of [1,8,32,128,256]){
 console.log([n,...[0,0.01,0.10,0.50].map(h=>measured(n,h))])
}
