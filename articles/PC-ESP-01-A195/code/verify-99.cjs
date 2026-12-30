// Self-contained finite certificate. Run with Node.js, no extra packages.
'use strict';
function enumerate(q) {
  const n=3*q, N=n-1, e=n*(n-1)/2, all=(1<<n)-1;
  const index=Array.from({length:n},()=>Array(n));
  let t=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)index[i][j]=index[j][i]=t++;
  const blocks=[], lab=[], edge=[], A=[], B=[], C=[];
  const seq=[];
  function generate(mask) {
    if(!mask){
      const values=Array(n),es=[];let a=0,b=0,c=0;
      for(let j=0;j<q;j++){
        const [x,y,z]=seq[j];values[x]=values[y]=values[z]=j;
        for(let f of [index[x][y],index[x][z],index[y][z]]) {
          es.push(f);
          if(f<32)a|=1<<f;else if(f<64)b|=1<<(f-32);else c|=1<<(f-64);
        }
      }
      A.push(a);B.push(b);C.push(c);edge.push(es);lab.push(values);blocks.push(seq.flat().map(x=>String.fromCharCode(65+x)).join(''));return;
    }
    const i=31-Math.clz32(mask&-mask);
    for(let j=i+1;j<n;j++)if(mask&(1<<j))for(let k=j+1;k<n;k++)if(mask&(1<<k)){
      seq.push([i,j,k]);generate(mask^(1<<i)^(1<<j)^(1<<k));seq.pop();
    }
  }
  generate(all);
  const M=A.length;
  const P=new Uint8Array(65536);
  for(let i=1;i<65536;i++)P[i]=P[i>>1]+(i&1);
  function common(i,j){
    const a=A[i]&A[j],b=B[i]&B[j],c=C[i]&C[j];
    return P[a&65535]+P[a>>>16]+P[b&65535]+P[b>>>16]+P[c];
  }
  const permutations=[];
  function order(u){
    if(u.length===q)permutations.push(u);
    else for(let i=0;i<q;i++)if(!u.includes(i))order(u.concat(i));
  }
  order([]);
  function key(i){
    const h=Array.from({length:q},()=>new Int32Array(q));
    for(let j=0;j<n;j++)h[lab[0][j]][lab[i][j]]++;
    let best=Infinity;
    for(const perm of permutations){
      const codes=h.map(v=>perm.reduce((a,b)=>4*a+v[b],0)).sort((a,b)=>a-b);
      const k=codes.reduce((a,b)=>256*a+b,0);if(k<best)best=k;
    }
    return best;
  }
  const reps=new Map();
  for(let i=1;i<M;i++)if(common(0,i)===2||common(0,i)===3){
    const k=key(i);if(!reps.has(k))reps.set(k,i);
  }

  const rows=Array.from({length:N+1},()=>new Int32Array(M));
  const tri=Array.from({length:N+1},()=>new Uint8Array(M));
  const counts=Array.from({length:N+1},()=>new Int32Array(e));
  const chosen=new Int32Array(N),deg=new Int32Array(N),freq=new Int32Array(e);
  let wid=0,hist=[],results=[];
  function visit(l,num,a,b,c){
    hist[l]++;
    if(l===N)throw Error("Feasible! "+Array.from(chosen).map(j=>blocks[j]).join(' '));
    if(num<N-l)return;
    const f=counts[l];f.fill(0);
    const old=rows[l],cur=rows[l+1],u=tri[l],v=tri[l+1];
    for(let i=0;i<num;i++){
      const eg=edge[old[i]];
      for(let j=0;j<n;j++)f[eg[j]]++;
    }
    let low=M+1,pivot=-1;
    for(let j=0;j<e;j++){
      if(freq[j]+f[j]<2)return;
      if(freq[j]===1&&f[j]<low){pivot=j;low=f[j]}
    }
    if(pivot<0)return;
    for(let o=0;o<num;o++){
      const k=old[o];
      if(!(pivot<32?A[k]&(1<<pivot):pivot<64?B[k]&(1<<(pivot-32)):C[k]&(1<<(pivot-64))))continue;
      chosen[l]=k;
      let aa=a,bb=b,cc=c;
      for(let t=0;t<l;t++){
        const j=chosen[t];aa|=A[j]&A[k];bb|=B[j]&B[k];cc|=C[j]&C[k];
        deg[t]+=common(j,k)-1;
      }
      deg[l]=u[o];
      for(const j of edge[k])freq[j]++;
      let m=0;
      loop:for(let p=0;p<num;p++){
        const j=old[p];
        if((A[j]&aa)||(B[j]&bb)||(C[j]&cc))continue;
        const z=common(k,j);
        if(z<1||z>wid||z-1+u[p]>2||z-1+deg[l]>2)continue;
        if(u[p])for(let i=0;i<l;i++)if(deg[i]&&common(chosen[i],j)-1+deg[i]>2)continue loop;
        cur[m]=j;v[m++]=u[p]+z-1;
      }
      visit(l+1,m,aa,bb,cc);
      for(const j of edge[k])freq[j]--;
      for(let t=0;t<l;t++)deg[t]-=common(chosen[t],k)-1;
    }
  }
  for(const j of reps.values()){
    wid=common(0,j);hist=Array(N+1).fill(0);
    chosen[0]=0;chosen[1]=j;deg[0]=deg[1]=wid-1;
    freq.fill(0);
    for(const i of [0,j])for(const x of edge[i])freq[x]++;
    const a=A[0]&A[j],b=B[0]&B[j],c=C[0]&C[j];
    let num=0;
    for(let k=1;k<M;k++){
      if((a&A[k])||(b&B[k])||(c&C[k]))continue;
      const x=common(0,k),y=common(j,k);
      if(x<1||y<1||x>wid||y>wid||x+wid>4||y+wid>4||x+y>4)continue;
      rows[2][num]=k;tri[2][num++]=x+y-2;
    }
    visit(2,num,a,b,c);
    results.push({seed:blocks[j],wid,num,hist});
  }
  console.log({n,M,results:JSON.stringify(results)});
}
enumerate(3);
enumerate(4);
'use strict';
// Verify cyclic starters by counting all unordered pairs, with -1 denoting infinity.
function check(n,partition){
  const P=Array.from({length:n},(_,k)=>partition.map(B=>B.map(v=>v===-1?-1:(v+k)%n)));
  const points=partition.flat().sort((x,y)=>x-y);
  if(points.some((u,i)=>u!==i+n-points.length))throw Error("Base partition");
  const E=P.map(B=>new Set(B.flatMap(T=>T.flatMap((u,i)=>T.slice(i+1).map(v=>[u,v].sort((a,b)=>a-b).join(','))))));
  for(let i=0;i<points.length;i++)for(let j=i+1;j<points.length;j++){
    if(E.filter(S=>S.has([points[i],points[j]].join(','))).length!==2)throw Error("Row pair");
  }
  let hist={};
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    let k=[...E[i]].filter(e=>E[j].has(e)).length;
    if(!k)throw Error("Column pair");
    hist[k]=(hist[k]||0)+1;
  }
  console.log({n,hist,baseIntersections:E.slice(1,1+(n>>1)).map(S=>[...S].filter(e=>E[0].has(e)).length)});
}
check(10,[[0,1,3,5],[2,9],[4,8],[6,7]]);
check(17,[[-1,0,1],[2,12,16],[3,5,11],[4,7,15],[6,13,8],[9,10,14]]);
check(41,[[0,2,-1],[3,4,5],[12,25,22],[29,16,19],[36,40,10],[32,28,17],[37,23,18],[35,8,13],[15,39,33],[7,24,30],[31,38,6],[27,20,11],[1,9,21],[34,26,14]]);
check(47,[[36,31,15],[4,9,25],[17,32,39],[2,34,27],[37,28,24],[3,12,16],[8,45,26],[13,23,42],[6,33,41],[10,30,22],[14,11,0],[40,43,7],[35,5,29],[38,21,44],[-1,1,46],[18,19,20]]);

