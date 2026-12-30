'use strict';
const a=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const p2=k=>1n<<BigInt(k),p3=k=>3n**BigInt(k);
const M=p2(144);
function length(W){let l=2;while(p2(l-2)<p3(W))l++;return l}
for(let W=1;W<=200;W++){
 const L=length(W),den=64n*p3(W);
 a.ok(p2(L)>p3(W)&&p2(L)<den);
 a.ok(2n*den+3n*p2(L)<64n*p2(L)); // 2^(1-L)+3*tau < 3^(-W)
 a.ok(3n*(2n*den+3n*p2(L))<8n*den);
}
function ratios(B,q){
  const norm=x=>(x%=q,2n*x<q?x:q-x),A=[];
  let x=1n,y=1n;
  for(let i=1;i<=B+1;i++){
    x=x*2n%q;y=y*((q+1n)/2n)%q;
    a.equal(x*y%q,1n);a.ok(norm(x)>1n); // no period even through n
    if(i>B)break;
    for(const [d,r] of [[i,norm(x)],[-i,norm(y)]]){
       let z=r;while(z%2n===0n)z/=2n;while(z%3n===0n)z/=3n;
       A.push({d,r,w:M/r,smooth:z===1n});
    }
  }
  return A.sort((x,y)=>x.r>y.r?-1:x.r<y.r?1:0);
}
let near={cases:0,rows:0,terms:0};
for(let W=1;W<=15;W++){
  let s=2*W+4,q=3n*p2(s)-1n;
  for(const t of [0,1,Math.floor(s/2),s-1]){
    const B=W*s+t,rat=ratios(B,q);
    for(let i=0;i<=B;i++){
       let sum=0n;
       for(const R of rat)if(i+R.d>=0&&i+R.d<=B){sum+=R.w;near.terms++;}
       a.ok((M-sum)*p3(W)<=2n*M);near.rows++;
    }
    near.cases++;
  }
}
function intervalCase(W,withGap){
   const L=length(W),D=64n*p3(W),u=W+8,s=3*u+8;
   const B=u*s,P=3n*p2(s),q=P-1n,cut=B-Math.floor(s/2);
   const X=new Set();
   for(let i=0;i<=B;i++)if(!withGap||i<=cut||i>=cut+L-1)X.add(i);
   const R=ratios(B,q),charge=new Set(),events=new Map();
   let edges=0,terminal=0,total=0,longest=0;
   function event(pos,change){events.set(pos,(events.get(pos)||0)+change)}
   // Scale the multiplicative period [1,P) up by P^(u+2) so all endpoints are integers.
   const scale=P**BigInt(u+2),end=scale*P;
   event(scale,0);event(end,0);
   for(const i of X){
     const kept=new Map();
     let lo=0n,hi=0n;
     for(const e of R){
       const j=i+e.d;if(!X.has(j))continue;
       lo+=e.w;hi+=e.w+1n;
       if(hi*D<M)continue;
       a.ok(lo*D>=M,'ambiguous rounding');
       a.ok(e.smooth,'unexpected prime factor');
       a.ok(!kept.has(e.r));kept.set(e.r,j);
       let z=p2(i)*e.r;while(z>p2(j)&&z%P===0n)z/=P;
       a.equal(z,p2(j));edges++;
     }
     a.ok((M-lo)*D<=M,'row sum');
     let g=1;
     while(g<L&&!kept.has(p2(g)))g++;
     if(g===L){
       for(let j=1;j<=W;j++)a.ok(kept.has(p3(j)));
       terminal++;
     }
     for(let d=0;d<=g-3;d++){
       const y=kept.get(3n*p2(d));a.ok(X.has(y));a.ok(!charge.has(y));charge.add(y);
     }
     total+=g;longest=Math.max(g,longest);
     let start=p2(i)*scale;
     while(start>=end){a.equal(start%P,0n);start/=P}
     let finish=start*p2(g);
     a.ok(finish<end*P);
     event(start,1);
     if(finish<=end)event(finish,-1);
     else{
       event(end,-1);event(scale,1);a.equal(finish%P,0n);event(finish/P,-1);
     }
   }
   const ordered=[...events.keys()].sort((x,y)=>x<y?-1:x>y?1:0);
   let count=0,min=X.size;
   for(const pos of ordered){
      count+=events.get(pos);
      if(pos<end){a.ok(count>=W);min=Math.min(min,count);}
   }
   a.equal(count,0);a.ok(terminal>0);
   a.ok(total<=2*X.size+charge.size&&total<=3*X.size);a.ok(p2(total)>=P**BigInt(W));
   return {W,L,withGap,s,q:q.toString(),points:X.size,edges,terminal,charged:charge.size,intervalLength:total,minimumOverlap:min,intervalCuts:ordered.length-1};
}
const lifts=[];
for(let W=1;W<=8;W++)for(const withGap of [false,true])lifts.push(intervalCase(W,withGap));
const add=(arr,f)=>arr.reduce((s,x)=>s+f(x),0);
const construction=JSON.parse(fs.readFileSync(path.join(__dirname,'172-construct.json'),'utf8'));
a.equal(construction.pointChecks,add(construction.rows,t=>t.points));
for(const t of construction.rows){
   a.ok(t.minNumerator>=77&&t.denominator===72&&t.longest<t.dyadicOrder);
   a.equal(t.cosets*t.subgroup-t.orbits-t.extra,t.points);
   a.equal(t.primes.reduce((x,p)=>x*BigInt(p),1n),BigInt(t.q));
}
console.log(JSON.stringify({constantCases:200,precision:144,near,liftStats:{cases:lifts.length,rows:add(lifts,t=>t.points),edges:add(lifts,t=>t.edges),cuts:add(lifts,t=>t.intervalCuts)},exact:{examples:construction.rows.length,points:construction.pointChecks},lifts},null,2));
