// Symbolic four-qubit check using the Node.js standard library.
// Quadratic coefficients scaled by 32 are ordered aa, ab, ac, ae, bb, bc, be, cc, ce, ee.
'use strict'
const assert = require('node:assert/strict')
const eq = assert.deepStrictEqual
const seq = n => Array.from({length:n}, (_,j)=>j)
const real = [1,0,-1,0], imag = [0,1,0,-1]
const pop = z => z.toString(2).split('1').length - 1
const mod = n => (n%4+4)%4
const dot = (u,v) => u.reduce((s,x,j)=>s+x*v[j],0)
const sub = (u,v) => u.map((x,j)=>x-v[j])
const mul = ([a,b],[c,d]) => [a*c-b*d,a*d+b*c]
const adj = ([a,b]) => [a,-b]
const f = seq(16).map(z=>pop(z)-1+Number(z===0))
function amp(b) {
  return [0,1].map(l => {
    const z = ((b^(b<<1))&14)+l
    return [z,mod(f[z]+2*(b&1)*l)]
  })
}
const rows = []
for (let j=1;j<=4;j++) for (const P of 'XYZ') {
  const F = 16>>j
  const sign = j===4 && P==='Y' ? 2:0
  const terms = []
  for (const b of seq(16)) {
    const B = P==='Z' ? b : b^F
    const y = P==='X' ? 0 : (b&F?2:0)+Number(P==='Y')
    for (const [z,p] of amp(b)) for (const [w,q] of amp(B)) {
      terms.push([z,w,mod(p-q+y+sign)])
    }
  }
  // B_P = 1/4 sum i^k exp(i(phi_z-phi_w))
  rows.push(terms)
}
function combine(terms) {
  const out = {}
  for (const [z,w,k] of terms) {
    const key = [z,w].join(',')
    const c = out[key] ??= [0,0]
    c[0] += real[k]
    c[1] += imag[k]
  }
  for (const key of Object.keys(out)) if (!out[key][0]&&!out[key][1]) delete out[key]
  return out
}
const flip=[8,9,1,12,13,1,6,7,1,2,3,1]
const mask=[8,7,15,12,11,7,6,5,3,3,2,1]
const pairs=[10,9,11,6,7,8,3,4,5,1,0,2]
const iota=z=>((z&8)>>2)+(z&4)+((z&2)<<2)+(pop(z)%2)
for (const j of seq(12)) {
  const expected=[]
  for (const z of seq(16)) {
    const w=z^flip[j]
    const k=mod(([3,4,6,7].includes(j)?2:3)+2*pop(z&mask[j])+Number(!z)-Number(!w))
    expected.push([z,w,k],[z,w,k])
  }
  eq(combine(rows[j]),combine(expected))
  eq(combine(rows[j].map(([z,w,k])=>[iota(z),iota(w),k])),combine(rows[pairs[j]]))
  eq(rows[j].reduce((s,[z,w,k])=>s+real[k],0),4)
}
const gradients=rows.map(terms=>seq(16).map(z=>terms.reduce(
  (s,[x,y,k])=>s-imag[k]*(Number(x===z)-Number(y===z)),0)/4))
