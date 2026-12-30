function search(p){
 const mod=x=>(x%p+p)%p,range=n=>Array.from({length:n},(_,i)=>i);
 const results=[],eligible=range(6*p).filter(n=>n>0&&n%3===0&&(n+1)%p===0);
 let tests=0;
 for(const n of eligible)for(let i=0;i<=p;i++){
  const L=i<p?i:1,R=i<p?1:0;
  const exceptional=[2*L-R,L+R,2*R-L].some(s=>mod(s)===0);
  function tables(N){
    let Q=N*(N+1)/(2*p),imp=0;
    const tables=range(4).map(()=>range(6).map(()=>new Int32Array(p)));
    for(let i=0;i<N;i++)for(let j=0;j<N-i;j++){
     let k=N-1-i-j,h=(k-j+3*N)%3,f=[j-k,k-i,i-j],sg=i%2?-1:1;
     const z=mod(sg*(L*f[h]+R*f[(h+1)%3]));
     tables[(j===0?1:0)+(k===0?2:0)][h+3*(i%2)][z]++;
     imp+=z;
    }
    if(mod(imp+R*(1+2*(N%2)))!==0)throw Error("sum");
    return {tables,Q};
  }
  const m0=tables(n),m1=exceptional?tables(n+6*p):null;
  for(let A=0;A<p;A++)for(let C=0;C<p;C++){
   const z=[-2*C,C+A,C-A],total=mod(-R-(2*R+4*C)*(n%2));
   function profile(m){
    const t=m.tables.map(table=>{
      const out=new Int32Array(p);
      for(let h=0;h<6;h++){
        let off=mod((h<3?1:-1)*z[h%3]);
        for(let x=0;x<p;x++)out[(x+off)%p]+=table[h][x];
      }
      return out;
    });
    return (x,u,v)=>t[0][x]-m.Q+t[1][(x+p-u)%p]+t[2][(x+p-v)%p]+t[3][(x+p-total)%p];
   }
   const b=profile(m0),d=exceptional?profile(m1):null;
   outer:for(let U=0;U<p;U++){
    const V=mod(total-U);tests++;
    let q=-1;
    for(let x=0;x<p;x++){
     const val=b(x,U,V),slope=exceptional?d(x,U,V)-val:0;
     if(!slope){if(val)continue outer}
     else if(q<0){
       q=-val/slope;
       if(!Number.isInteger(q)||q<0)continue outer;
     }else if(q*slope+val)continue outer;
    }
    results.push([n,L,R,A,C,U,V,q]);
   }
  }
 }
 return [p,tests,results];
}

const expected=[[5,1500,[[9,0,1,2,4,3,3,-1],[9,1,1,3,4,3,3,-1],[24,0,1,4,1,0,4,-1],[24,1,1,1,1,4,0,-1]]],[7,5488,[[6,1,0,3,0,1,6,-1],[6,1,0,6,0,1,6,-1],[27,1,0,6,0,1,6,-1]]],[11,31944,[]],[13,61516,[]],[17,176868,[]],[19,274360,[]],[23,584016,[]],[29,1463340,[]],[31,1906624,[]]];
let checked=0;
for(const sample of expected){
 const row=search(sample[0]);
 if(JSON.stringify(sample)!==JSON.stringify(row))throw Error("prime mismatch");
 checked+=row[1];
 console.log(row[0],row[1],row[2].length);
 for(const list of row[2])console.log("class",list.join(" "));
}
console.log("tested",checked);