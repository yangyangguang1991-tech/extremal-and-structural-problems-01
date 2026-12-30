'use strict';
const a=require('node:assert/strict');
const gcd=(x,y)=>y?gcd(y,x%y):x;
const key=(q,A)=>q+' / '+[...A].sort((x,y)=>x-y).join(' ');
function predicted(max,both){
  const S=new Set();
  for(let j=3;2**j-1<=max;j++){
    for(const sign of (both?[-1,1]:[-1])){
       const q=2**j+sign;if(q>max)continue;
       for(const t of [0,sign]){
         let X=Array.from({length:j},(_,i)=>2**i);
         X[j-1]+=t;S.add(key(q,X));
       }
    }
  }
  return S;
}
let cycles=0,vertices=0,low=0,combos=new Set();
const bound=4096;
for(let q=7;q<=bound;q+=2){
   const used=new Uint8Array(q);
   for(let x=1;2*x<q;x++)if(!used[x]&&gcd(x,q)===1){
     const row=[];let sum=0,t=x;
     do{
        a.equal(used[t],0);used[t]=1;
        row.push(t);sum+=t;t=Math.min(2*t,q-2*t);
     }while(t!==x);
     vertices+=row.length;cycles++;
     if(sum>q)continue;low++;
     for(let y=1;y<=q-sum;y++)if(gcd(q,y)===1)a.ok(row.includes(Math.min(y,q-y)));
     // Each adjoining class has to cost at least its smallest representative.
     function choices(i,budget,S){
        if(i===row.length){combos.add(key(q,S));return}
        const y=row[i];
        choices(i+1,budget,[...S,y]);
        if(q-2*y<=budget)choices(i+1,budget-(q-2*y),[...S,q-y]);
     }
     choices(0,q-sum,[]);
   }
}
a.deepEqual(combos,predicted(bound,true));
const max=100,M=10n**13n;
let complete=new Set(),visited=0,passed=0,upperOnly=[];
for(let q=7;q<=max;q++){
  const choices=[],weights=[];
  const Q=BigInt(q)**2n;
  for(let x=1;x<q;x++)if(gcd(q,x)===1){
    choices.push(x);weights[x]=[];
  }
  for(const y of choices){
    let inv=1;while(inv*y%q!==1)inv++;
    for(const x of choices)if(x!==y){
       const r0=x*inv%q,r=BigInt(Math.min(r0,q-r0));
       // sin(t)/t >= 1 - t^2/6 + t^4/130 for 0 <= t <= pi/2.
       const den=r*(39n*Q*Q-65n*r*r*Q+30n*r**4n);
       weights[x][y]=Number((M*39n*Q*Q+den-1n)/den);
    }
  }
  const target=Number(M);
  const A=[];
  function walk(i,total){
    if(A.length>=3){
       visited++;let ok=true;
       for(const x of A){
         let s=0;
         for(const y of A)if(x!==y)s+=weights[x][y];
         if(s<target){ok=false;break}
       }
       if(ok){
          passed++;let X=key(q,A);
          if(predicted(max,true).has(X))complete.add(X);else upperOnly.push(X);
       }
    }
    for(let j=i;j<choices.length;j++){
       const y=choices[j];if(total+y>q)break;
       A.push(y);walk(j+1,total+y);A.pop();
    }
  }
  walk(0,0);
}
a.ok([...predicted(max,false)].every(t=>complete.has(t)));
console.log(JSON.stringify({orbitTest:{bound,cycles,vertices,low,lifts:combos.size},
 directTest:{max,visited,passed,binary:[...complete],otherUpperBoundHits:upperOnly}},null,2));
