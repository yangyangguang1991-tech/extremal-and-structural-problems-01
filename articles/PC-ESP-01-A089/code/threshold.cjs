"use strict";
const check = (ok, info) => { if (!ok) throw Error(JSON.stringify(info)); };
const C = s => s*(s-1)/2;
const T = (s,k) => k*(k+C(s)+1) + s*(s-2);
const F = (s,k,b) => (s-1)*(k-1-s/2)*b - (k-1)*b*b
                         - (k-s)*(k+C(s)) - C(s);
const ceilDiv = (a,b) => Math.floor((a+b-1)/b);
const rad = (s,e) => ceilDiv(s,2)+e+2+ceilDiv(2*e+1,s-3);
const sum = xs => xs.reduce((x,y) => x+y,0);
const stats = [0,0,0,0,0,0];

function exactB(s,k,b) {
  // Enumerate B in [1,s+b-1].  The point s+b is red.
  const a=s+b, d=k-s, m=s-b, N=T(s,k), B=[];
  const blue=new Uint8Array(a+1);
  function visit(lo) {
    if (B.length<b) {
      for(let j=lo;j<=a-b+B.length;j++) {
        blue[j]=1; B.push(j); visit(j+1); B.pop(); blue[j]=0;
      }
      return;
    }
    stats[4]++;
    const A=[];
    for(let j=1;j<=a;j++) if(!blue[j]) A.push(j);
    const base=sum(A)+(d-1)*A[0], Z=A.map(x=>base+x);
    const W=sum(B)+d*B[0]+sum(Z.slice(0,m));
    check(W<=N,[s,k,b,B,W]);
    for(let i=0;i<s;i++) {
      const y=A[i];
      if(!A.some(x=>x!==A[0] && A.some(z=>blue[x+y-z]===1))) continue;
      const rest=Z.filter(v=>v!==Z[i]);
      const H=e=>sum(B)+(d-1)*B[0]+2*Z[i]+sum(rest.slice(0,m-1-e));
      if(H(0)<=N) { stats[5]++; return; }
      for(let e=1;e<m;e++) {
        const R=rad(s,e);
        const X=Math.min(Z[0]-1,Math.floor((N-H(e))/e));
        if(k*(a+1+R)<=W && W<=k*(X-R)) return;
      }
      break; // first feasible y, never assume a relation without testing it
    }
    throw Error(JSON.stringify([s,k,b,B]));
  }
  visit(1);
}

function inequalities() {
  for(let s=8;s<=500;s++) for(let k=s+1;k<2*s;k++) {
    // The concave quadratic attains its integer maximum at a nearest integer.
    const b0=Math.floor(((s-1)*(2*k-2-s)+2*(k-1))/(4*(k-1)));
    check(1<=b0 && b0<s,[s,k,b0]);
    if(F(s,k,b0)>0) continue;
    stats[0]++;
    const N=T(s,k),d=k-s;
    for(let b=1;b<s;b++) {
      stats[1]++;
      const a=s+b,m=s-b,L=k*(1+b)+C(s),f=F(s,k,b);
      check(f<=0 && f===C(b+1)+d+m*L+C(m)-N,[s,k,b]);
      if((m+1)*L+k*a<=N || f+L+s+b-2<=0) continue;
      let ok=false;
      for(let e=1;e<m && b*(m-e)>=d-1 && b*(m-1)>=d;e++) {
        const R=rad(s,e);
        const X=Math.min(Math.floor((N-k*a)/(m+1)),
                         L-ceilDiv(f+L+s+b-2,e));
        if(N-L-2*a+m+2>=k*(a+1+R) && N<=k*(X-R)) { ok=true; break; }
      }
      if(ok) stats[2]++;
      else { stats[3]++; exactB(s,k,b); }
    }
  }
  check(String(stats)==="100749,33416790,24151,33,6974,6464",stats);
  return stats;
}

function small(s,k) {
  const N=T(s,k), d=k-s, bit=Array.from({length:N+1},(_,i)=>1n<<BigInt(i));
  const mask=(1n<<BigInt(N+1))-2n;
  let nodes=0;
  function sums(X) {
    const a=Array.from({length:s+1},()=>Array(d+1).fill(0n));
    a[0][0]=1n;
    let n=0;
    for(let j=1;j<=N;j++) if(X & bit[j]) {
      n++;
      for(let i=Math.min(n,s);i>0;i--) for(let e=0;e<=d;e++)
        for(let r=0;r<=e;r++)
          a[i][e] |= (a[i-1][e-r] << BigInt((1+r)*j)) & mask;
    }
    return a[s][d];
  }
  function branch(A,B) {
    nodes++;
    for(;;) {
      const a=A|sums(B); if(a&B) return;
      const b=B|sums(a); if(a&b) return;
      if(a===A && b===B) break;
      A=a; B=b;
    }
    let j=1;
    while(j<=N && ((A|B)&bit[j])) j++;
    check(j<=N,[s,k,"complete coloring without conflict"]);
    branch(A|bit[j],B); branch(A,B|bit[j]);
  }
  branch(bit[1],0n);
  return nodes;
}
function smallChecks() {
  let nodes=0;
  for(let s=3;s<=7;s++) {
    const k0=[0,0,0,9,10,11,12,14][s];
    const k=k0;
    check(T(s,k)>=6*s*s-14*s+11*k+1 && 2*k+C(s)+1>=11,[s,k]);
    for(let b=1;b<s;b++) {
      check(T(s,k)>=(s-b+1)*(C(s)+k*(1+b))+k*(s+b),[s,k,b]);
      check(2*k+C(s)+1>=(s-b+1)*(1+b)+s+b,[s,k,b]);
    }
    for(let j=s+(s>=5?1:0);j<k0;j++) nodes+=small(s,j);
  }
  check(nodes===27182,nodes);
  return nodes;
}
console.log(inequalities(),smallChecks());
