// Run in Node.js. Outputs one preorder proof per normalized root.
// The cross-checker does not use this code or any choice heuristics.
'use strict';
const fs=require('node:fs'), path=require('node:path');
const P=512;
const forms=[1,2,4,7,8,11,13,14];
const code=Array.from({length:16},(_,x)=>forms.map(f=>{
  const z=x&f; return (z^(z>>1)^(z>>2)^(z>>3))&1;
}).reduce((v,b,i)=>v+(b<<i),0));
const memo=new Map();
function count(r){
  const M=Math.max(...r);
  if(M===1)return 1n;
  const key=r.join(',');
  if(memo.has(key))return memo.get(key);
  let u=1;
  while(2*u<M)u*=2;
  let high=0,ans=0n;
  for(let i=0;i<8;i++)if(r[i]>u)high|=(1<<i);
  for(const w of code)if((w&high)===w){
    const next=r.map((v,j)=>(w>>j)&1?v-u:Math.min(v,u));
    ans+=count(next);
  }
  memo.set(key,ans);
  return ans;
}
const stats={roots:0,splits:0,rank:0,hybrid:0,maxDepth:0};
const product=a=>a.reduce((p,x)=>p*BigInt(x),1n);
function walk(l,u,T,depth){
  stats.maxDepth=Math.max(stats.maxDepth,depth);
  for(let i=1;i<4;i++)l[i]=Math.max(l[i],l[i-1]);
  for(let i=2;i>=0;i--)u[i]=Math.min(u[i],u[i+1]);
  if(l.some((x,i)=>x>u[i]))throw Error('empty');
  const [a,b,c,d]=l, v=[a,b,c,c,d,d,d,d];
  const B=product(u),n=count(v);
  if(11n*n>=5n*B){stats.rank++;T.push('R');return;}
  if(17*a>=20*P && 10*u[3]<=17*P){
    // Largest common cutoff satisfying (15 z^2)^2 B <= (44 n)^2.
    let low=0,high=Math.floor(17*P/10)+1;
    while(high-low>1){
      const z=(low+high)>>1;
      if(225n*BigInt(z)**4n*B<=(44n*n)**2n)low=z;else high=z;
    }
    if(low>=u[3]&&[3,5,6,7].every(i=>{
      const w=v.slice();w[i]=low;return 11n*count(w)>=5n*B;
    })){
      stats.hybrid++;T.push('H'+low);return;
    }
  }
  let j=-1;
  for(let i=0;i<4;i++)if(u[i]-l[i]>1&&(j<0||u[i]*l[j]>u[j]*l[i]))j=i;
  if(j<0)throw Error('unresolved '+[l,u]);
  const m=(l[j]+u[j])>>1,ul=u.slice(),lr=l.slice();
  ul[j]=lr[j]=m;
  stats.splits++;T.push(String(j));
  walk(l.slice(),ul,T,depth+1);walk(lr,u.slice(),T,depth+1);
}
const cert=[];
for(let C=P;C>=P/4;C/=2)for(let B=C;B>=C/8;B/=2){
  const T=[];stats.roots++;
  walk([B,B,C,P],[2*B,2*B,2*C,2*P],T,0);
  cert.push(T.join(' '));
}
fs.writeFileSync(path.join(__dirname,'181-tree.txt'),cert.join('\n')+'\n','utf8');
console.log(JSON.stringify({...stats,cache:memo.size}));
