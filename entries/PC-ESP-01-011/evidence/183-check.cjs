// Standalone verifier. Node.js, no imports from the generator.
'use strict';
const fs=require('node:fs'),path=require('node:path');
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const data=fs.readFileSync(path.join(__dirname,'183-tree.txt'),'utf8');
const lines=data.trim().split(/\r?\n/);
assert.equal(lines.length,20);
const masks=[];
for(let x=0;x<2;x++)for(let y=0;y<2;y++)
for(let u=0;u<2;u++)for(let v=0;v<2;v++){
  const cols=[x,x^u,x^v,x^u^v,y,y^u,y^v,y^u^v];
  masks.push(parseInt(cols.join(''),2));
}
assert.equal(new Set(masks).size,16);
// m marks those labels still equal to the upper prefix (bound minus one).
// t is the next bit of each upper prefix. Preserve multiplicities.
const moves=[];
for(let m=0;m<256;m++)for(let t=0;t<256;t++){
  const row=[];
  for(const w of masks)if(!(m&w&~t))row.push(m&~(w^t));
  moves.push(row);
}
let calls=0;
function N(r){
  calls++;
  assert.equal(r.length,8);
  assert.ok(r.every(v=>v>=1&&v<=2048&&Number.isInteger(v)));
  let active=[255],dp=Array(256).fill(0n);dp[255]=1n;
  for(let k=10;k>=0;k--){
    let t=0;
    for(const v of r)t=2*t+(((v-1)>>k)&1);
    const next=Array(256).fill(0n),present=[];
    for(const m of active){
      const val=dp[m];
      for(const j of moves[m*256+t]){
        if(next[j]===0n)present.push(j);
        next[j]+=val;
      }
    }
    dp=next;active=present;
  }
  return active.reduce((s,j)=>s+dp[j],0n);
}
assert.equal(N(Array(8).fill(43)),1487389n);
assert.equal(N(Array(8).fill(2048)),1n<<44n);
let brute=0;
for(let a=1;a<=8;a++)for(let b=a;b<=8;b++)
for(let c=b;c<=8;c++)for(let d=c;d<=8;d++){
  let sum=0;
  for(let i=0;i<a;i++)for(let j=0;j<b;j++)
  for(let k=0;k<c;k++)for(let s=0;s<d;s++)
    if((i^j^k)<c&&(i^j^s)<d&&(i^k^s)<d&&(j^k^s)<d)sum++;
  assert.equal(N([a,b,c,c,d,d,d,d]),BigInt(sum));
  brute++;
}
// Evaluate max(37/45, 2/5+(E4+2E6)/5) directly as two rational numbers.
function g(x){
  assert.ok(x>=1024n&&x<=2048n);
  const e4=x*(x**3n+(2048n-x)**3n),d4=2048n*x**3n;
  const e6=x*(x**5n+(2048n-x)**5n),d6=2048n*x**5n;
  const num=2n*d4*d6+e4*d6+2n*d4*e6,den=5n*d4*d6;
  return 45n*num>37n*den?[num,den]:[37n,45n];
}
const stats={roots:0,splits:0,rank:0,plane:0,pair:0,maxDepth:0,clamp:0,steps:0,cuts:0,stepHistogram:{}};
const masksInOrder=[1,2,4,7,8,11,13,14];
const basis=[1,2,4,8];
for(const C of [1024,512,256,128])for(const B of [C,C/2,C/4,C/8,C/16]){
  const tok=lines[stats.roots++].trim().split(/\s+/);
  let pos=0;
  function visit(lo,hi,depth){
    stats.maxDepth=Math.max(stats.maxDepth,depth);
    const l=lo.map((_,i)=>Math.max(...lo.slice(0,i+1)));
    const u=hi.map((_,i)=>Math.min(...hi.slice(i)));
    assert.ok(l.every((x,i)=>x<=u[i]));
    assert.ok(pos<tok.length);
    const p=tok[pos++];
    if(/^[0-3]$/.test(p)){
      stats.splits++;
      const j=Number(p),mid=Math.floor((l[j]+u[j])/2);
      assert.ok(l[j]<mid&&mid<u[j]);
      const left=[...u],right=[...l];left[j]=right[j]=mid;
      visit(l,left,depth+1);visit(right,u,depth+1);return;
    }
    const v=[l[0],l[1],l[2],l[2],l[3],l[3],l[3],l[3]];
    const bmax=u.map(BigInt).reduce((a,b)=>a*b);
    let n=N(v);
    if(p==='R'){
      assert.ok(100n*bmax<=191n*n);
      stats.rank++;return;
    }
    assert.ok(p.startsWith('P'));
    const parts=p.slice(1).split('X');
    assert.ok(parts.length===1||parts.length===2);
    assert.ok(l[0]>=1024);
    const rounds=parts[0]===''?[]:parts[0].split('/');
    assert.ok(rounds.length>0||parts.length===2);
    if(l[0]===1024)stats.clamp++;
    stats.stepHistogram[rounds.length]=(stats.stepHistogram[rounds.length]||0)+1;
    for(const block of rounds){
      stats.steps++;
      const z=block.split(',').map(Number);
      assert.equal(z.length,4);
      assert.ok(z.every(t=>Number.isInteger(t)&&t>=0&&t<=2048));
      assert.ok(z.some(t=>t>0));
      for(let i=0;i<4;i++)if(z[i]>0){
        stats.cuts++;
        if(l[0]===1024)assert.equal(i,0);
        const other=basis.filter(b=>b!==basis[i]);
        const j=masksInOrder.indexOf(other[0]^other[1]^other[2]);
        assert.ok(j>=0&&z[i]>v[j]);
        // Prove gamma(z)*product_{j != i} lambda(l_j) <= (191*n/(100*bmax))^4.
        const x=BigInt(z[i]),[gx,dx]=g(x);
        let left=(100n*bmax)**4n*x**3n*gx;
        let right=(191n*n)**4n*dx;
        for(const m of other){
          const y=BigInt(l[basis.indexOf(m)]),[gy,dy]=g(y);
          left*=gy;right*=y*dy;
        }
        assert.ok(left<=right);
        v[j]=z[i];
      }
      n=N(v);
    }
    if(parts.length===1){
      assert.ok(191n*n>=100n*bmax);
      stats.plane++;return;
    }
    assert.match(parts[1],/^[1-3],[1-3],[1-9][0-9]{3}$/);
    const [i,j,z]=parts[1].split(',').map(Number);
    assert.ok(i<j&&z<=2048);
    const k=6-i-j;
    const x=BigInt(z),[gx,dx]=g(x);
    let lhs=(100n*bmax)**4n*(x**3n*gx)**2n;
    let rhs=(191n*n*BigInt(l[k]))**4n*dx**2n;
    for(const t of [i,j]){
      const y=BigInt(l[t]),[gy,dy]=g(y);
      lhs*=gy;rhs*=dy*y;
      const idx=masksInOrder.indexOf(15^basis[t]);
      const w=v.slice();assert.ok(idx>=0&&w[idx]<z);
      w[idx]=z;
      assert.ok(191n*N(w)>=100n*bmax);
    }
    assert.ok(lhs<=rhs);stats.pair++;
  }
  visit([B,B,C,1024],[2*B,2*B,2*C,2048],0);
  assert.equal(pos,tok.length);
}
assert.equal(stats.roots+stats.splits,stats.rank+stats.plane+stats.pair);
const result={factor:"191/100",scale:1024,...stats,brute,calls,
  certificateSHA256:crypto.createHash('sha256').update(data).digest('hex')};
console.log(JSON.stringify(result,null,2));
