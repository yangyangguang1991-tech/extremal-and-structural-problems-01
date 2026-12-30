// Untrusted certificate search. Floating point guides choices only.
// 185-check.cjs must validate every leaf, using integer arithmetic.
'use strict';
const fs=require('node:fs'),path=require('node:path');
const P=1024, NUM=46, DEN=25;
const forms=[1,2,4,7,8,11,13,14];
const code=Array.from({length:16},(_,x)=>forms.reduce((m,f,i)=>{
  const z=x&f;return m+(((z^(z>>1)^(z>>2)^(z>>3))&1)<<i);
},0));
const children=Array.from({length:256},(_,high)=>code.filter(w=>(w&high)===w));
const independent=Array.from({length:256},(_,mask)=>{
  let xor=0,size=0;
  for(let i=0;i<8;i++)if(mask>>i&1){xor^=forms[i];size++;}
  return size<4||size===4&&xor!==0;
});
const cache=new Map();
let calls=0;
function count(r){
  const M=Math.max(...r);
  if(M===1)return 1;
  const u=1<<(31-Math.clz32(M-1));
  let high=0,ans=0,active=0;
  for(let i=0;i<8;i++){
    if(r[i]>u)high|=1<<i;
    if(r[i]<2*u)active|=1<<i;
  }
  if(independent[active]){
    let n=(2*u)**4;
    for(let i=0;i<8;i++)if(active>>i&1)n=n/(2*u)*r[i];
    return n;
  }
  const key=String.fromCharCode(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]);
  const old=cache.get(key);
  if(old!==undefined)return old;
  for(const w of children[high]){
    const t=new Array(8);
    for(let i=0;i<8;i++)t[i]=(w>>i)&1?r[i]-u:Math.min(r[i],u);
    ans+=count(t);
  }
  if(cache.size>=270000)cache.clear();
  cache.set(key,ans);return ans;
}
const gamma=[],lambda=[];
for(let x=P;x<=2*P;x++){
  const y=(2*P-x)/x;
  const g=Math.max(37/45, .4+.1*(x/P)*(3+y**3+2*y**5));
  gamma[x]=x**3*g;lambda[x]=g/x;
}
const ix=[7,6,5,3];
const pairs=[[0,1,2,3],[0,2,1,3],[0,3,1,2],[1,2,3,0],[1,3,2,0],[2,3,1,0]];
const tests=[15,14,13,11,7,3,5,9,6,10,12].map(s=>[s,pairs.map(([i,j],p)=>(s>>i&1)&&(s>>j&1)?p:-1).filter(p=>p>=0)]);
function D(a,b,c){return P+(a-P)*(b-P)*(c-P)/(P*P);}
function lowerSix(a,b,c,d,z){
  return z*z*Math.min(D(a,b,c)*D(z,z,d),D(a,b,d)*D(z,z,c),
      D(a,z,c)*D(b,z,d),D(a,z,d)*D(b,z,c));
}
const orders=[];
function order(prefix,free){if(!free.length){orders.push(prefix);return;}for(const j of free)order(prefix.concat(j),free.filter(t=>t!==j));}
order([],[0,1,2,3]);
const stats={ordered:0,roots:0,splits:0,rank:0,hybrid:0,maxDepth:0,maxSteps:0,cliques:0,purity:0,updates:0};
function N(v){calls++;return count(v);}
function leaf(l,u){
  const [a,b,c,d]=l,v=[u[0],u[1],u[2],c,u[3],d,d,d];
  const B=u[0]*u[1]*u[2]*u[3], target=DEN*B;
  let n=N(v);
  if(NUM*n>=target){stats.rank++;return 'R';}
  if(a<P)return null;
  const prod=a*b*c*d;
  const lp=l.map(x=>lambda[x]),trip=[];
  for(let i=0;i<(a===P?1:4);i++){
    let val=1;
    for(let j=0;j<4;j++)if(j!==i)val*=lp[j];
    trip.push(val);
  }
  const steps=[];
  const canH=17*a>=20*P&&10*u[3]<=17*P;
  for(let iter=0;iter<28;iter++){
    const before=n,T=(NUM*before/target)*(1-1e-12),T2=T*T,T4=T2*T2;
    if(T<.56)return null;
    const cut=[0,0,0,0];
    let changed=false;
    for(let i=0;i<trip.length;i++){
      let z=v[ix[i]],hi=2*P;
      if(gamma[z]*trip[i]>=T4)continue;
      while(z<hi){
        const m=(z+hi+1)>>1;
        if(gamma[m]*trip[i]<=T4)z=m;else hi=m-1;
      }
      if(z>v[ix[i]]){v[ix[i]]=z;cut[i]=z;changed=true;}
    }
    if(changed){n=Math.max(n,N(v));steps.push('P'+cut.join(','));}
    if(NUM*n<target&&canH&&n<=before*1.005){
      const f=4*Math.sqrt(4*T/3*Math.sqrt(prod/(v[7]*v[6]*v[5]*v[3])))-3;
      const z=ix.map(j=>Math.min(Math.floor(17*P/10),Math.floor(v[j]*f)));
      if(z.every((val,i)=>val>v[ix[i]])){
        let low=Infinity;
        for(let i=0;i<4;i++){let w=v.slice();w[ix[i]]=z[i];low=Math.min(low,N(w));if(low<=n)break;}
        if(low>n){n=low;steps.push('H'+z.join(','));}
      }
    }
    if(NUM*n<target && !changed && n===before){
      // A clique of compatible pairs leaves at most one small coordinate.
      const Z=[];
      for(const [i,j,k,h] of pairs){
        const A=l[i],B=l[j],C=l[k],D0=l[h];
        let left=Math.max(v[ix[i]],v[ix[j]]),right=2*P;
        const cmp=prod*T2, pp=i===0?Infinity:lp[i]*lp[j], cp=C**4*T4;
        if(lowerSix(A,B,C,D0,left)>=cmp && gamma[left]**2*pp>=cp){Z.push(0);continue;}
        while(left<right){
          const m=(left+right+1)>>1;
          if(lowerSix(A,B,C,D0,m)<=cmp||gamma[m]**2*pp<=cp)left=m;
          else right=m-1;
        }
        Z.push(left>Math.max(v[ix[i]],v[ix[j]])?left:0);
      }
      let best=0,bs=0;
      for(const [s,ids] of tests){
        let z=2*P;
        for(const j of ids)z=Math.min(z,Z[j]);
        if(z===0)continue;
        let low=Infinity;
        for(let i=0;i<4;i++)if(s>>i&1){
          const w=v.slice();
          for(let j=0;j<4;j++)if(i!==j&&(s>>j&1))w[ix[j]]=Math.max(w[ix[j]],z);
          low=Math.min(low,N(w));
          if(low<=n)break;
        }
        if(low>n){n=low;best=z;bs=s;}
        if(NUM*n>=target||n>before*1.001)break;
      }
      if(best)steps.push('C'+bs+','+best);
      if(!best&&!changed&&n===before&&Z.filter(x=>x>0).length>=2&&u[3]-l[3]<=2){
        let low=Infinity;
        for(const perm of orders){
          const w=v.slice();
          let top=0,seen=0;
          for(const j of perm){
            seen|=1<<j;
            top=Math.max(top,w[ix[j]]);
            for(let k=0;k<6;k++)if(seen>>pairs[k][0]&1 && seen>>pairs[k][1]&1)top=Math.max(top,Z[k]);
            w[ix[j]]=top;
          }
          low=Math.min(low,N(w));if(low<=n)break;
        }
        if(low>n){n=low;steps.push('O'+Z.join(','));}
      }
    }
    if(NUM*n>=target){
      stats.hybrid++;stats.maxSteps=Math.max(stats.maxSteps,steps.length);
      for(const st of steps)stats[st[0]==='O'?'ordered':st[0]==='C'?'cliques':st[0]==='H'?'purity':'updates']++;
      return steps.join('/');
    }
    if(n===before&&!changed)return null;
  }
  return null;
}
function walk(l,u,T,depth){
  stats.maxDepth=Math.max(stats.maxDepth,depth);
  for(let i=1;i<4;i++)l[i]=Math.max(l[i],l[i-1]);
  for(let i=2;i>=0;i--)u[i]=Math.min(u[i],u[i+1]);
  if(l.some((x,i)=>x>u[i]))throw Error('empty');
  if(stats.splits>=10000*milestone){console.error(stats.splits+' splits; '+calls+' top counts');milestone++;}
  const result=leaf(l,u);
  if(result!==null){T.push(result);return;}
  let j=-1;
  for(let i=(u[1]<=P?2:0);i<4;i++)if(u[i]-l[i]>1&&(j<0||u[i]*l[j]>u[j]*l[i]))j=i;
  if(j<0)throw Error('unresolved '+JSON.stringify({l,u}));
  const mid=(l[j]+u[j])>>1,ul=u.slice(),lr=l.slice();
  ul[j]=lr[j]=mid;
  stats.splits++;T.push(String(j));
  walk(l.slice(),ul,T,depth+1);walk(lr,u.slice(),T,depth+1);
}
let milestone=1;const lines=[];
for(let C=P;C>=P/8;C/=2)for(let A=C;A>=C/16;A/=2){
  const T=[];stats.roots++;
  walk([A,A,C,P],[2*A,2*A,2*C,2*P],T,0);lines.push(T.join(' '));
}
fs.writeFileSync(path.join(__dirname,'185-tree.txt'),lines.join('\n')+'\n','utf8');
console.log(JSON.stringify(stats));
