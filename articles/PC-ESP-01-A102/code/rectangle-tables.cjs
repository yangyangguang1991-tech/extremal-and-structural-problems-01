"use strict"
const ok=b=>{if(!b)throw Error("check failed")}
const R=n=>Array.from({length:n},(_,i)=>i)
const edge=(x,y)=>[x,y].sort().join("-")
for(let [na,nb] of [[1,1],[2,2],[3,3],[4,4],[1,5],[5,1],[2,3],[3,2],[5,3],[3,5]]){
  let F=[],X=new Set(),Y=new Set(),XS=new Map(),YS=new Map()
  let U=(a,i)=>a+(i%3)
  function band(p,a,b,d,turn){
    let u=i=>U(a,i),z=i=>U(b,i)
    let w=i=>p+"w"+(i%6),v=i=>p+"v"+(i%6)
    if(turn!==null)XS.set(w(0),[turn])
    let put=(m,q)=>F.push({m,q,p,b,d})
    for(let i of R(3)){
      put([u(i),w(2*i),w(2*i+1)],1)
      put([u(i),w(2*i+1),w(2*i+2)],1)
      put([u(i),w(2*i+2),u(i+1)],1)
    }
    for(let j of R(6)){
      put([w(j),w(j+1),v(j+1)],-1)
      put([w(j),v(j+1),v(j)],-1)
      put([v(j),v(j+1),z(j+1)],-2)
      put([v(j),z(j+1),z(j)],-2)
    }
  }
  band("P","A","A",[1,0],null)
  band("Q","B","B",[-1,0],null)
  band("R","A","B",[0,0],na-1)
  band("S","B","A",[0,1],0)
  function cap(p,a,j,q){
    XS.set(p,[0]); YS.set(edge(p,U(a,0)),[j])
    for(let i of R(3))
      F.push({m:[p,U(a,i),U(a,i+1)],p,b:a,d:[0,0],q})
  }
  cap("C","A",0,1);cap("D","B",nb-1,-1)
  let rows=new Map(),sums=[],piv=new Map(),shifts=new Map()
  let cols=0,degree=0n,nz=0, M=2*na*nb-1
  function idx(a,b,r){
    let k=a+"|"+b
    if(!rows.has(k)){rows.set(k,sums.length);sums.push(0n)}
    let h=rows.get(k)
    sums[h]+=r
    return h
  }
  function weight(p,i,j){
    if(i<0||i>=na||j<0||j>=nb)return 0n
    let a=2*na*j+i,b=2*na*j+2*na-1-i
    let e={P:i<na-1?a:-1,Q:i>0?b:-1,R:i===na-1?a:-1,
           S:i===0&&j<nb-1?b:-1,C:i+j===0?0:-1,
           D:i===0&&j===nb-1?M:-1}[p]
    return e<0?0n:1n<<BigInt(e)
  }
  for(let [f,{m,q,p,b,d}] of F.entries()){
    let h=x=>q===-2&&x[0]===b?d:[0,0]
    for(let l of R(3))for(let dir of [1,-1]){
      let x=m[l],x2=m[(l+dir+3)%3],y=edge(x,x2)
      X.add(x);Y.add(y)
      let dx=h(x),dy=q===-2&&x[0]===b&&x2[0]===b?d:[0,0]
      let rxy=[dy[0]-dx[0],dy[1]-dx[1]]
      let key=x+":"+y
      if(shifts.has(key))ok(shifts.get(key)===String(rxy))
      else shifts.set(key,String(rxy))
      let B=-dx[0]-dy[1]
      ok(B===-dx[0]-dx[1]-rxy[1])
      ok(B===rxy[0]-dy[0]-dy[1])
      ok(B*B===dx[0]**2+dy[1]**2)
      for(let i of XS.get(x)||R(na))for(let j of YS.get(y)||R(nb)){
        let k=i+j+B
        if(k<0||k>=na+nb-1)continue
        let r=BigInt(dir*Math.sign(q))*weight(p,i-dx[0],j-dy[1])
        if(r>0n)degree+=r
        if(r!==0n)nz++
        let A="x"+x+":"+i,D="y"+y+":"+j,C="z"+f+":"+k
        let v=new Set([idx(A,D,r),idx(A,C,r),idx(D,C,r)])
        cols++
        while(v.size){
          let g=Math.max(...v)
          if(!piv.has(g)){piv.set(g,v);break}
          for(let e of piv.get(g))if(v.has(e))v.delete(e);else v.add(e)
        }
      }
    }
  }
  ok(X.size===56&&Y.size===192&&F.length===138)
  ok(new Set(F.map(({m})=>[...m].sort().join(","))).size===F.length)
  ok(sums.every(v=>v===0n))
  ok(piv.size===cols-1)
  ok(nz===6*(33*M+6))
  ok(degree===108n*(1n<<BigInt(M))-90n)
  console.log(na,nb,cols,nz,piv.size,String(degree))
}
