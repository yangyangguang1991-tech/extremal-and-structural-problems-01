// Standalone verifier. Node.js, no imports from the generator.
'use strict';
const fs=require('node:fs'),path=require('node:path');
const assert=require('node:assert/strict');
const crypto=require('node:crypto');
const data=fs.readFileSync(path.join(__dirname,'185-tree.txt'),'utf8');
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
// Each count is an integer <=16^11=2^44. Additions of these integers are exact.
// Convert to BigInt before forming ANY product in a certificate inequality.
let calls=0;
const dpA=new Float64Array(256),dpB=new Float64Array(256);
const idA=new Uint16Array(256),idB=new Uint16Array(256);
function N(r){
  calls++;
  assert.equal(r.length,8);
  assert.ok(r.every(v=>Number.isInteger(v)&&v>=1&&v<=2048));
  let dp=dpA,next=dpB,active=idA,idx=idB,size=1;
  active[0]=255;dp[255]=1;
  for(let k=10;k>=0;k--){
    let t=0;
    for(let j=0;j<8;j++)t=(t<<1)|(((r[j]-1)>>k)&1);
    let w=0;
    for(let j=0;j<size;j++){
      const m=active[j],value=dp[m],row=moves[m*256+t];
      for(let h=0;h<row.length;h++){
        const a=row[h];
        if(next[a]===0)idx[w++]=a;
        next[a]+=value;
      }
      dp[m]=0;
    }
    let vec=dp;dp=next;next=vec;vec=active;active=idx;idx=vec;size=w;
  }
  let ret=0;
  for(let j=0;j<size;j++){ret+=dp[active[j]];dp[active[j]]=0;}
  assert.ok(Number.isSafeInteger(ret)&&ret>0&&ret<=2**44);
  return BigInt(ret);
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
// Keep the largest required relative power for each comparison type.
const extreme=new Map();
function keep(label,x,y,power){
  assert.ok(x>0n && x<=y);
  const old=extreme.get(label);
  if(!old || x*old.y>y*old.x)extreme.set(label,{x,y,power});
}
const stats={order:0,roots:0,splits:0,rank:0,hybrid:0,maxDepth:0,clamp:0,steps:0,maxSteps:0,
  plane:0,raised:0,purity:0,clique:0,sixUses:0,planePairUses:0,histogram:{}};
const M=1024n;
const labels=[1,2,4,7,8,11,13,14];
const basis=[1,2,4,8];
const op=basis.map(x=>labels.indexOf(x^15));
function groupF(A){
  const [x,y,z]=A;
  return M*M*M+(x-M)*(y-M)*(z-M);
}
// Test by reconstructing the matching from the two discarded labels.
function pairBound(i,j,z,l,n,bmax){
  const cutoff=46n*n,den=25n*bmax;
  const u=BigInt(z),x=l.map(BigInt),rs=new Array(8);
  for(let t=0;t<4;t++)rs[labels.indexOf(basis[t])]=x[t];
  rs[op[i]]=rs[op[j]]=u;
  const discard=op.filter((_,t)=>t!==i&&t!==j);
  const shift=labels[discard[0]]^labels[discard[1]],pairs=[];
  for(let k=0;k<8;k++)if(rs[k]!==undefined){
    const h=labels.indexOf(labels[k]^shift);
    assert.ok(h>=0&&rs[h]!==undefined);
    if(k<h)pairs.push([rs[k],rs[h]]);
  }
  assert.equal(pairs.length,3);
  const right=cutoff**2n*x[0]*x[1]*x[2]*x[3]*M**4n;
  for(let mask=0;mask<4;mask++){
    const A=[],B=[];
    for(let k=0;k<3;k++){
      const b=(mask>>k)&1;
      A.push(pairs[k][b]);B.push(pairs[k][b^1]);
    }
    if(den**2n*u**2n*groupF(A)*groupF(B)<=right){
      keep("six",den**2n*u**2n*groupF(A)*groupF(B),right,2n);
      stats.sixUses++;return;
    }
  }
  // Complementary-pair plane with first coordinate outside.
  assert.ok(i>0&&j>0);
  const [gz,dz]=g(u),[gx,dx]=g(x[i]),[gy,dy]=g(x[j]);
  const k=6-i-j;
  assert.ok(den**4n*(u**3n*gz)**2n*gx*gy<=(cutoff*x[k])**4n*dz**2n*dx*dy*x[i]*x[j]);
  keep("paired planes",den**4n*(u**3n*gz)**2n*gx*gy,(cutoff*x[k])**4n*dz**2n*dx*dy*x[i]*x[j],4n);
  stats.planePairUses++;
}
function maximum(x,y){return x>y?x:y;}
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
    const v=[u[0],u[1],u[2],l[2],u[3],l[3],l[3],l[3]];
    const bmax=u.map(BigInt).reduce((a,b)=>a*b);
    let n=N(v);
    if(p==='R'){
      assert.ok(25n*bmax<=46n*n);
      keep("direct",25n*bmax,46n*n,1n);
      stats.rank++;return;
    }
    assert.ok(l[0]>=1024);
    if(l[0]===1024)stats.clamp++;
    const steps=p.split('/');
    stats.maxSteps=Math.max(stats.maxSteps,steps.length);
    for(const step of steps){
      stats.steps++;
      if(step.startsWith('P')){
        assert.match(step,/^P[0-9]+,[0-9]+,[0-9]+,[0-9]+$/);
        const z=step.slice(1).split(',').map(Number);
        assert.ok(z.some(a=>a>0)&&z.every(a=>Number.isInteger(a)&&a<=2048));
        for(let i=0;i<4;i++)if(z[i]>0){
          stats.raised++;
          if(l[0]===1024)assert.equal(i,0);
          assert.ok(z[i]>v[op[i]]);
          const t=BigInt(z[i]),[gt,dt]=g(t);
          let lhs=(25n*bmax)**4n*t**3n*gt;
          let rhs=(46n*n)**4n*dt;
          for(let j=0;j<4;j++)if(j!==i){
            const r=BigInt(l[j]),[gr,dr]=g(r);
            lhs*=gr;rhs*=r*dr;
          }
          keep("single plane",lhs,rhs,4n);
          v[op[i]]=z[i];
        }
        n=maximum(n,N(v));stats.plane++;
      }else if(step.startsWith('H')){
        assert.match(step,/^H[0-9]+,[0-9]+,[0-9]+,[0-9]+$/);
        const z=step.slice(1).split(',').map(Number);
        assert.ok(l[0]*17>=20*1024&&u[3]*10<=17*1024);
        const bmin=l.map(BigInt).reduce((s,x)=>s*x);
        const V=op.map(j=>BigInt(v[j])).reduce((s,x)=>s*x);
        let least=null;
        for(let i=0;i<4;i++){
          const w=v.slice(),j=op[i];
          assert.ok(Number.isInteger(z[i])&&10*z[i]<=17*1024&&z[i]>w[j]);
          // The AM-GM test is imposed for each candidate relative increment.
          const base=BigInt(w[j]),extra=BigInt(z[i])-base;
          const lhs=(75n*bmax)**2n*(4n*base+extra)**4n*V;
          const rhs=(184n*n)**2n*(4n*base)**4n*bmin;
          keep("overlap",lhs,rhs,2n);
          w[j]=z[i];
          const count=N(w);
          if(least===null||count<least)least=count;
        }
        n=maximum(n,least);stats.purity++;
      }else if(step.startsWith('O')){
        assert.match(step,/^O[0-9]+(,[0-9]+){5}$/);
        const z=step.slice(1).split(',').map(Number),bounds=[];
        let p=0;
        for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
          const h=z[p++];
          assert.ok(h===0||Number.isInteger(h)&&h>=1024&&h<=2048);
          if(h){pairBound(i,j,h,l,n,bmax);bounds.push([i,j,h]);}
        }
        assert.ok(bounds.length>=1);
        let least=null,total=0;
        // pos[i] is the position of the i-th extra rank in sorted order.
        for(let key=0;key<256;key++){
          const pos=[0,1,2,3].map(i=>(key>>(2*i))&3);
          if(new Set(pos).size!==4)continue;
          total++;
          const w=v.slice();
          for(const [i,j,h] of bounds){
            const b=op[pos[i]>pos[j]?i:j];w[b]=Math.max(w[b],h);
          }
          for(let a=0;a<4;a++)for(let b=0;b<4;b++)
            if(pos[a]<pos[b])w[op[b]]=Math.max(w[op[b]],w[op[a]]);
          const count=N(w);
          if(least===null||count<least)least=count;
        }
        assert.equal(total,24);
        n=maximum(n,least);stats.order++;
      }else{
        assert.match(step,/^C[1-9][0-9]?,[1-9][0-9]{3}$/);
        const [subset,z]=step.slice(1).split(',').map(Number);
        const members=[0,1,2,3].filter(i=>subset>>i&1);
        assert.ok(subset<=15&&members.length>=2&&z>=1024&&z<=2048&&members.filter(i=>z>v[op[i]]).length>=2);
        for(const i of members)for(const j of members)if(i<j)pairBound(i,j,z,l,n,bmax);
        let least=null;
        for(const i of members){
          const w=v.slice();
          for(const j of members)if(j!==i)w[op[j]]=Math.max(z,w[op[j]]);
          const count=N(w);
          if(least===null||count<least)least=count;
        }
        n=maximum(n,least);stats.clique++;
        stats.histogram[members.length]=(stats.histogram[members.length]||0)+1;
      }
    }
    assert.ok(46n*n>=25n*bmax);
    keep("combined",25n*bmax,46n*n,1n);
    stats.hybrid++;
  }
  visit([B,B,C,1024],[2*B,2*B,2*C,2048],0);
  assert.equal(pos,tok.length);
}
assert.equal(stats.roots+stats.splits,stats.rank+stats.hybrid);
const result={factor:"46/25",scale:1024,...stats,brute,calls,
  certificateSHA256:crypto.createHash('sha256').update(data).digest('hex')};
assert.equal(stats.order,0);
assert.equal(extreme.size,6);
const scale=10n**15n,old=46n*scale/25n;
const fit=m=>[...extreme.values()].every(({x,y,power})=>old**power*x<=m**power*y);
let lo=0n,hi=old;
while(hi-lo>1n){
    const m=(lo+hi)/2n;if(fit(m))hi=m;else lo=m;
}
assert.ok(fit(hi)&&!fit(hi-1n));
// The analytic branches have to satisfy the same constant.
assert.ok(hi*13n*8n>scale*20n*9n && hi*13n*256n>scale*20n*289n);
console.log(JSON.stringify({numerator:hi.toString(),denominator:scale.toString(),fixedTree:result,tests:Object.fromEntries(extreme)},(k,v)=>typeof v==='bigint'?v.toString():v,2));
