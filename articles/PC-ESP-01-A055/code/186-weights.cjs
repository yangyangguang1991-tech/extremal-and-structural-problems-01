// Exact audit of the finite formulas in note 186. No external packages.
'use strict';
const assert=require('node:assert/strict');
const pop=x=>x.toString(2).split('1').length-1;
const eight=[0,1,2,3,4,5,6,7];
const list=(n)=>Array.from({length:n},(_,i)=>i);
const prod=a=>a.reduce((s,t)=>s*t,1n);
const sum=a=>a.reduce((s,t)=>s+t,0n);
const pos=x=>x>0n?x:0n;
const count={frames2:0,frames3:0,cases2:0,cases3:0,boundary:0,thresholds:0,patterns:0};
const planes=list(256).filter(m=>pop(m)===4&&eight.reduce((s,i)=>(m>>i&1)?s^i:s,0)===0);
assert.equal(planes.length,14);
for(let k of [2,3])for(const m of list(256).filter(m=>pop(m)===k)){
  for(const lo of list(256).filter(h=>(h&m)===h&&(k===2||h===m||!h))){
    const obs=list(256).map(()=>0);
    for(const p of planes)obs[(p^lo)&m]++;
    for(const v of list(256).filter(j=>(j&m)===j)){
      let expected=k===3?(v===m||!v?1:2):pop(v^lo)===1?4:3;
      assert.equal(obs[v],expected);
    }
    count['frames'+k]++;
  }
}
for(let p=1n;p<=14n;p++){
  for(let a=p;a<=p+28n;a++)for(let b=p;b<=a;b++){
    const U=a*b+p*p,V=(a+b)*p,E=(a-p)*(b-p);
    assert.equal(U-V,E);
    for(let m of [3n,4n]){
      const levels=[p*p,a*p,b*p,a*b],Q=[p*p,a*p,b*p,V-p*p];
      assert.equal(sum(levels.map((x,i)=>pos(x-Q[i]))),E);
      assert.equal(m*(a*b+p*p)+(7n-m)*(a+b)*p,
             14n*p*p+7n*(a+b-2n*p)*p+m*E);
    }
    count.cases2++;
    for(let c=p;c<=b;c++){
      const s=(b-p)*(c-p)*p;
      if(s>p**3n)continue;
      if(s===p**3n)count.boundary++;
      count.cases3++;
      const x=list(8).map(i=>prod([a,b,c].map((k,j)=>(i>>j)&1?k:p)));
      const levels=[0,1,2,4].map(i=>x[i]+x[7^i]);
      const [M,L,H,K]=levels;
      assert(M>=K&&K>=H&&H>=L);
      for(const t of [L,H,K]){
        const h0=p**3n-s, h1=x[1]+(t>H?H-L:t-L),h2=x[2]+pos(t-H),h3=x[4];
        const slope=[h1-h0,h2-h0,h3-h0];
        assert(h0>=0n&&slope.every(v=>v>=0n));
        assert.equal(2n*h0+sum(slope),t);
        const residual=[];
        for(let i=0;i<8;i++){
          const r=h0+sum(slope.filter((v,j)=>i>>j&1));
          residual[i]=pos(x[i]-r);
          if(pop(i)===2)assert.equal(residual[i],pos(x[i]+x[7^i]-t));
          if(pop(i)===1)assert.equal(residual[i],0n);
          count.patterns++;
        }
        assert.equal(residual[0],s);
        assert.equal(residual[7],M-t-s);
        const db=residual[3]+residual[5]+residual[6];
        assert(residual[7]>=db);
        // Pair residuals are bounded together with the triple surplus.
        const upper=s+3n*db+(residual[7]-db);
        const actual=pos(M-t)+2n*(pos(K-t)+pos(H-t)+pos(L-t));
        assert.equal(upper,actual);
        count.thresholds++;
      }
      assert.equal(M+2n*(L+H+K),14n*p**3n+7n*p*p*(a+b+c-3n*p)
             +3n*p*((a-p)*(b-p)+(a-p)*(c-p)+(b-p)*(c-p))+(a-p)*(b-p)*(c-p));
    }
  }
}
console.log(JSON.stringify({planes:planes.length,...count},null,2));
