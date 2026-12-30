'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const D=1009008000,Z=1000n*BigInt(D),S=10n**18n;
const ceil=(a,b)=>(a+b-1n)/b,up=(a,b)=>ceil(BigInt(a)*S,BigInt(b));
const file=f=>JSON.parse(fs.readFileSync(path.join(__dirname,f+'.json'),'utf8'));
const gcd=(a,b)=>b?gcd(b,a%b):a;
const isPrime=new Uint8Array(16001);isPrime.fill(1,2);
for(let i=2;i*i<=16000;i++)if(isPrime[i])for(let j=i*i;j<=16000;j+=i)isPrime[j]=0;
function euler(P){let r=S;
 for(let p=2;p<=P;p++)if(isPrime[p]&&p!==3)r=ceil(r*BigInt(p),BigInt(p-1));
 return r;
}
const initial=euler(16000);
assert.ok(ceil(initial*16300n,16000n)<12n*S);
assert.ok(S/4n+up(92,293)+ceil(initial*300n,16000n)<972n*S/1000n);
const least=[];
for(let d=1;least.length<59;d++)if(d%3){
 let t=d;for(let p of [2,5,7])while(t%p===0)t/=p;
 if([1,11,13,17,19].includes(t))least.push(d)
}
assert.equal(least.reduce((a,b)=>a+b,0),4196);
assert.ok(3800*58<=54*4096&&3800*59<=54*4196);
function weights(f,odd=false){
 let w=BigInt(f)*S/100n,seq=[];
 for(let m=1;w>0n;m++)if(m%3&&(!odd||m%2)){
    let x=BigInt(m),c=up(1,x);
    seq.push([x,m>=64||c>w?w:c]);
    if(m>=64)break;
    w-=S/x
 }
 return seq;
}
function header(cell,L){
 assert.ok(Array.isArray(cell)&&cell.length===3&&cell.every(Number.isSafeInteger));
 const [H,p,R]=cell;assert.ok(H>L&&H<=D/2&&p>=3&&p<=3000&&R>=2&&R<=32768);
 return {H,p,R,Pn:BigInt(p),Hn:BigInt(H),Ln:BigInt(L)}
}
// Rebate for the K required larger elements. Compute the top K possible increments.
function rebate(K,L,H,p,R){
 const pn=BigInt(p),lim=up(1,R+1),cap=ceil(pn*BigInt(H)*S,Z);
 if(lim>=cap)return cap*BigInt(K);
 const sorted=Array(K).fill(lim);
 for(let r=K+1;r<=R;r++)if(r%3!==0){
   if(up(1,r)<=sorted[K-1])break;
   const u=r*L,v=r*H;let maxGain=0n;
   for(let k=Math.floor(u/D);k<=Math.floor(v/D);k++){
     const a=u-k*D,b=v-k*D;
     if((r-1)*H>k*D&&(r+K)*L<(k+1)*D&&2*a<D){
       const delta=BigInt(Math.max(0,a-H));
       let profit=up(1,r)-pn*delta*S/Z;
       if(profit>maxGain)maxGain=profit;
     }
     if((r+1)*L<(k+1)*D&&(r-K)*H>k*D&&2*b>D){
       const delta=BigInt(Math.max(0,D-b-H));
       let profit=up(1,r)-pn*delta*S/Z;
       if(profit>maxGain)maxGain=profit;
     }
   }
   if(maxGain>cap)maxGain=cap;
   if(maxGain>sorted[K-1]){
      let i=K-1;
      while(i&&sorted[i-1]<maxGain){sorted[i]=sorted[i-1];i--}
      sorted[i]=maxGain;
   }
 }
 return sorted.reduce((x,y)=>x+y,0n)
}
const expected=[["classes",113,26,1200,670,972,3],["classes",43,13,670,560,972,3],["classes",19,8,560,478,972,3],["classes",13,6,478,430,977],["classes",7,5,430,374,977],["rank",5,5,374,343,977],[[7,13,17,19,22],5,5,374,0,977],[[11,13,14,17,19],5,5,374,0,977],[[7,11,13,17,77],5,5,374,0,977],[[7,11,17,19,49],5,5,374,0,977],["rank",2,4,343,287,977],[[5,7,11,25],2,4,343,0,977],[[5,11,13,14],2,4,343,0,977],[[7,10,11,13],2,4,343,0,977]];
function rank(data,[mode,P,K,f,post,threshold],i){
 const special=Array.isArray(mode),refine=mode==='rank',division=P===5?D/500:D/250;
 const wm=weights(f),E=euler(P),set=[];
 function smooth(k){for(let d=P;d>=2;d--)while(k%d===0)k/=d;return k===1}
 if(special)set.push(...mode);
 else for(let t=2;set.length<K;t++)if(t%3&&Array.from({length:P-1},(_,j)=>j+2).every(d=>t%d))set.push(t);
 const extra=({6:55,7:35,9:65})[i]||0;
 let ordinary=set.reduce((s,d)=>s+ceil(E,BigInt(d)),0n);
 const next=ordinary+E-ceil(E,BigInt(set.at(-1)));
 if(post)assert.ok(100n*next<=BigInt(post)*S);
 if(extra)ordinary+=up(5,4*extra);
 let L=refine?division:0;
 const cut=data.cut;
 assert.ok(Number.isSafeInteger(cut)&&cut>0&&cut<D);
 if(refine)assert.equal(cut,division);
 const ord=[];
 for(let d of set)for(let a=1;3*d*d*a*a*cut<=1000*D;a++)
   if(a%3&&smooth(a))ord.push(d*a);
 if(extra)for(let a=extra;3*a*a*cut<=1000*D;a*=5)ord.push(a);
 ord.sort((a,b)=>a-b);
 let margin=S,max=null;
 for(let cell of data.cs){
   const {H,p,R,Pn,Hn,Ln}=header(cell,L);
   let c=ceil(Pn*(BigInt(D)-Ln)*S,Z);
   if(!special&&2*L*set[0]>D&&L*30>=D){
     c+=rebate(K,L,H,p,R)-BigInt(K)*Pn*Ln*S/Z;
   }
   if(L<cut)c+=ordinary;else for(let r of ord){
      if(2*r*L>D||p*r*r*L>=1000*D)break;
      const n=BigInt(r);
      c+=ceil(S*(Z-Pn*n*n*Ln),Z*n)
   }
   for(let b=K+1;b<=R;b++)if(b%3){
      const u=b*L,v=b*H;
      for(let h=Math.max(1,Math.floor(u/D));h<=Math.floor(v/D)+1;h++){
        let z=Math.max(0,u-h*D,h*D-v);
        if(2*z>D||p*b*z>=1000*D||gcd(h,b)>1)continue;
        const n=BigInt(b),q=BigInt(z),loss=Pn*n*q;
        for(let [m,w] of wm){
           if(2n*m*q>BigInt(D)||loss*m*m>=Z)break;
           c+=ceil(w*(Z-loss*m*m),n*Z)
        }
      }
   }
   const base=BigInt(R+1)*Pn*Hn,alt=BigInt(D)*Pn-2000n*Hn;
   c+=ceil(2n*S*(BigInt(f)*Pn+500000n)*Hn,100n*(base>alt?base:alt));
   let level=H*10000<=D?985:threshold,dm=S*BigInt(level)/1000n-c;
   assert.ok(dm>0n,JSON.stringify({i,L,H,p,R,c:String(c),level}));
   if(dm<margin){margin=dm;max=[L,H,p,R,String(c),level]}
   L=H
 }
 assert.ok(special?L===division:L*(K+1)>=D);
 return {mode,P,K,f,post,cells:data.cs.length,max,margin:String(margin),next:post?String(next):null}
}
function rankAll(){
 const data=file('177-rank');assert.equal(data.length,expected.length);
 return data.map((d,i)=>rank(d,expected[i],i))
}
function err(H){
 const y=BigInt(H);let a=0n,b=S;
 while(a+1n<b){
   const v=(a+b)/2n;
   if(v*v*375n*BigInt(D)>=1444n*y*S*S)b=v;else a=v;
 }
 return b<54n*S/1000n?b:54n*S/1000n;
}
const w=[weights(374),weights(374,true)];
function joint(table,odd){
 let L=1000,highest=0n,where;
 for(let cell of table.cs){
    const {H,p,R,Pn,Hn,Ln}=header(cell,L);
    assert.ok(R>=1024&&p>=5);
    let cost=ceil(S*Pn*(BigInt(D)-Ln),Z)+err(H);
    for(let m=1n;2n*m*Ln<=BigInt(D);m*=5n){
      for(let r=m;2n*r*Ln<=BigInt(D)&&2n*Pn*r*r*Ln<Z;r*=2n){
         if(r>1n)cost+=ceil(S*(Z-2n*Pn*r*r*Ln),2n*r*Z);
      }
    }
    if(!odd)for(let d=5n;3n*Pn*d*d*Ln<4n*Z;d*=5n)
      cost+=ceil(S*(4n*Z-3n*Pn*d*d*Ln),6n*d*Z);
    for(let b=2;b<=R;b++)if(b%3!==0){
      const u=L*b,v=H*b;
      for(let h=Math.max(1,Math.ceil(u/D)-1);h*D<=v+D;h++){
         const z=Math.max(0,u-h*D,h*D-v);
         if(3*p*b*z>=4*1000*D||gcd(h,b)>1)continue;
         const n=BigInt(b),d=BigInt(z),loss=Pn*n*d;
         if(2*z<=D){
            const a=h*D<=u?1n:2n;
            for(let [m,c] of w[0]){
               let pos=a*Z-2n*loss*m*m;
               if(pos<=0n||2n*m*d>BigInt(D))break;
               cost+=ceil(c*pos,2n*Z*n)
            }
         }
         if(b%2&&h%2===odd){
            for(let [m,c] of w[1]){
               let pos=4n*Z-3n*loss*m*m;
               if(pos<=0n||m*d>BigInt(D))break;
               cost+=ceil(c*pos,6n*Z*n)
            }
         }
      }
    }
    // 2*(3.74+25/(8*lambda))/max(R+1,D/H-2/lambda).
    const base=BigInt(R+1)*Pn*Hn,alt=BigInt(D)*Pn-2000n*Hn;
    cost+=ceil(2n*S*(374n*Pn+312500n)*Hn,100n*(base>alt?base:alt));
    // (4/3)*(3.74+2.14/(3*lambda/4))/max(R+1,D/H-8/(3*lambda)).
    const e=3n*BigInt(D)*Pn-8000n*Hn;
    cost+=ceil(4n*S*(1122n*Pn+856000n)*Hn,300n*(3n*base>e?3n*base:e));
    assert.ok(cost<S,JSON.stringify({L,H,p,R,odd,value:String(cost)}));
    if(cost>highest){highest=cost;where=[L,H,p,R]}
    L=H;
 }
 assert.ok(1000*L>=D*28);
 return {odd,cells:table.cs.length,highest:String(highest),where};
}
const ranks=rankAll(),freq=file('177-joint');
assert.equal(freq.length,2);
const pair=freq.map((f,i)=>joint(f,i));
console.log(JSON.stringify({scale:String(S),initial:String(initial),ranks,pair,rankCount:ranks.reduce((n,r)=>n+r.cells,0),pairCount:pair.reduce((n,r)=>n+r.cells,0)},null,2));
