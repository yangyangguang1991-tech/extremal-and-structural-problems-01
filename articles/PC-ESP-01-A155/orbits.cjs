'use strict';
// Alternative verification for A155. Node.js 20 or later. No input files.
// Visit multiplicities outward from the maximum of an integer quadratic.
// The remaining slack is computed directly from the three unused budgets.
// No recursive square-root estimate or array of centered counts is used.
function divisor(a,b) {
  while (b !== 0n) [a,b] = [b,a % b];
  return a < 0n ? -a : a;
}
function sweep(boundary) {
  const stat = [0,0,0,0,0,0];
  // All enumerated values of |t| are at most the initial absolute budget.
  // In particular |M_j| <= 1659^j < 2^53 for 1 <= j <= 4.
  // The scale-elimination products below use BigInt from the outset.
  for (let D=1; D <= (boundary ? 64 : 166); ++D) {
    for (let P=4*D+1; P<=829; ++P) {
      if ((8*P < 35*D) !== boundary) continue;
      if (boundary && 8*P*P < 31*P*D+17*D*D) continue;
      if (P>=5*D && (7*D-5)*P > 31*D*D-10*D+5) continue;
      const C=2*(P-D), B=(D-1)*(D-1)+(D+1)*P;
      const a=P>=5*D ? 70*D : 10*P+20*D;
      const b=P>=5*D ? 14*D : P+9*D;
      const f=[0,0,0,0,0,0,0,0,0,0];
      for(let i=8; i>=0; --i) {
        const w=Math.max(0,a-b*((i+1)>>1));
        f[i]=f[i+1]+w*w;
      }
      if (2450*B+140*(b*C-a*P)+f[0] < 0) continue;
      ++stat[0];
      function leaf(u,l,q,r,s) {
        ++stat[1];
        if (Math.abs(l)+u<=P && Math.abs(l)>u) return;
        ++stat[2];
        const t=BigInt(P), x=BigInt(l);
        const variance=t*BigInt(q)-x*x;
        if (variance <= 0n) throw Error("zero variance");
        const g=divisor(variance,divisor(t*t*BigInt(r)-x*x*x,
                           t*t*t*BigInt(s)-x*x*x*x));
        if (g<=t) return;
        ++stat[3];
        const step=P%2 ? 2n*t : t;
        for (let m=1n+step; m<=g; m+=step) {
          if (g%m !== 0n) continue;
          ++stat[4];
          // Even the relaxed divisibility check has no survivors.
          throw Error(JSON.stringify({D,P,u,l,q,r,s,modulus:m.toString()}));
        }
      }
      function visit(i,n,u,z,l,q,r,s) {
        if (!n) return leaf(u,l,q,r,s);
        const j=(i+1)>>1;
        if (u<j*n) return;
        const t=i%2 ? -j : j, h=a-j*b;
        const lim=Math.min(D,n);
        // The slack after assigning v is a concave quadratic with vertex h/70.
        const peak=Math.min(lim,Math.max(0,Math.floor((h+35)/70)));
        const tail=i<9?f[i+1]:0;
        const base=2450*z+140*(b*u-a*n)+tail;
        for (let direction=1;direction>=-1;direction-=2) {
          for (let v=direction>0?peak:peak-1;v>=0 && v<=lim;v+=direction) {
            if (base+140*v*h-4900*v*v<0) break;
            const newZ=z-2*v*v;
            if (newZ<0) continue;
            const y=v*t;
            visit(i+1,n-v,u-j*v,newZ,l+y,q+y*t,r+y*t*t,s+y*t*t*t);
          }
        }
      }
      visit(0,P,C,B,0,0,0,0);
    }
  }
  return stat;
}
const main=sweep(false), boundary=sweep(true);
console.log(JSON.stringify({main,boundary}));
if (String(main)!=="202,18808365,949259,887203,0,0" ||
    String(boundary)!=="22,34385891,1649795,1266307,0,0") throw Error("count mismatch");
