'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'176-fifteen.json'),'utf8'));
const S=10n**18n,D=10**9,Z=BigInt(D)*1000n;
const ceil=(a,b)=>(a+b-1n)/b;
const up=(a,b)=>ceil(S*BigInt(a),BigInt(b));
const gcd=(a,b)=>b?gcd(b,a%b):a;
const prime=new Uint8Array(1000001);prime.fill(1,2);
for(let p=2;p*p<prime.length;p++)if(prime[p])for(let m=p*p;m<prime.length;m+=p)prime[m]=0;
function E(P,mod){
 let v=S;
 for(let p=2;p<=P;p++)if(prime[p]&&mod%p)v=ceil(v*BigInt(p),BigInt(p-1));
 return v
}
function boot(P,K,F,B,mod){
 const e=E(P,mod),next=ceil(e*BigInt(P+K),BigInt(P)),cost=S/4n+up(2*(F+20),K+1-8)+ceil(e*BigInt(K),BigInt(P));
 assert.ok(next<=BigInt(B)*S && cost<972n*S/1000n);
 return {P,K,F,B,mod,e:String(e),cost:String(cost),next:String(next)};
}
const start=[[1000000,5000,512,26,1],[16000,300,26,18,1],[10500,225,18,17,1],[16000,300,26,11,15]].map(a=>boot(...a));
const stages=[[43,16,1100,470],[19,7,470,370],[2,4,370,263],[2,3,263,247],[2,3,247,0]];
assert.equal(data.length,stages.length);
function stage(i){
 const [P,K,cap,post]=stages[i],final=post===0,{cs,cut}=data[i];
 const threshold=final?982:972;
 assert.ok(Number.isSafeInteger(cut)&&cut>0&&cut<D);
 if(final)assert.equal(cut,900000);
 const ok=n=>n%3!==0&&n%5!==0;
 function strip(r){for(let d=P;d>=2;d--)while(r%d===0)r/=d;return r}
 const ds=[];for(let a=2;ds.length<K;a++)if(ok(a)&&strip(a)===a)ds.push(a);
 const e=E(P,15);
 const full=ds.reduce((s,d)=>s+ceil(e,BigInt(d)),0n);
 const next=full+e-ceil(e,BigInt(ds.at(-1)));
 if(!final)assert.ok(100n*next<=BigInt(post)*S);
 // For class steps, front-load admissible reciprocal weights, rounding each upward.
 const wm=[];let left=BigInt(cap)*S/100n;
 for(let m=1;left>0n;m++)if(ok(m)){
   const b=BigInt(m),h=ceil(S,b);
   wm.push([b,m>=64||left<h?left:h]);
   if(m>=64)break;
   left-=S/b;
 }
 let L=final?900000:0,worst=0n,where,groups=0;
 for(const cell of cs){
   const [H,p,R]=cell;
   assert.ok(cell.length===3&&cell.every(Number.isSafeInteger)&&L<H&&H<=D&&p>0&&p<=3000&&R>=5&&R<=32768);
   const pn=BigInt(p),ln=BigInt(L),hn=BigInt(H);
   let cost=ceil(S*pn*BigInt(D-L),Z);
   if(!final&&L<cut)cost+=full;
   else {
     assert.ok(L>0);
     for(let r=final?3:2;2*r*L<=D&&p*r*r*L<1000*D;r++){
       if(!ok(r))continue;
       let t=strip(r);
       if(final?!(t===1||t===7||(H>20000000&&t===11)):!ds.includes(t))continue;
       const n=BigInt(r); cost+=ceil(S*(Z-pn*n*n*ln),n*Z);
     }
   }
   for(let b=final?2:K+1;b<=R;b++)if(ok(b)){
     const u=L*b,v=H*b;
     for(let h=Math.max(1,Math.floor(u/D));h<=Math.floor(v/D)+1;h++){
       const z=Math.max(0,u-h*D,h*D-v);
       if(2*z>D||p*b*z>=1000*D||gcd(h,b)!==1)continue;
       groups++;
       const bn=BigInt(b),zz=BigInt(z),loss=pn*bn*zz;
       if(final){
         for(let m of [1n,7n,11n]){
           if(bn*m===2n)m=2n;
           if(z===0){cost+=up(2n,bn*m);continue}
           for(;2n*m*zz<=BigInt(D)&&loss*m*m<Z;m*=2n){
             cost+=ceil(S*(Z-loss*m*m),Z*bn*m);
           }
         }
       }else{
         for(const [m,c] of wm){
            if(2n*m*zz>BigInt(D)||loss*m*m>=Z)break;
            cost+=ceil(c*(Z-loss*m*m),Z*bn);
         }
       }
     }
   }
   // Sum over large reduced denominators and the cost of the budget.
   const base=BigInt(R+1)*pn*hn,alt=BigInt(D)*pn-2000n*hn;
   cost+=ceil(2n*S*(BigInt(cap)*pn+500000n)*hn,100n*(base>alt?base:alt));
   assert.ok(cost*1000n<S*BigInt(threshold),JSON.stringify({i,L,H,p,R,cost:String(cost)}));
   if(cost>worst){worst=cost;where=[L,H,p,R]}
   L=H;
 }
 assert.ok(final?2*L>=D:L*(K+1)>=D);
 return {P,K,cap,post,threshold,cut,cells:cs.length,groups,where,top:String(worst),next:String(next)};
}
const report=stages.map((v,i)=>stage(i));
const small=S/2n+up(2,7)+S/10n+up(2n*(247n+5000n)*9n,100n*(10000n-180n));
assert.ok(small*1000n<982n*S);
assert.ok(S/2n+up(2,7)+up(2,11)<982n*S/1000n);
assert.ok(12*72<=1000);
console.log(JSON.stringify({scale:String(S),start,small:String(small),report,total:report.reduce((a,s)=>a+s.cells,0)},null,2));