function gaptest(n,groups){
 const h=(n-1)/2,starts=Array.from({length:h+1},()=>[]);
 for(const b of groups)for(let i=0;i<3;i++)for(let j=0;j<i;j++){
  let u=b[i],v=b[j];
  if(u===-1||v===-1)starts[0].push(u+v+1);
  else{
   const d=(v-u+n)%n;
   starts[Math.min(d,n-d)].push(d<=h?u:v)
  }
 }
 const gaps=starts.map(pair=>{
  if(pair.length!==2)throw Error("Multiplicity");
  const delta=Math.abs(pair[0]-pair[1]);
  return Math.min(delta,n-delta);
 });
 if(!gaps.every(x=>x>0)||new Set(gaps).size!==h)throw Error("Difference coverage");
 console.log({n,gaps});
}
gaptest(41,[[0,2,-1],[3,4,5],[12,25,22],[29,16,19],[36,40,10],[32,28,17],[37,23,18],[35,8,13],[15,39,33],[7,24,30],[31,38,6],[27,20,11],[1,9,21],[34,26,14]]);
gaptest(47,[[36,31,15],[4,9,25],[17,32,39],[2,34,27],[37,28,24],[3,12,16],[8,45,26],[13,23,42],[6,33,41],[10,30,22],[14,11,0],[40,43,7],[35,5,29],[38,21,44],[-1,1,46],[18,19,20]]);

function checkSmall(q,rows){
 const n=rows[0].length;
 if(new Set(rows.flat()).size>q)throw Error("Alphabet");
 const cols=new Set();
 for(let i=0;i<rows.length;i++)for(let j=i+1;j<rows.length;j++){
   const match=[];
   for(let t=0;t<n;t++)if(rows[i][t]===rows[j][t])match.push(t);
   if(match.length>2)throw Error("Distance");
   if(match.length===2)cols.add(match.join(','));
 }
 if(cols.size!==n*(n-1)/2)throw Error("Column coverage");
 console.log({q,n,covered:cols.size});
}
checkSmall(2,Array.from({length:16},(_,x)=>[x&1,(x>>1)&1,(x>>2)&1,x>>3]).filter(w=>w.reduce((a,b)=>a+b)%2===0));
checkSmall(3,Array.from({length:7},(_,x)=>Array.from({length:7},(_,t)=>(x-t+7)**3%7)));

