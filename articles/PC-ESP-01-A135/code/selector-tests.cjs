function verify(){
  const fact=k=>k<2?1n:BigInt(k)*fact(k-1)
  let moments=0, prefixes=0
  for(let n=2;n<=30;n++){
    const N=k=>fact(n+k)/fact(n)
    // N3 * integral t^a (1-t)^(n+b), here a+b=2
    function beta(a,b) {return fact(a)*fact(n+b)*N(3)/fact(n+a+b+1)}
    if(beta(0,2)*2n/N(2)!==2n ||
       2n*beta(1,1)/N(1)!==2n ||
       beta(2,0)!==2n ||
       2n*beta(2,0)!==4n) throw Error("moment")
    moments++
  }
  function compositions(n,a,r) {
    if(a.length===n){
      const v=a.concat([r])
      let prod=1n,m=v[0]
      for(let j=1;j<=n;j++){m=Math.min(m,v[j]);prod*=BigInt(m)}
      if(prod*BigInt(n+1)**BigInt(n)>15n**BigInt(n)) throw Error("prefix")
      prefixes++
      return
    }
    for(let h=0;h<=r;h++)compositions(n,a.concat([h]),r-h)
  }
  for(let n=2;n<=6;n++)compositions(n,[],15)
  return {moments,prefixes}
}
const r=verify();
if(r.moments!==29||r.prefixes!==74596)throw Error("count");
console.log(JSON.stringify(r));
