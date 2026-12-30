"use strict"
const ok=b=>{if(!b)throw Error("check failed")}
const R=n=>Array.from({length:n},(_,i)=>i)
const words=["0000","1000","1100","0110","1011","0001"]
const alpha=[-2,2,-1,1,-1,1]
for(let [u,v] of [[1,1],[1,2],[2,2],[2,3],[3,4]]){
  let rows=new Map(),pair=new Map(),vals=[],rank=new Map(),N=0,nz=0,pos=0n
  let F=[],E=new Set(),zero=[0,0]
  function addRow(name,w){
    if(!rows.has(name)){rows.set(name,rows.size);vals.push(0n)}
    let z=rows.get(name);vals[z]+=w;return z
  }
  function g(t,a,b){
    if(a<0||a>=u||b<0||b>=v)return -1
    if(t==="H")return a===0&&b===0?0:-1
    if(t==="T")return a===0&&b===v-1?2*u*v:-1
    let k=1+2*u*b
    if(t==="P")return a<u-1?k+a:-1
    if(t==="Q")return a>0?k+2*u-1-a:-1
    if(t==="R")return a===u-1?k+a:-1
    return a===0&&b<v-1?k+2*u-1:-1
  }
  for(let [t,src,dst,d] of [["H","","A",zero],["P","A","A",[1,0]],
        ["R","A","B",zero],["Q","B","B",[-1,0]],["S","B","A",[0,1]],["T","B","",zero]]){
    for(let h of R(2))for(let l of R(6)){
      let z=t+h+"-"+l,M=[],shifts=new Map()
      function A(i){return t+"a"+(i%6)}
      for(let i of R(6)){
        M.push(A(i))
        if(i<4||i===5){
          let f=i===5?t+"i"+Number(l===(h?5:1)):t+"n"+h+i+words[l][i]
          M.push(f+"s",f+"m",f+"t")
        }else{
          let a=h?dst:src,key=t+"p"+h,mid=a||key+"off"
          let bit=Number(a!==""&&l===(h?1:5))
          let p=[mid+"s",mid+"m"+bit,mid+"t"]
          if(a&&h)for(let r of p)shifts.set(r,d)
          M.push(key+"s",key+"l",...p,key+"r",key+"t")
        }
      }
      ok(M.length===28&&new Set(M).size===28)
      let X=M.filter((_,i)=>!(i%2)),Y=M.filter((_,i)=>i%2),e=[]
      for(let i of R(28)){
        let x=M[(i+i%2)%28],y=M[i+1-i%2]
        let dx=shifts.get(x)||zero,dy=shifts.get(y)||zero
        let q=x+"|"+y,r=[dy[0]-dx[0],dy[1]-dx[1]]
        if(pair.has(q))ok(pair.get(q)===String(r));else pair.set(q,String(r))
        let B=-dx[0]-dy[1]
        ok(B===-dx[0]-dx[1]-r[1]&&B===r[0]-dy[0]-dy[1])
        ok(B*B===dx[0]**2+dy[1]**2)
        E.add(q);e.push([x,y,dx,dy,1-2*(i%2)])
      }
      F.push({t,h,l,z,X,Y,e})
    }
  }
  for(let {t,h,l,z,X,Y,e} of F){
    let allowed=0
    for(let x of X)for(let y of Y)if(E.has(x+"|"+y))allowed++
    ok(allowed===28)
    for(let [x,y,dx,dy,sign] of e){
      let I=R(u),J=R(v)
      if(x===t+"a0"){
        if(t==="R")I=[u-1]
        if(["H","S","T"].includes(t))I=[0]
      }
      if(y.startsWith(t+"n")&&(t==="H"||t==="T"))J=[t==="H"?0:v-1]
      for(let i of I)for(let j of J){
        let a=i-dx[0],b=j-dy[1],k=a+b
        if(k<0||k>u+v-2)continue
        let step=g(t,a,b)
        let w=step<0?0n:BigInt(sign*alpha[l])*(-2n)**BigInt(2*step+h)
        N++;if(w!==0n)nz++;if(w>0n)pos+=w
        let r=x+":"+i,s=y+":"+j,p=z+":"+k
        let V=new Map()
        for(let key of ["a"+r+"|"+s,"b"+r+"|"+p,"c"+s+"|"+p])
          V.set(addRow(key,w),1)
        while(V.size){
          let q=Math.max(...V.keys())
          if(!rank.has(q)){
            if(V.get(q)===2)for(let [j,n] of V)V.set(j,3-n)
            rank.set(q,V);break
          }
          let f=V.get(q)
          for(let [j,n] of rank.get(q)){
            let b=((V.get(j)||0)+6-f*n)%3
            if(b)V.set(j,b);else V.delete(j)
          }
        }
      }
    }
  }
  ok(vals.every(v=>v===0n)&&rank.size===N-1)
  ok(nz===28*12*(2*u*v+1)&&pos===112n*((1n<<BigInt(4*u*v+2))-1n))
  console.log(u,v,N,nz,rank.size,String(pos))
}
