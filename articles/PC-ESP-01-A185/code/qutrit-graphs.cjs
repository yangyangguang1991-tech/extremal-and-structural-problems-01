"use strict";
const FS=[];
function check(q) { if (!q) throw Error("verification failed") }
function rows(s) {
  return s.split(" ").map(w=>Array.from(w, Number))
}
function circulant(w) {
  const n=w.length
  return Array.from({length:n},(_,i)=>
    Array.from({length:n},(_,j)=>+w[(j-i+n)%n]))
}
const graphs=[
  rows("022100022 201000121 210002211 100021001 000202111 002120110 012011002 221011002 211110220"),
  rows("022222221 200000212 200020102 200010120 202101221 200010011 221120021 210221201 122011110"),
  rows("020002121 200212010 000012011 020001011 011001221 222110121 100021011 211122101 101111110"),
  rows("002022022 002200201 220001020 020000121 200000211 201000112 020121010 202211101 210112010")
]
const witness=[
  [35,88,"220210000 010201000 120000100"],
  [11,84,"012100000 120010000 010000100"],
  [14,97,"121100000 111001000 210000100"],
  [14,81,"101100000 212010000 110000100"]
]
function inspect(G,cert) {
  const n=G.length, t=Math.floor(n/2), whole=(1<<n)-1
  const pop=x=>x.toString(2).split("1").length-1
  const z=x=>G.map(r=>r.reduce((s,c,j)=>s+c*x[j],0)%3)
  const support=(x,y)=>x.reduce((s,c,i)=>s|((c||y[i])?1<<i:0),0)
  const vectors=[], weight=Array(n+1).fill(0)
  for (let i=0;i<n;i++) {
    check(G[i].length===n && G[i][i]===0)
    for(let j=0;j<n;j++) check(G[i][j]===G[j][i])
  }
  for (let m=0;m<3**n;m++) {
    const x=Array.from({length:n},(_,i)=>Math.floor(m/3**i)%3)
    const y=z(x), mask=support(x,y), d=pop(mask)
    weight[d]++
    if (m) check(d>t)
    if (d<=n-t+1) vectors.push({x,y,mask})
  }
  function commutes(L,C) {
    for(const a of L) for(const b of L) {
      let e=0
      for(let j=0;j<n;j++) if(C>>j&1)
        e+=a.x[j]*b.y[j]-b.x[j]*a.y[j]
      if(e%3!==0) return false
    }
    return true
  }
  const cuts=[];let small=0,large=0,failed=0,failedCuts=0
  for(let S=1;S<=whole;S++) {
    const r=pop(S)
    if(r!==n-t && r!==n-t+1) continue
    const L=vectors.filter(v=>(v.mask & ~S)===0)
    check(L.length===3**(2*r-n))
    if(r===n-t) {
      for(let i=0;i<n;i++) check(commutes(L,1<<i))
      small++
      continue
    }
    large++
    let bad=0,entangled=false
    for(let C=(S-1)&S;C;C=(C-1)&S) {
      if(C>(S^C)) continue
      if(!commutes(L,C)) entangled=true
      else {
        check(pop(C)===3 && pop(S^C)===3)
        cuts.push([S^C,C]);bad++
      }
    }
    check(entangled)
    if (bad) failed++
    failedCuts+=bad
  }
  if(cert) {
    const [C,D,s]=cert, basis=rows(s), span=new Set()
    check((C&D)===0 && pop(C)===3 && pop(D)===3)
    const L=basis.map(x=>({x,y:z(x)}))
    for(const a of L) check((support(a.x,a.y)&~(C|D))===0)
    check(commutes(L,C) && commutes(L,D))
    for(let m=0;m<27;m++) {
      const v=Array.from({length:n},(_,j)=>basis.reduce((u,b,k)=>
        u+b[j]*(Math.floor(m/3**k)%3),0)%3)
      span.add(v.join(""))
    }
    check(span.size===27)
    check(weight.join(",")==="1,0,0,0,0,252,1176,3672,7794,6788")
  }
  if(cert)FS.push(cuts); return [small,large,failed,failedCuts]
}
for(let j=0;j<4;j++) {
  const v=inspect(graphs[j],witness[j]), e=j<2?12:66
  check(v.join(",")===[126,84,e,e].join(","))
  console.log(j+1,v)
}
for(const G of [rows("0110 1001 1002 0120"),
                   circulant("01001"),circulant("0110011")]) {
  const v=inspect(G)
  check(v[2]===0)
  console.log(G.length,v)
}

