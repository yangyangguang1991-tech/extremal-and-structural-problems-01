"use strict";
// Compute cells by adding neighbors. Sum the triangle to determine the last correction.
function record(n,p,l,r,a,c){
 const w=new Int32Array(n),g=Array.from({length:4},()=>new Int32Array(p));
 const t=[-2*c,c+a,c-a];
 for(let j=0;j<n;j++){
  let k=n-1-j,h=(k+3*n-j)%3,y=[j-k,k,-j];
  w[j]=((l*y[h]+r*y[(h+1)%3]+t[h])%p+p)%p;
 }
 let sum=0;
 for(let size=n;size>0;size--){
  for(let j=0;j<size;j++){
   const x=w[j];
   sum+=x;
   g[+(j===0)+2*(j+1===size)][x]++;
   if(j+1<size){
    let y=x+w[j+1];
    w[j]=y<p?y:y-p;
   }
  }
 }
 const need=n*(n+1)/(2*p);
 const T=sum%p;
 return {T,D(i,u,v){return g[0][i]+g[1][(p+i-u)%p]+g[2][(p+i-v)%p]+g[3][(p+i-T)%p]-need}};
}
for(const p of [5,7,11,13,17,19,23,29,31]){
 let checked=0,solutions=[];
 for(let n=3;n<6*p;n+=3)if((n+1)%p===0){
  for(let index=0;index<=p;index++){
   const l=index===p?0:1,r=index===p?1:index;
   for(let c=0;c<p;c++)for(let a=0;a<p;a++){
    let base=record(n,p,l,r,a,c);
    let nxt=record(n+6*p,p,l,r,a,c);
    if(base.T!==nxt.T)throw Error("sum changes");
    outer:for(let u=0;u<p;u++){
     let v=(base.T-u+p)%p;
     checked++;
     let found=null;
     for(let i=p-1;i>=0;i--){
       let x=base.D(i,u,v),y=nxt.D(i,u,v)-x;
       if(y===0){if(x!==0)continue outer}
       else if(x%y!==0||x*y>0)continue outer;
       else if(found===null)found=-x/y;
       else if(found*y+x!==0)continue outer;
     }
     let factor=1;
     if(r)while((factor*r)%p!==1)factor++;
     solutions.push([n,...[l,r,a,c,u,v].map(x=>x*factor%p),found===null?-1:found]);
    }
   }
  }
 }
 solutions.sort((a,b)=>a.join().localeCompare(b.join()));
 const target=[[5,1500,[[9,0,1,2,4,3,3,-1],[9,1,1,3,4,3,3,-1],[24,0,1,4,1,0,4,-1],[24,1,1,1,1,4,0,-1]]],[7,5488,[[6,1,0,3,0,1,6,-1],[6,1,0,6,0,1,6,-1],[27,1,0,6,0,1,6,-1]]],[11,31944,[]],[13,61516,[]],[17,176868,[]],[19,274360,[]],[23,584016,[]],[29,1463340,[]],[31,1906624,[]]].find(x=>x[0]===p);
 target[2].sort((a,b)=>a.join().localeCompare(b.join()));
 if(checked!==target[1]||JSON.stringify(solutions)!==JSON.stringify(target[2]))throw Error("mismatch at "+p);
 console.log(p,checked,solutions.length);
}
