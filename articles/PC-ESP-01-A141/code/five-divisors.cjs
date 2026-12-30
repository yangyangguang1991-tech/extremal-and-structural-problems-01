function oddSearch(n,p,alternate=false) {
 const k=(n-1)/2, N=p-1;
 let g=alternate?p-1:2,z;
 for(;;g+=alternate?-1:1){
   let x=1; z=[];
   for(let i=0;i<N;i++){z.push(x);x=x*g%p;if(x===1)break}
   if(z.length===N)break
 }
 const inv=new Int32Array(p);
 for(let i=1;i<p;i++) for(let j=1;j<p;j++) if(i*j%p===1)inv[i]=j;
 const A=Array.from({length:k+1},()=>new Int32Array(k+2));
 const B=A.map(()=>new Int32Array(k+2));
 A[0][0]=p-1; B[0][1]=1;
 const ids=new Int32Array(k), cap=Array.from({length:n},(_,j)=>Math.floor(j*N/n));
 const count=new Int32Array(p), seen=new Int32Array(p);
 const Q=new Int32Array(k+2), R=new Int32Array(k+2);
 const S=Math.min(k+(alternate?5:3),n-1), hits=[], stats=[0,0,0,0];
 function evalAt(f,x,d){let q=f[d];for(let j=d-1;j>=0;j--)q=(q*x+f[j])%p;return q}
 function divide(f,x,d){
   let q=f[d];for(let j=d-1;j>=0;j--){let t=f[j];f[j]=q;q=(q*x+t)%p}
 }
 function make(f,a,b,y){for(let j=0;j<=k+1;j++)f[j]=(a[j]+y*b[j])%p}
 function check(y,lo){
   stats[2]++;make(Q,A[k],B[k],y);
   let d=k+1;const w=Array.from(ids);
   for(let t=lo;t<N&&d;t++){
     if(t>cap[n-d]) return;
     while(d&&evalAt(Q,z[t],d)===0){w.push(t);divide(Q,z[t],d--)}
   }
   if(!d){stats[3]++;hits.push(w.map(i=>z[i]))}
 }
 function finish(lo){
   stats[0]++;count.fill(0);
   let len=0;
   for(let i=lo;i<=cap[S];i++){
     const x=z[i];let a=0,b=0,da=0,db=0;
     for(let j=k+1;j>=0;j--){
        da=(da*x+a)%p; db=(db*x+b)%p;
        a=(a*x+A[k][j])%p; b=(b*x+B[k][j])%p;
     }
     const y=(p-a)*inv[b]%p;
     if(!y)continue;
     if(!count[y]){if(i>cap[k])continue;seen[len++]=y;stats[1]++}
     count[y]++;
     if((da+y*db)%p===0){
       make(R,A[k],B[k],y);let d=k+1;divide(R,x,d--);
       while(d&&evalAt(R,x,d)===0){count[y]++;divide(R,x,d--)}
     }
   }
   for(let j=0;j<len;j++)if(count[seen[j]]>=S-k+1)check(seen[j],lo)
 }
 function dfs(j,lo){
   if(j===k){finish(lo);return}
   const a=A[j],b=B[j],c=A[j+1],d=B[j+1];
   for(let i=lo;i<=cap[j];i++){
      const x=z[i],v=evalAt(b,x,j+1);
      if(v===0)throw Error('opposite');
      const y=(p-evalAt(a,x,j))*inv[v]%p;
      ids[j]=i;
      for(let q=j+1;q>=0;q--)c[q]=(a[q]+y*b[q])%p;
      divide(c,x,j+1); c[j+1]=0;
      for(let q=0;q<=j+1;q++)d[q]=(b[q]*x+(q?b[q-1]:0))%p;
      d[j+2]=b[j+1];
      dfs(j+1,i)
   }
 }
 dfs(0,0);return {n,p,g,stats,hits}
}

