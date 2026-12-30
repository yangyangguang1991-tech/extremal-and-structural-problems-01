function search(H = 600445) {
  const buckets = new Map(), out = []
  const gcd = (x,y) => y ? gcd(y,x%y) : Math.abs(x)
  const prod = A => A.reduce((s,t) => s*BigInt(t),1n)
  const power = (A,j) => A.reduce((s,t) => s+BigInt(t)**BigInt(j),0n)
  const roots = (P,h) => P.flatMap(([u,v]) =>
      [u+v,u-v].flatMap(t => [(h+t)/2,(h-t)/2])).sort((a,b) => a-b)
  for (let u=1; u*u<=H; u+=2) {
    for (let v=2; u*u+v*v<=H; v+=4) {
      const M=u*u+v*v
      if (!buckets.has(M)) buckets.set(M,[])
      buckets.get(M).push([u,v,BigInt(u*v/2)**2n])
    }
  }
  for (const M of [...buckets.keys()].sort((x,y) => x-y)) {
    const R=buckets.get(M), table=new Map()
    for (let i=0; i<R.length; i++) for (let j=i; j<R.length; j++) {
      const P=[R[i],R[j]], s=R[i][2]+R[j][2]
      if (!table.has(s)) table.set(s,[])
      for (const Q of table.get(s)) {
        const h=Math.max(...[...P,...Q].map(([u,v])=>u+v))
        const X=roots(P,h), Y=roots(Q,h)
        const C=prod(X)-prod(Y)
        if (!C || [...X,...Y].reduce(gcd)!==1) continue
        for (let k=1; k<=7; k++)
          if (power(X,k)!==power(Y,k)) throw Error("power sums")
        const val=(C & -C).toString(2).length-1
        out.push([M,val,(C<0n ? -C : C).toString(),X,Y])
      }
      table.get(s).push(P)
    }
  }
  return out
}
const cases=search()
if(cases.length!==2 || cases[0][0]!==67405 || cases[0][1]!==7 ||
  cases[1][0]!==600445 || cases[1][1]!==6)throw Error('unexpected cases')
console.log(JSON.stringify(cases))
