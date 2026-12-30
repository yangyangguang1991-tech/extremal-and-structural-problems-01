'use strict'
// Bit j is encoded as 2^(j-1). All small-integer arithmetic below is exact.
const assert = require('node:assert/strict')
const parity = z => { let s=0; for(;z;z&=z-1)s^=1; return s }
const weight = z => { let s=0; for(;z;z&=z-1)s++; return s }
const e = j => 1<<(j-1)
function endpoint(n,z) {
    const t=n%2 ? (z>>(n-2))&1 : 0
    let g=0
    for(let j=2+t;j<=n-2;j+=2) g^=Number(Boolean(z&e(j)))
    return g
}
// Direct simulation of H^n, the phase, H_n and the CNOT chain.
// Normalise the output amplitudes by dividing by sqrt(2^(n+1)).
function circuit(n,k) {
    const N=1<<n
    const re=new Int32Array(N), im=new Int32Array(N)
    for(let z=0;z<N;z++){
        const f=z ? weight(z)-1+k*(1-endpoint(n,z)):0
        const a=[1,0,-1,0][f%4], b=[0,1,0,-1][f%4]
        for(let l=0;l<2;l++){
            let out=(z&~e(n))|(l*e(n))
            const sign=l&&(z&e(n)) ? -1:1
            for(let j=n;j>1;j--) if(out&e(j))out^=e(j-1)
            re[out]+=sign*a
            im[out]+=sign*b
        }
    }
    for(let j=1;j<=n;j++){
        let X=0,Y=0,Z=0
        for(let z=0;z<N;z++)if(!(z&e(j))){
            const y=z|e(j)
            X+=2*(re[z]*re[y]+im[z]*im[y])
            Y+=2*(re[z]*im[y]-im[z]*re[y])
            Z+=re[z]**2+im[z]**2-re[y]**2-im[y]**2
        }
        const h=4*[1,0,-1,0][k]
        assert(X===h && Z===h && Y===(j<n?h:-h))
    }
}
for(let n=2;n<=14;n++) if(n!==3) for(let k=0;k<4;k++) circuit(n,k)
console.log('Circuit checks passed for n=2,4,...,14 at four phases.')

// Rows are ordered X_1,Y_1,Z_1,... .  f is a flip and h a character, in z.
function masks(n) {
    const rows=[],N=1<<n
    for(let j=1;j<=n;j++){
        const f=j===1?1:j===n?e(n-1):e(j-1)+e(j)
        const h=j===n?f+e(n):f, r=N-e(j)
        rows.push([f,h],[f^e(n),h^r],[e(n),r])
    }
    return rows.map(([f,h])=>({f,h,odd:parity(f&h)}))
}
function count(n) {
    const N=1<<n, M=masks(n)
    const H=new Int8Array(N).fill(-1)
    H[0]=1
    for(let {f,odd} of M){
        assert(H[f]===-1 || H[f]===odd)
        H[f]=odd
    }
    let cnt=0
    function visit(v) {
        if(v<N){
            if(H[v]!==-1) return visit(v+1)
            for(let i=0;i<2;i++){H[v]=i;visit(v+1)}
            H[v]=-1
            return
        }
        for(let {f,h,odd} of M){
            let s=0
            for(let z=0;z<N;z++) if(H[z]&&(odd||!H[z^f])) s+=1-2*parity(h&z)
            if(s!==0)return
        }
        cnt++
    }
    visit(0)
    return cnt
}
const counts=[2,3,4,5].map(count)
assert.deepEqual(counts,[1,0,3,54])
console.log('Normalised binary supports for n=2,3,4,5:',counts)

// Exact row reduction over the field F_101 on the signed Jacobian.
function rank(B) {
    const a=B.map(row=>row.slice())
    let r=0
    for(let j=0;j<a[0].length;j++) {
        let i=r
        while(i<a.length&&a[i][j]===0)i++
        if(i===a.length)continue
        ;[a[r],a[i]]=[a[i],a[r]]
        for(i=r+1;i<a.length;i++){
            const c=a[i][j]
            for(let k=j;k<a[i].length;k++)
                a[i][k]=(a[i][k]*a[r][j]-c*a[r][k])%101
        }
        r++
    }
    return r
}
for(let n=2;n<=6;n++){
    const M=masks(n)
    const mat=M.map(({f,h,odd})=>Array.from({length:(1<<n)-1},(_,j)=>{
        const z=j+1
        return odd ? (f===z?0:1-2*parity(z&h)) : (f===z?-1:0)
    }))
    const dif=mat.slice(1).map(row=>row.map((v,i)=>v-mat[0][i]))
    const ranks=[rank(mat),rank(dif)]
    assert.deepEqual(ranks,n===2?[2,2]:n===3?[7,7]:[3*n,3*n-1])
    console.log('n =',n,'full and difference ranks mod 101:',ranks)
}