function plus(a,b) {
  let c=0
  for(const x of [1,3,9])
    c+=x*((Math.floor(a/x)%3+Math.floor(b/x)%3)%3)
  return c
}
const hist=Array(9).fill(0)
function visit(next,rows,sums) {
  hist[rows.length]++
  if(rows.length===6) {
    let total=rows.reduce(plus,0)
    check(rows.includes(plus(total,total)))
  }
  for(let x=next;x<=26;x++) {
    if(rows.includes(x) || sums.has(plus(x,x))) continue
    const newSums=new Set(sums)
    for(const y of sums) newSums.add(plus(x,y))
    visit(x+1,rows.concat(x),newSums)
  }
}
visit(1,[1,3,9],new Set([0,1,3,4,9,10,12,13]))
check(hist.join(",")==="0,0,0,1,16,75,51,0,0")
console.log(hist)

// Distinguish graphs by the masks of failed cuts, then by local symplectic maps.
function distinguish(G,H,F,J){
 const L=new Set(J.map(([c,d])=>Math.min(c,d)*512+Math.max(c,d)));
 const p=[];
 const hist={};
 let tried=0,kept=0;
 function solve(){
  const A=G, B=p.map(i=>p.map(j=>H[i][j]));
  const M=[];
  for(let i=0;i<9;i++)for(let j=0;j<9;j++){
   const row=Array(36).fill(0);
   row[j]=(3-B[i][j])%3;
   for(let t=0;t<9;t++)row[9+t]=(6-B[i][t]*A[t][j])%3;
   row[18+i]=Number(i===j);
   row[27+i]=A[i][j];
   M.push(row)
  }
  const piv=[],free=[];
  for(let col=0;col<36;col++){
    let i=piv.length;
    while(i<M.length&&!M[i][col])i++;
    if(i===M.length){free.push(col);continue}
    const r=piv.length;
    [M[i],M[r]]=[M[r],M[i]];
    if(M[r][col]===2)M[r]=M[r].map(x=>x*2%3);
    for(let j=0;j<M.length;j++)if(j!==r&&M[j][col]){
      const a=3-M[j][col];
      for(let u=col;u<36;u++)M[j][u]=(M[j][u]+a*M[r][u])%3
    }
    piv.push(col)
  }
  hist[free.length]=(hist[free.length]||0)+1;
  check(free.length<11);
  const X=Array(36).fill(0);
  for(let n=1;n<3**free.length;n++){
    for(let h=0;h<free.length;h++)X[free[h]]=Math.floor(n/3**h)%3;
    for(let h=0;h<piv.length;h++){
      let z=0;for(let t of free)z+=M[h][t]*X[t];
      X[piv[h]]=(3-z%3)%3
    }
    check(!p.every((_,i)=>(X[i]*X[27+i]-X[9+i]*X[18+i]+6)%3===1))
  }
 }
 function visit(bits){
   if(p.length<9){
      for(let j=0;j<9;j++)if(!(bits>>j&1)){
        p.push(j);visit(bits|1<<j);p.pop()
      }
      return
   }
   tried++;
   function map(m){let z=0;for(;m;m&=m-1)z|=1<<p[31-Math.clz32(m&-m)];return z}
   for(let [c,d] of F){
     let a=map(c),b=map(d);
     if(!L.has(Math.min(a,b)*512+Math.max(a,b)))return
   }
   kept++;
   solve()
 }
 visit(0);
 check(tried===362880);
 console.log("tested",tried,"cut preserving",kept,"nullities",JSON.stringify(hist))
}
distinguish(graphs[0],graphs[1],FS[0],FS[1]);
distinguish(graphs[2],graphs[3],FS[2],FS[3]);