function evenSearch(n,p,range=[0,p],alternate=false){
 const m=n/2,h=(p-1)/2;
 let g=alternate?p-1:2, group;
 for(;;g+=alternate?-1:1){
   let x=1;group=[];
   for(let i=0;i<h;i++){group.push(x);x=x*g*g%p;if(x===1)break}
   if(group.length===h)break
 }
 const z=Int32Array.from([...group,0]),inv=new Int32Array(p), rem=new Int32Array(p*p+p);
 for(let i=0;i<rem.length;i++)rem[i]=i%p;
 for(let a=1;a<p;a++)for(let b=1;b<p;b++)if(a*b%p===1)inv[a]=b;
 const D=Array.from(z,x=>Int32Array.from(z,t=>(t-x+p)%p));
 const L=D.map(r=>Int32Array.from(r,a=>inv[a]));
 const pow=Array.from({length:m+1},()=>new Int32Array(p));
 for(let a=1;a<p;a++){pow[0][a]=1;for(let j=1;j<=m;j++)pow[j][a]=pow[j-1][a]*inv[a]%p}
 const F=Array.from({length:m+1},()=>new Int32Array(h+1));
 const J=F.map(()=>new Int32Array(h+1));F[0].fill(1);
 const chosen=new Int32Array(m),counts=new Int32Array(p),stats=Array(m+1).fill(0),hits=[];
 let repeated=0, tested=0,max=0;
 const cache=new Int32Array(m+1);
 function multiplicity(t){
   repeated++;
   if(alternate){
     const b=cache;b.fill(0);b[0]=1;
     for(let j=0;j<m;j++){
       const d=D[chosen[j]][t];
       for(let i=j+1;i>=0;i--)b[i]=(d*b[i]+(i?b[i-1]:0))%p
     }
     let k=1;while(k<=m&&!b[k])k++;
     if(k<2||k>m)throw Error("derivative");
     return k
   }
   for(let k=2;k<=m;k++){
     let s=0;for(let j=0;j<m;j++)s+=pow[k][D[chosen[j]][t]];
     if(s%p)return k
   }
   throw Error('multiplicity')
 }
 function test(a,zeros){
   chosen[m-1]=a;stats[zeros]++;tested++;
   const f=F[m-1],j=J[m-1],d=D[a],l=L[a];counts.fill(0);
   for(let t=0;t<=h;t++){
     const c=rem[f[t]*d[t]];if(!c)continue;
     const value=counts[c]+(rem[j[t]+l[t]]?1:multiplicity(t));
     counts[c]=value;if(value>max)max=value;
     if(value===m)hits.push([Array.from(chosen,i=>z[i]),c])
   }
 }
 function push(r,i){
   chosen[r]=i;
   const a=F[r],b=J[r],f=F[r+1],j=J[r+1],d=D[i],l=L[i];
   for(let t=0;t<=h;t++){f[t]=rem[a[t]*d[t]];j[t]=b[t]+l[t]}
 }
 function dfs(r,zeros,lo){
   let hi=Math.floor((r-zeros)*h/(m-zeros));
   if(r===m-1){for(let i=lo;i<=hi;i++)test(i,zeros);return}
   for(let i=lo;i<=hi;i++){
     if(zeros===0&&r===1&&(i<range[0]||i>=range[1]))continue;
     push(r,i);dfs(r+1,zeros,i)
   }
 }
 for(let a=range[0]===0?m:0;a>=0;a--){
    for(let j=0;j<a&&j<m-1;j++)push(j,h);
    if(a===m)test(h,m);else dfs(a,a,0)
 }
 return {n,p,g,range,tested,repeated,max,stats,hitCount:hits.length,hits:hits.slice(0,3)}
}

function verify(){
 const assert=(x,s)=>{if(!x)throw Error(s)}
 function prefixes(m,N,end=m-1){
    let row=[1];
    for(let j=1;j<=end;j++){
       let t=0;
       row=Array.from({length:1+Math.floor(j*N/m)},(_,i)=>(t+=row[i]||0));
    }
    return row.reduce((a,b)=>a+b,0);
 }
 const control=oddSearch(9,23).hits
 assert(control.length===1,"positive control 9,23")
 const odd=control[0].slice().sort((a,b)=>a-b)
 const expected=[1,1,1,3,8,11,11,16,17]
 assert(odd.join()==expected.join(),"control orbit")
 for(let d=1;d<=7;d+=2)assert(odd.reduce((s,x)=>s+x**d,0)%23===0,"odd power")
 console.log(JSON.stringify({odd}))
 assert(evenSearch(10,19).hitCount>0,"positive control 10,19");
 for(const alt of [false,true]){
    for(const [n,p] of [[17,71],[19,61],[19,67]]){
       const item=oddSearch(n,p,alt);
       assert(item.stats[0]===prefixes(n,p-1,(n-3)/2),"odd prefixes");
       assert(item.stats[3]===0,"odd counterexample");
       console.log(JSON.stringify(item))
    }
    for(const p of [67,71]){
       const sum=Array(11).fill(0);
       for(let a=0;a<4;a++){
          const item=evenSearch(20,p,[a,a+1],alt);
          assert(item.hitCount===0&&item.max<10,"even counterexample");
          item.stats.forEach((x,i)=>sum[i]+=x);
          console.log(JSON.stringify(item))
       }
       for(let a=0;a<=10;a++)
          assert(sum[a]===prefixes(10-a,(p-1)/2),"even prefixes")
    }
 }
 console.log("OK")
}
verify();
