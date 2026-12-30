function verify74B() {
  const K={
    19:[1,3,8,3,4,17,12,16,10,16,11,4,4,6,9,10,18,1],
    29:[0,4,4,22,21,16,18,2,2,0,7,24,10,15,8,8,1,1],
    43:[35,3,1,11,31,25,20,6,3,2,19,34,9,36,26,32,20,1]
  };
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const prime=p=>{for(let i=2;i*i<=p;i++)if(p%i===0)return false;return p>1};
  const exceptions=[];
  for(let d=1;d<=17;d++)for(let p=11;p<5*d;p++)
    if(prime(p)&&7*p>=34*d-6&&d/gcd(d,5*d+1-p)<=4)
      exceptions.push([p,d]);
  for(const [p] of exceptions){
    const mod=x=>(x%p+p)%p;
    const inv=x=>{for(let j=1;j<p;j++)if(mod(x*j)===1)return j;throw Error()};
    const a=K[p]; if(!a[15])throw Error("leading coefficient");
    for(let m of [2,-2,3,-3,4,-4]){
      const h=m*m*m-m, u=mod((3*m*m-2)*inv(2*h));
      const v=mod((-3*m**4+3*m*m-4)*inv(2*h*h));
      const k=[0,0,6,3,1][Math.abs(m)];
      const zero=()=>Array.from({length:6},()=>Array(3).fill(0));
      function multiply(F,x,y,z){
        const G=zero();
        for(let i=0;i<6;i++)for(let j=0;i+2*j<k;j++)
          G[i][j]=mod(x*F[i][j]+(i?y*F[i-1][j]:0)+(j?z*F[i][j-1]:0));
        return G;
      }
      const S=zero();
      for(let i=0;i<=6;i++)for(let j=0;j<=4;j++)if((i+j)%2===0){
        let F=zero(); F[0][0]=a[(5*i+j)/2];
        for(let t=0;t<i;t++)F=multiply(F,m,1,0);
        for(let t=0;t<j;t++)F=multiply(F,u,v,1);
        for(let r=0;r<6;r++)for(let s=0;s<3;s++)S[r][s]+=F[r][s];
      }
      if(S.flat().some(x=>mod(x)))throw Error("contact");
    }
  }
  return exceptions;
}
show(verify74B());

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
