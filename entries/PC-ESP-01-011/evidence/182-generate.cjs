// Node.js. Generate the twelve trees in 182-tree.txt. No external packages.
'use strict';
const fs=require('node:fs'),path=require('node:path');
const P=512, NUM=63n, DEN=32n;
const forms=[1,2,4,7,8,11,13,14];
const code=Array.from({length:16},(_,x)=>forms.reduce((m,f,i)=>{
  const z=x&f;
  return m+(((z^(z>>1)^(z>>2)^(z>>3))&1)<<i);
},0));
const children=Array.from({length:256},(_,high)=>code.filter(w=>(w&high)===w));
const cache=new Map();
function count(r){
  const key=String.fromCharCode(...r),old=cache.get(key);
  if(old!==undefined)return old;
  const M=Math.max(...r);
  if(M===1)return 1n;
  const u=1<<(31-Math.clz32(M-1));
  let high=0,ans=0n;
  for(let i=0;i<8;i++)if(r[i]>u)high|=1<<i;
  for(const w of children[high]){
    const t=new Array(8);
    for(let i=0;i<8;i++)t[i]=(w>>i)&1?r[i]-u:Math.min(r[i],u);
    ans+=count(t);
  }
  if(cache.size>=850000)cache.clear();
  cache.set(key,ans);
  return ans;
}
// For P<=x<=2P, lambda(x)=H(x)/(4P*x^5), gamma(x)=H(x)/(4P*x).
const H=[],denLambda=[],denGamma=[];
for(let i=P;i<=2*P;i++){
  const x=BigInt(i),s=2n*BigInt(P);
  H[i]=s*x**4n+x**5n+(s-x)**5n;
  denLambda[i]=2n*s*x**5n;denGamma[i]=2n*s*x;
}
const stats={roots:0,splits:0,rank:0,plane:0,maxDepth:0,maxSteps:0};
const ix=[7,6,5,3];
function leaf(l,u){
  const [a,b,c,d]=l,v=[a,b,c,c,d,d,d,d];
  const B=u.reduce((s,x)=>s*BigInt(x),1n);
  const target=DEN*B;
  let T=NUM*count(v);
  if(T>=target){stats.rank++;return 'R';}
  if(a<P)return null;
  const p=[];
  for(let i=0;i<(a===P?1:4);i++){
    let t=target**4n,bottom=1n;
    for(let j=0;j<4;j++)if(j!==i){t*=H[l[j]];bottom*=denLambda[l[j]];}
    p.push([t,bottom]);
  }
  const cuts=[];
  for(let step=1;step<=7;step++){
    let change=false;
    const before=T**4n,newcut=[0,0,0,0];
    for(let i=0;i<p.length;i++){
      const [coef,den]=p[i],rhs=before*den;
      let z=v[ix[i]],hi=2*P;
      while(z<hi){
        const m=(z+hi+1)>>1;
        if(H[m]*coef<=denGamma[m]*rhs)z=m;else hi=m-1;
      }
      if(z>v[ix[i]]){
        newcut[i]=z;v[ix[i]]=z;change=true;
      }
    }
    if(!change)return null;
    cuts.push(newcut.join(','));
    T=NUM*count(v);
    if(T>=target){
      stats.plane++;stats.maxSteps=Math.max(stats.maxSteps,step);
      return 'P'+cuts.join('/');
    }
  }
  return null;
}
function walk(l,u,T,depth){
  stats.maxDepth=Math.max(stats.maxDepth,depth);
  for(let i=1;i<4;i++)l[i]=Math.max(l[i],l[i-1]);
  for(let i=2;i>=0;i--)u[i]=Math.min(u[i],u[i+1]);
  if(l.some((x,i)=>x>u[i]))throw Error('empty');
  const result=leaf(l,u);
  if(result!==null){T.push(result);return;}
  let j=-1;
  for(let i=0;i<4;i++)if(u[i]-l[i]>1&&(j<0||u[i]*l[j]>u[j]*l[i]))j=i;
  if(j<0)throw Error('unresolved '+JSON.stringify({l,u}));
  const mid=(l[j]+u[j])>>1,ul=u.slice(),lr=l.slice();
  ul[j]=lr[j]=mid;
  stats.splits++;T.push(String(j));
  walk(l.slice(),ul,T,depth+1);walk(lr,u.slice(),T,depth+1);
}
const lines=[];
for(let C=P;C>=P/4;C/=2)for(let A=C;A>=C/8;A/=2){
  const T=[];stats.roots++;
  walk([A,A,C,P],[2*A,2*A,2*C,2*P],T,0);lines.push(T.join(' '));
}
fs.writeFileSync(path.join(__dirname,'182-tree.txt'),lines.join('\n')+'\n','utf8');
console.log(JSON.stringify(stats));
