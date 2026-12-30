// Standalone verifier. Node.js, no imports from the generator.
'use strict';
const fs=require('node:fs'),path=require('node:path');
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const data=fs.readFileSync(path.join(__dirname,'181-tree.txt'),'utf8');
const lines=data.trim().split(/\r?\n/);
assert.equal(lines.length,12);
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
  assert.ok(r.every(v=>v>=1&&v<=1024&&Number.isInteger(v)));
  let active=[255],dp=Array(256).fill(0n);dp[255]=1n;
  for(let k=9;k>=0;k--){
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
assert.equal(N(Array(8).fill(1024)),1n<<40n);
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
const stats={roots:0,splits:0,rank:0,hybrid:0,maxDepth:0};
let minA=1024,maxZ=0;
for(const C of [512,256,128])for(const B of [C,C/2,C/4,C/8]){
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
    const n=N(v);
    if(p==='R'){
      assert.ok(5n*bmax<=11n*n);
      stats.rank++;return;
    }
    assert.match(p,/^H[1-9][0-9]{0,2}$/);
    const z=Number(p.slice(1));
    assert.ok(l[0]*17>=20*512&&u[3]<=z&&10*z<=17*512);
    assert.ok((15n*BigInt(z)*BigInt(z))**2n*bmax<=(44n*n)**2n);
    for(const j of [3,5,6,7]){
      const ext=v.slice();ext[j]=z;
      assert.ok(5n*bmax<=11n*N(ext));
    }
    minA=Math.min(minA,l[0]);maxZ=Math.max(maxZ,z);
    stats.hybrid++;
  }
  visit([B,B,C,512],[2*B,2*B,2*C,1024],0);
  assert.equal(pos,tok.length);
}
assert.equal(stats.roots+stats.splits,stats.rank+stats.hybrid);
const result={factor:"11/5",scale:512,...stats,minA,maxZ,brute,calls,
  certificateSHA256:crypto.createHash('sha256').update(data).digest('hex')};
console.log(JSON.stringify(result,null,2));
