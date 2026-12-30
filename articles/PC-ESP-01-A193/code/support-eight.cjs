"use strict"
const seq = n => Array.from({length:n}, (_,i)=>i)
const bytes = seq(256), words = seq(128)
const wt = bytes.map(x=>x.toString(2).split("1").length-1)
const key = a => String.fromCharCode(...a.slice().sort((x,y)=>x-y))
function check(ok) { if (!ok) throw Error("Verification failed") }

// Exact Gram determinants for the five-coordinate lemma.
function det(M) {
  if (!M.length) return 1
  return M[0].reduce((a,x,i)=>a+(i%2 ? -1 : 1)*x*
    det(M.slice(1).map(r=>r.filter((_,j)=>j!==i))),0)
}
let tested = 0
function five(B,lo) {
  if (B.length) {
    check(det(B.map(x=>B.map(y=>wt[x&y])))>0)
    tested++
  }
  for (let x=lo;x<32;x++) if (wt[x]>=2 && B.every(y=>wt[x^y]>=3))
    five(B.concat(x),x+1)
}
five([],1)
console.log("five",tested)

// Seven-site permutations and minimum-distance representatives.
const permutations = []
function permute(P,Q) {
  if (Q.length) {
    for (const x of Q) permute(P.concat(x),Q.filter(y=>y!==x))
  } else {
    permutations.push(Uint8Array.from(words.map(
      x=>P.reduce((a,b,i)=>a+(((x>>i)&1)<<b),0))))
  }
}
permute([],seq(7))
const maps = words.map(t=>permutations.filter(P=>P[t]===(1<<wt[t])-1))
function canonical(C) {
  let d=8, best=null
  for (const i of C) for (const j of C)
    if (i!==j) d=Math.min(d,wt[i^j])
  for (const i of C) for (const j of C) if (wt[i^j]===d) {
    for (const P of maps[i^j]) {
      const v=key(C.map(x=>P[x^i]))
      if (best===null || v<best) best=v
    }
  }
  return Array.from(best,c=>c.charCodeAt(0))
}

// The distance histogram only selects buckets. Isometries are checked explicitly.
function invariant(C) {
  return C.map(x=>C.reduce((a,y)=>a+(x===y?0:32**(wt[x^y]-3)),0))
          .sort((a,b)=>a-b).join(",")
}
function equivalent(C,B) {
  const T=new Set(B)
  for (const x of C) for (const y of C) if (wt[x^y]===wt[B[1]]) {
    for (const P of maps[x^y])
      if (C.every(z=>T.has(P[z^x]))) return true
  }
  return false
}
function extend(F) {
  const bucket=new Map()
  for (const C of F) for (const x of words) if (C.every(y=>wt[x^y]>=3)) {
    const D=C.concat(x), s=invariant(D)
    if (!bucket.has(s)) bucket.set(s,[])
    const list=bucket.get(s)
    if (!list.some(B=>equivalent(D,B))) list.push(canonical(D))
  }
  return Array.from(bucket.values()).flat()
}
function shortened(C) {
  const set=new Set(C)
  for (const x of C) for (const y of C) if (x<y && wt[x^y]===3) {
    const D=x^y
    if (new Set(C.map(z=>z&D)).size===8) continue
    if (!C.some(z=>z!==x && ((z^x)&D)===0 && set.has(z^D))) return false
  }
  return true
}
let F=[[0]], V=[]
for (let n=2;n<=16;n++) {
  F=extend(F)
  if (n>=7) {
    const good=F.filter(shortened)
    console.log(n,F.length,good.length)
    V.push(...good)
  }
}

// Full projection test. D is the difference mask, L the retained sites and P the projected patterns.
function admissible(C) {
  const set=new Set(C)
  for (const x of C) for (const y of C) if (x<y && wt[x^y]<=4) {
    const D=x^y
    for (const L of masks[D]) {
      let alt=false
      const P=new Set()
      for (const z of C) if (((z^x)&(L^D))===0) {
        P.add(z&D)
        if (z!==x && ((z^x)&L)===0 && set.has(z^D)) {
          alt=true
          break
        }
      }
      if (!alt && P.size!==(1<<wt[D])) return false
    }
  }
  return true
}
const masks=bytes.map(D=>bytes.filter(L=>wt[L]===4 && (L&D)===D))
function possible(C) {
  let count=0
  for (const T of bytes) if (wt[T]===5) {
    const rows=new Map()
    for (const x of C) {
      const k=x&~T
      if (!rows.has(k)) rows.set(k,[255,0])
      const m=rows.get(k)
      m[0]&=x
      m[1]|=x
    }
    if (Array.from(rows.values()).some(([i,j])=>(i^j)===T)) count++
  }
  return count
}
const left=V.map(C=>({
  C, forbidden:words.map(x=>C.some(y=>wt[x^y]<2))
}))
let shapes=0, joined=0, passed=0
const totals={},proof={}
for (const B of V) {
  const seen=new Set()
  for (const P of permutations) {
    const D=B.map(x=>P[x])
    if (seen.has(key(D))) continue
    for (const x of D) seen.add(key(D.map(y=>x^y)))
    shapes++
    for (const {C,forbidden} of left) {
      if (C.length>B.length || C.length+B.length>28) continue
      for (const t of words) {
        if (D.some(x=>forbidden[x^t])) continue
        joined++
        const R=C.concat(D.map(x=>(x^t)|128))
        if (!admissible(R)) continue
        passed++
        const d=Math.min(...R.flatMap(x=>R.filter(y=>x!==y).map(y=>wt[x^y])))
        const h=possible(R)
        const full = R.reduce((a,b)=>a|b,0)===255
        if (d===3) {
          check(R.length===16 && R.includes(0))
          const set=new Set(R)
          check(R.every(x=>R.every(y=>set.has(x^y))))
          check(!full || h<=10)
          if(full){
            let cnt=0, dup=0
            for (const T of bytes) if(wt[T]===5){
              const dif=R.filter(x=>x&&(x&T)===x)
              if(set.has(T^255)&&dif.length===1&&wt[dif[0]]<=4)cnt++
              let pair=false
              for(const e of bytes)if(wt[e]===2&&(e&T)===e&&R.every(x=>!(x&e)||(x&e)===e)&&dif.every(x=>!(x&e)))pair=true
              if(pair)dup++
            }
            check(Math.max(cnt,dup)>=3)
            const desc=[h,cnt,dup].join(",")
            proof[desc]=(proof[desc]||0)+1
          }
        }
        const label=[d,R.length,h,full].join(",")
        totals[label]=(totals[label]||0)+1
      }
    }
  }
}
console.log({shapes,joined,passed,totals,proof})
check(tested===426 && shapes===16530 && joined===80406 && passed===321)
check(totals["3,16,7,true"]===88 && totals["3,16,8,true"]===64 && totals["3,16,10,true"]===152)
check(totals["3,16,21,false"]===8 && totals["4,14,0,true"]===1 && totals["4,16,0,true"]===8)

check(proof["10,4,2"]===136 && proof["10,0,4"]===16 && proof["7,3,0"]===88 && proof["8,4,0"]===64)
