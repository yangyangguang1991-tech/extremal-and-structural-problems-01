'use strict';
// Independent reconstruction by ordered boundary cycles and sorted columns.
const assert=require('node:assert/strict');
const W=Array.from({length:4096},(_,i)=>i.toString(2).split('1').length-1);
const bits=n=>Array.from({length:n},(_,i)=>1<<i);
function small(){
 const complete=[],visited=new Set();
 const mask=L=>L.reduce((s,b)=>s|b,0);
 function remember(A){
    if(visited.has(A.slice().sort((a,b)=>a-b).join(',')))return;
    complete.push(A.slice().sort((a,b)=>W[a]-W[b]));
    const perm=(U,R)=>{
      if(!R.length){
        visited.add(A.map(y=>mask(U.map((b,j)=>y&b?1<<j:0))).sort((a,b)=>a-b).join(','));
        return;
      }
      for(let b of R)perm(U.concat(b),R.filter(x=>x!=b))
    }
    perm([],bits(7))
 }
 // Attach a polygon along the first edge with only one incident polygon.
 // Introduce fresh vertices in order of appearance.
 function visit(A,open,closed,n){
   if(!open.length){
     if(n!=7||closed.length!=5+A.length||A.filter(x=>W[x]>3).length<3)return;
     if(bits(7).some(b=>closed.filter(x=>x&b).length<3))return;
     remember(A);
     return
   }
   if(A.length>=7)return;
   let a=open[0]&-open[0],b=open[0]^a;
   function extend(L,s,E,m){
     const last=L[L.length-1];
     if(L.length>=3){
       let P=E.concat(last|a);
       if(!closed.includes(last|a)&&A.every(x=>W[x&s]<2||(W[x&s]===2&&P.includes(x&s)&&open.includes(x&s)))){
         let B=open.slice(),C=closed.slice();
         for(let e of P){
            if(B.includes(e)){B.splice(B.indexOf(e),1);C.push(e)}
            else B.push(e)
         }
         if(C.length+B.length<=12)visit([...A,s],B,C,m);
       }
     }
     if(L.length>=5)return;
     for(let i=0;i<=m&&i<7;i++){
       let y=1<<i;
       if(s&y||closed.includes(y|last)||A.some(t=>W[t&(s|y)]>2))continue;
       extend(L.concat(y),s|y,E.concat(last|y),Math.max(i+1,m))
     }
   }
   extend([a,b],a|b,[a|b],n)
 }
 visit([7],[3,6,5],[],3);
 return complete
}
const T=small();
console.log('Cycle search:',T.length,T);
function dependent(P,E){
 let L=P.map(p=>E.filter(e=>(p&e)==e));
 return L.some(f=>{
    if(f.length!=3)return false;
    let known=new Set(f);
    for(let j=0;j<L.length;j++)for(let g of L){
       let diff=g.filter(e=>!known.has(e));
       if(diff.length===1||(diff.length===2&&W[diff[0]|diff[1]]===3))g.forEach(e=>known.add(e))
    }
    return known.size===E.length
 })
}
function intersections(A,k){
 const Z=new Set();
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){
    let t=A[i]&A[j];
    if(W[t]>=k)Z.add(t)
 }
 return [...Z]
}
function audit(V,h,A){
 let S=bits(V),B=bits(h),N=V-h,F=(1<<h)-1;
 let inside=intersections(A,2);
 if(dependent(A,inside))return [0,0,0,0,0];
 const all=Array.from({length:(1<<V)-1},(_,i)=>1+i);
 let more=all.filter(x=>W[x]>=h&&W[x]<=V-2&&[0,...B,...inside].includes(x&F));
 const r=[0,0,0,0,0];
 function check(H){
   const deg=S.map(b=>H.filter(x=>x&b));
   if(H.length<7||deg.some(D=>D.length<4)||deg.reduce((n,d)=>n+d.length-4,0)<H.length-5)return;
   let Q=intersections(H,3),E=intersections(Q,2),m=H.length;
   if(E.some(x=>W[x]!=2)||V-E.length+Q.length!==m)return;
   if(S.some((b,i)=>deg[i].reduce((x,y)=>x&y)!==b))return;
   for(let f of H){
      let L=Q.filter(x=>(x&f)===x),D=E.filter(x=>(x&f)===x);
      if(D.length!=L.length+W[f]-2)return;
      if(D.some(e=>L.filter(p=>(p&e)==e).length!=2))return;
      for(let p of L){
         let G=D.filter(e=>(p&e)==e);
         for(let b of S)if((p&b)&&G.filter(e=>e&b).length!==2)return
      }
      if(W[f]===6){
        let t=L.filter(x=>W[x]===3);
        if(t.length!=2||L.length!=5||t[0]&t[1])return
      }
      if(dependent(L,D))return;
   }
   r[0]++;
   // Each intersection on four common facets supplies just one relation.
   let u=new Set(),masks=new Set(),bound=0;
   for(let d of deg)if(d.length>4){
      let pair=d.length===5&&deg.map(a=>a.filter(x=>d.includes(x))).find(x=>x.length===4);
      if(pair)masks.add(pair.join(','));
      else bound+=d.length-4;
      (pair||d).forEach(x=>u.add(x))
   }
   if(u.size<m){r[1]++;return}
   if(bound+masks.size<m-5){r[2]++;return}
   const tri=Q.filter(t=>W[t]==3);
   for(const e of E)for(let a of tri)if(!(e&a))for(let b of S)if((e&b)&&tri.filter(t=>(t&(a|b))==t).length===4){
      let R=S.filter(x=>!(x&(a|b))),M=new Set([R[0]]);
      for(let x of M)for(let y of R)if(E.includes(x|y))M.add(y);
      if(M.size==R.length){r[3]++;return}
   }
   // Look directly for the partition of the graph into three rows.
   function rowtest(cols){
     let rows=[0,1,2].map(i=>cols.reduce((s,k)=>s|k[i],0));
     for(let i=0;i<3;i++)for(let j=0;j<i;j++){
        let d=cols.map(c=>c[i]|c[j]);
        if(E.filter(e=>(e&rows[i])&&(e&rows[j])).length!==4)return false;
        if(!d.every(e=>E.includes(e)))return false;
        for(let a=0;a<4;a++)for(let b=0;b<a;b++)if((a!==3||b!==0)&&!Q.includes(d[a]|d[b]))return false
     }
     return true
   }
   for(let a of tri)for(let b of tri)if(!(a&b)){
     let col=S.filter(x=>a&x),M=col.map(x=>S.filter(y=>(b&y)&&E.includes(x|y)));
     if(M.some(t=>t.length!==1))continue;
     let other=M.flat(),rest=S.filter(x=>!((a|b)&x));
     const choose=(j,D,K)=>{
       if(j===3)return rowtest([col,other,D,K]);
       for(let x of rest)for(let y of rest){
        if(x===y||D.includes(x)||D.includes(y)||K.includes(x)||K.includes(y))continue;
        if([x,y].some(z=>E.some(e=>e===(col[j]|z)||e===(other[j]|z)))&&choose(j+1,D.concat(x),K.concat(y)))return true;
       }
       return false
     };
     if(choose(0,[],[])){r[4]++;return}
   }
   throw Error(JSON.stringify(H))
 }
 function admissible(x,H){
   for(let p of H){
      let t=p&x;
      if(W[t]+2>Math.min(W[p],W[x]))return false;
      for(let y of H)if(p!=y&&W[t&y]>2)return false;
   }
   let together=[...H,x];
   for(let f of together)if(W[f]==6){
      let triangles=0,q=0;
      for(let b of together)if(f!=b){
         let p=f&b;
         if(W[p]==3){if(p&triangles)return false;triangles|=p}
         if(W[p]==4&&++q>3)return false
      }
   }
   return true
 }
 function finish(P,L){
   check(P);
   for(let j=0;j<L.length;j++){
      let B=P.concat(L[j]);
      finish(B,L.slice(j+1).filter(x=>admissible(x,B)))
   }
 }
 // Outside vertices receive sorted masks of adjacent-facet membership.
 let H=A.slice(),a=H.length;
 function assign(i,lo){
    if(i===N){
      let G=[F];
      for(let x of H){
         if(W[x]<h||W[x]>V-2||!admissible(x,G))return;
         G.push(x)
      }
      finish(G,more.filter(x=>admissible(x,G)));return
    }
    let need=0,stop=0;
    for(let j=0;j<a;j++){
       if(W[H[j]]+N-i<h)return;
       if(W[H[j]]+N-i===h)need|=1<<(a-1-j);
       if(W[H[j]]===V-2)stop|=1<<(a-1-j);
    }
    let b=1<<(h+i);
    for(let d=lo;d<(1<<a);d++)if(!(d&stop)&&(d&need)===need){
       for(let j=0;j<a;j++)if(d&(1<<(a-1-j)))H[j]|=b;
       let ok=true;
       for(let j=0;j<a&&ok;j++)if(H[j]&b){
          let last=H[j];
          for(let k=0;k<j&&ok;k++)if(H[k]&b){
             let t=last&H[k];
             for(let p=0;p<k;p++)if(W[H[p]&t]>2){ok=false;break}
          }
       }
       if(ok)assign(i+1,d);
       for(let j=0;j<a;j++)H[j]&=~b;
    }
 }
 assign(0,0);return r
}
for(let n=9;n<=12;n++){
 let sum=audit(n,6,[27,45,54,7,56]);
 if(n>=11)for(let t of T){
   let y=audit(n,7,t);
   sum=sum.map((z,j)=>z+y[j])
 }
 assert.deepEqual(sum,n===12?[348,165,3,144,36]:n===11?[21,21,0,0,0]:[0,0,0,0,0]);
 console.log(n,sum)
}
