"use strict"
const ok=b=>{if(!b)throw Error("check failed")}
const R=n=>Array.from({length:n},(_,i)=>i)
for(let m of [3,4,5,6,7,8,10,12,20,40,100]){
  let w=[1n]
  for(let i=1;i<=m-2;i++)w.push(-w[i-1]-(i>=5?w[i-5]:0n))
  w.push(-w.reduce((x,y)=>x+y,0n))
  let E=[]
  for(let c of R(3)){
    let used=new Set()
    function block(v){
      for(let i of v){ok(!used.has(i));used.add(i)}
      ok(v.reduce((x,i)=>x+w[i],0n)===0n)
      for(let i of v.slice(1)){
        let j=v[0],a=c*m,b=((c+1)%3)*m
        let z=[[a+i,1],[a+j,-1],[b+i,-1],[b+j,1]]
        E.push([z,w[i]])
      }
    }
    for(let i=1;i<=m-2;i++)if(i%3===c)
      block(i<5?[i,i-1]:[i,i-1,i-5])
    block([m-1,...R(m-1).filter(j=>!used.has(j))])
    ok(used.size===m)
  }
  let piv=new Map(),s=R(3*m).map(()=>0n),N=0n
  for(let [z,r] of E){
    ok(r!==0n);N+=r<0n?-r:r
    let b=0n
    for(let [i,j] of z){s[i]+=BigInt(j)*r;b^=1n<<BigInt(i)}
    while(b){
      let h=b&(-b)
      if(!piv.has(h)){piv.set(h,b);break}
      b^=piv.get(h)
    }
  }
  ok(s.every(x=>x===0n)&&E.length===2*m-1&&piv.size===2*m-2)
  let ans="-"
  if(m<=8){
    let v=R(3*m).map(()=>0),count=0,total=0
    function walk(j){
      if(j===E.length){total++;if(v.every(x=>x===0))count++;return}
      let [z,r]=E[j],b=Math.abs(Number(r)),a=Math.sign(Number(r))
      for(let l=0;l<=b;l++){
        walk(j+1)
        if(l!==b)for(let [i,h] of z)v[i]+=a*h
      }
      for(let [i,h] of z)v[i]-=a*h*b
    }
    walk(0);ok(count===2);ans=count+"/"+total
  }
  console.log(m,E.length,piv.size,String(N),String(2n*N),ans)
}
