'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const lines=fs.readFileSync(path.join(__dirname,'171-roots.jsonl'),'utf8').trim().split('\n');
const M=1e7,lim=72;
const ceil=(a,b)=>{let r=Math.ceil(a/b);assert.ok((r-1)*b<a&&r*b>=a);return r};
const tally=Array(21).fill(0);let count=0,ns=0,largest=0,rounds=[0,0,0];
const inv=new Int32Array(165001);for(let i=1;i<inv.length;i++)inv[i]=ceil(M,i);
for(let line of lines){
 const {q,roots}=JSON.parse(line),C=ceil(3*M,2*q),norm=a=>Math.min(a%q,q-a%q);
 const ban=new Uint8Array(q),score=new Float64Array(q);
 const rank=new Int32Array(q),val=new Int32Array(q);
 const kept=[];
 const H=Math.min(lim,Math.floor((q-1)/2)),tail=inv[H+1]+C;
 const G=(a,b)=>b?G(b,a%b):a;
 const unit=[0];for(let r=2;r<=H;r++)if(G(q,r)===1)unit.push(r);
 function possible(A){
    let k=A.length,l=20-k,def=[],coef=[];
    for(let i=0;i<k;i++){
      let x=A[i];
      if(!rank[x]){
        let b=q,c=x,z=0,u=1;
        while(c){let d=Math.floor(b/c);[b,c]=[c,b-c*d];[z,u]=[u,z-d*u]}
        rank[x]=(q+z)%q;assert.equal(rank[x]*x%q,1);
      }
      let s=M;
      for(let j=0;j<k;j++)if(i!==j)s-=inv[norm(rank[x]*A[j])]+C;
      def[i]=s-l*tail;coef.push(Math.max(0,Math.round(def[i]/1e4)));
    }
    if(!l)return def.every(d=>d<=0);
    for(let t=0;t<3;t++){
       const keys=[];let need=0;
       for(let i=0;i<k;i++){
          let w=coef[i];if(!w)continue;
          need+=w*def[i];let x=A[i];
          for(let j=1;j<unit.length;j++){
            let r=unit[j],y=norm(r*x);if(ban[y])continue;
            let a=inv[r]+C-tail;
            if(a<=0)continue;
            if(!score[y])keys.push(y);
            score[y]+=w*a;
          }
       }
       if(!need){assert.equal(keys.length,0);return true}
       const p=[];let got=0,z=0,m=0;
       for(let y of keys){
          let a=score[y];if(a<=m)continue;
          got+=a;
          if(p.length<l)p.push(y);
          else{got-=m;p[z]=y}
          if(p.length===l){z=0;m=score[p[0]];for(let j=1;j<l;j++)if(score[p[j]]<m){z=j;m=score[p[j]]}}
       }
       for(let y of keys)score[y]=0;
       assert.ok(Number.isSafeInteger(need)&&Number.isSafeInteger(got));
       if(got<need){rounds[t]++;return false}
       for(let i=0;i<k;i++){
          let d=def[i];
          for(let y of p)d-=Math.max(0,inv[norm(rank[A[i]]*y)]+C-tail);
          coef[i]=Math.min(5000,Math.max(0,coef[i]+Math.round(d/(t===0?12500:20000))));
       }
    }
    return true;
 }
 for(const A of roots){
    count++;
    for(let x of A)ban[x]=1;
    if(possible(A)){kept.push(A);tally[A.length]++;largest=Math.max(largest,q)}
    for(let x of A)ban[x]=0;
 }
 if(kept.length){ns++;console.log(JSON.stringify({q,roots:kept}));}
}
console.error(JSON.stringify({count,tally,ns,largest,rounds}));
