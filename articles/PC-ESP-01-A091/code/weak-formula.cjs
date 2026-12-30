"use strict";
function check(q,msg){if(!q)throw Error(JSON.stringify(msg));}
const C=n=>n*(n-1)/2;
function target(s) {
  if(s<=4)return [0,0,9,24,52][s];
  const t=C(s+1),D=b=>C(b+1)+(s-b)*(t+s*b)+C(s-b);
  return Math.max(D(1)+t-1,D(Math.floor(s/4)));
}
function medium(){
  const counts=[0,0,0];
  for(let s=8;s<=500;s++){
    const t=C(s+1),N=target(s),p=Math.floor((s+1)/2);
    for(let b=2;b<=s;b++){
      const m=s-b,a=s+b+1,L=t+s*b,D=C(b+1)+m*L+C(m),Q=D+L+s-1-N;
      check(D<=N,[s,b]);
      if((m+1)*L+s*a<=N){counts[0]++;continue;}
      if(m>=1&&Q<=0){counts[1]++;continue;}
      counts[2]++;
      check(m>=2&&Q>0,[s,b,Q]);
      const u=Math.max(0,Math.floor((Q-m*m+m-1)/m));
      check((m+u)*m>=Q,[s,b,u]);
      check(N-L-s+1 >= s*(a+1+(m-1)+p+3),[s,b,"left"]);
      check((m-1)*(b*L-C(b+1)-C(m)-s*(u+p+4)) >= (b+2)*(Q-1),[s,b,"right"]);
    }
  }
  return counts;
}
function small(s){
  const N=target(s),bits=Array.from({length:N+1},(_,j)=>1n<<BigInt(j));
  const mask=(1n<<BigInt(N+1))-2n;
  let nodes=0;
  function sums(X){
    const v=Array(s+1).fill(0n);
    v[0]=1n;
    for(let j=1;j<=N;j++)if(X&bits[j]){
      for(let h=s;h>=1;h--)v[h]|=(v[h-1]<<BigInt(j))&mask;
    }
    return v[s];
  }
  function rec(A,B){
    nodes++;
    while(true){
      const a=A|sums(B);if(a&B)return;
      const b=B|sums(a);if(a&b)return;
      if(a===A&&b===B)break;
      A=a; B=b;
    }
    let j=1;while(j<=N&&((A|B)&bits[j]))j++;
    check(j<=N,[s,"unforced coloring"]);
    rec(A|bits[j],B);rec(A,B|bits[j]);
  }
  rec(bits[1],0n);
  return [s,N,nodes];
}
console.log(medium(),[2,3,4,5,6,7].map(small));
