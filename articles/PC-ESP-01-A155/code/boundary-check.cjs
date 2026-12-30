function narrowRange(lo=1,hi=64) {
  const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
  function isqrt(x){
    let r=Math.floor(Math.sqrt(x));
    while((r+1)**2<=x) r++;
    while(r*r>x)r--;
    return r;
  }
  const stat=[0,0,0,0,0,0];
  for(let D=lo;D<=hi;D++) {
    const bound=Math.floor((35*D-1)/8);
    for(let P=4*D+1;P<=bound;P++) {
      if(8*P*P-31*P*D-17*D*D<0)continue;
      const B=(D+1)*P+(D-1)**2, C=2*(P-D);
      const A=P<5*D?10*(P+2*D):70*D, T=P<5*D?P+9*D:14*D;
      let R=2450*B-140*A*P+140*T*C+A*A;
      for(let j=1;j<=4;j++) R+=2*(A-j*T)**2;
      if(R<0)continue;
      stat[0]++;
      const v=[];
      function finalCheck(u,b,m1,m2,m3,m4){
        stat[1]++;
        if(Math.abs(m1)>u&&Math.abs(m1)+u<=P)return;
        stat[2]++;
        const L=P*m2-m1*m1;
        if(L<=0)throw Error("variance");
        let g=gcd(L,P*P*m3-m1**3);
        if(g<P+1)return;
        const a=BigInt(P)**3n*BigInt(m4)-BigInt(m1)**4n;
        g=gcd(g,Number(a%BigInt(g)));
        if(g<P+1)return;
        stat[3]++;
        for(let k=1;k*P+1<=g;k++){
          const p=k*P+1;
          if(g%p!==0||p%2===0)continue;
          stat[4]++;
          let t=(-k*m1%p+p)%p;
          if(2*t>p)t-=p;
          if(Math.abs(t)>k*u)continue;
          stat[5]++;
          const i=t===0?0:2*Math.abs(t)-(t>0?0:1);
          if(k*b>=4*(v[i]||0))throw Error([D,P,k,t,v]);
        }
      }
      function visit(i,s,u,b,r,m1,m2,m3,m4){
        if(b<0||u<0||r<0)return;
        if(s===0){finalCheck(u,b,m1,m2,m3,m4);return}
        const j=Math.ceil(i/2);
        if(j*s>u)return;
        const h=A-j*T, m=Math.max(0,h), x=isqrt(r);
        const low=Math.max(0,Math.ceil((m-x)/70));
        const high=Math.min(D,s,Math.floor((m+x)/70));
        const t=i%2?-j:j;
        for(let n=low;n<=high;n++){
          const rem=r-((70*n-h)**2-(h<0?h*h:0));
          if(rem<0)continue;
          v.push(n);
          visit(i+1,s-n,u-j*n,b-2*n*n,rem,
                m1+t*n,m2+t*t*n,m3+t**3*n,m4+t**4*n);
          v.pop();
        }
      }
      visit(0,P,C,B,R,0,0,0,0);
    }
  }
  return stat;
}
show(narrowRange());

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