const M=gradients.slice(1).map(v=>sub(v,gradients[0]))
function det(M) {
  const A=M.map(v=>v.map(x=>BigInt(x)))
  let div=1n, sign=1n
  for (let k=0;k<A.length-1;k++) {
    const p=A.findIndex((r,i)=>i>=k && r[k]!==0n)
    if (p<0) return 0n
    if (p!==k) {
      const t=A[k]
      A[k]=A[p]
      A[p]=t
      sign=-sign
    }
    for (let i=k+1;i<A.length;i++) for (let j=k+1;j<A.length;j++) {
      const n=A[k][k]*A[i][j]-A[i][k]*A[k][j]
      eq(n%div,0n)
      A[i][j]=n/div
    }
    div=A[k][k]
  }
  return sign*A.at(-1).at(-1)
}
const minor=M.map(r=>[1,2,3,4,5,6,7,8,10,12,14].map(j=>r[j]))
const J=M.slice(0,5).map(r=>[r[1],r[3]+r[8],r[4]+r[5],r[6]+r[12],r[10]])
eq(det(minor),32n)
eq(det(J),-4n)
eq(J,[[-2,1,-2,0,0],[-1,-1,-2,2,2],[-1,-1,-2,-1,1],[-1,-1,-2,0,1],[-1,1,-2,0,0]])
function twice([a,b,c,e]) {
  const u=2*(b+e-a)-c
  return [0,2*a,2*a,2*(a-c),u,u,2*c,2*c,2*(a-c),2*a,2*(b-c),2*b,2*c,2*c,2*e,2*e]
}
const T=seq(4).map(i=>twice(seq(4).map(j=>Number(i===j))))
for (const r of M) for (const v of T) eq(dot(r,v),0)
const Q=rows.map(terms=>{
  const q=[]
  for(let i=0;i<4;i++) for(let j=i;j<4;j++) {
    q.push(terms.reduce((s,[x,y,k])=>s-real[k]*(i===j?1:2)*
      (T[i][x]-T[i][y])*(T[j][x]-T[j][y]),0))
  }
  return q
})
const q1=[0,0,32,0,0,0,0,-16,0,0]
const q2=[-64,128,-64,64,-64,96,-64,-56,32,0]
const q3=[0,0,64,0,0,-64,0,48,0,0]
const zero=Array(10).fill(0)
eq(Q.slice(0,6).map(r=>sub(r,Q[1])),[q1,zero,zero,q2,q3,zero])
const p=twice([2,5,4,-1]).map(x=>x/2)
const cubic=rows.map(terms=>terms.reduce((s,[x,y,k])=>s+imag[k]*(p[x]-p[y])**3,0))
eq(cubic[0]-cubic[1],624)
console.log('OK: Pauli formula, involution, minors 32 and -4, tangent, quadratics and cubic 13/4.')
const planes=[
  [[1,1,0,0],[0,0,0,1]],
  [[1,1,0,0],[0,-1,0,1]]
].map(basis=>basis.map(r=>twice(r).map(x=>x/2)))
for(const [A,E] of planes) for(const terms of rows) {
  const coeff=combine(terms.map(([z,w,k])=>[A[z]-A[w],E[z]-E[w],k]))
  eq(coeff,{'1,0':[2,0],'-1,0':[2,0]})
}
console.log('OK: all 12 signed observables on both planes equal cos(a).')
function matrix([A,E],sign,mask) {
  const M=seq(4).map(()=>Array(4))
  for(const b of seq(16)) {
    const terms=amp(b)
    const e=E[terms[0][0]]
    let x=0,y=0
    for(const [z,k] of terms) {
      eq(E[z],e)
      const q=mod(k+sign*A[z])
      x+=real[q]
      y+=imag[q]
    }
    eq(x*x+y*y,2)
    let r=0,c=0
    for(const bit of [8,4,2,1]) {
      if(mask&bit) r=2*r+Number(!!(b&bit))
      else c=2*c+Number(!!(b&bit))
    }
    M[r][c]={e,v:[x,y]}
  }
  return M
}
function purity(M) {
  const sums=seq(9).map(()=>[0,0])
  for(const i of seq(4)) for(const j of seq(4))
  for(const k of seq(4)) for(const l of seq(4)) {
    const [a,b,c,d]=[M[i][k],M[j][k],M[j][l],M[i][l]]
    const n=a.e-b.e+c.e-d.e
    const [x,y]=mul(mul(a.v,adj(b.v)),mul(c.v,adj(d.v)))
    sums[4+n][0]+=x
    sums[4+n][1]+=y
  }
  for(let i=0;i<=4;i++) {
    eq(sums[4+i],sums[4-i])
    eq(sums[4+i][1],0)
  }
  return sums.slice(4).map(([x])=>x/4)
}
const expected=[
  [[[136,48,12,0,0],[136,-48,12,0,0],[64,0,0,0,0]],
   [[156,32,16,0,2],[88,-16,4,0,0],[88,-16,4,0,0]]],
  [[[120,24,12,0,0],[120,-24,12,0,0],[96,0,0,0,0]],
   [[124,16,16,0,2],[104,-8,4,0,0],[104,-8,4,0,0]]]
]
const results=[1,-1].map(s=>planes.map(P=>[12,10,9].map(m=>purity(matrix(P,s,m)))))
eq(results,expected)
console.log('OK: all 12 endpoint purity polynomials from direct circuit amplitudes.')
