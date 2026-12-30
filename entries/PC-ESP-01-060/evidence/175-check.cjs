'use strict';
// Independent rational upper bounds for a supplied subdivision and its prices.
const fs=require('node:fs'),path=require('node:path'),check=require('node:assert/strict');
const rows=JSON.parse(fs.readFileSync(path.join(__dirname,'175-even.json'),'utf8'));
const gcd=(x,y)=>y?gcd(y,x%y):x;
const D=100000000,S=10n**17n;
const up=(a,b)=>(a+b-1n)/b;
const rat=(a,b)=>up(S*BigInt(a),BigInt(b));
function product(p){
 const prime=new Uint8Array(p+1);prime.fill(1);
 let v=S;
 for(let i=2;i<=p;i++)if(prime[i]){
    if(i>2)v=up(v*BigInt(i),BigInt(i-1));
    for(let n=i*i;n<=p;n+=i)prime[n]=0;
 }
 return v;
}
const first=product(50000);check.ok(first*10n<97n*S);
const params=[[41,20,1000,431],[13,10,431,344],[7,7,344,297],[3,5,297,227],[1,3,227,159]];
check.equal(rows.length,params.length);
function inspect(i){
 const [P,K,F,B]=params[i],{cs}=rows[i];
 const rhos=[],rho=x=>{for(let d=P;d>=2;d--)while(x%d===0)x/=d;return x};
 for(let d=3;rhos.length<K;d+=2)if(rho(d)===d)rhos.push(d);
 const mult=product(P);
 let exact=0n;for(const d of rhos)exact+=up(mult,BigInt(d));
 const next=exact-up(mult,BigInt(rhos.at(-1)))+mult;
 check.ok(100n*next<=S*BigInt(B));
 const smooth=[];
 for(let r=3;r<=1000;r+=2)if(rhos.indexOf(rho(r))!==-1)smooth.push(r);
 let n=0,worst=0n,where=null;
 function group(p,b,d){
    // d/D is a lower bound on |b alpha - h| over this cell.
    // Price p/100, cap F/100. Sum through m=11 (odd) then place
    // residual harmonic mass at 13. Bound each nonnegative part outward.
    const bd=BigInt(b),cost=BigInt(p)*BigInt(d),money=BigInt(100*D);
    if(cost*bd>=money)return 0n;
    let subtotal=0n,remaining=BigInt(F)*S/100n;
    for(let m=1n;m<=13n;m+=2n){
       const gain=money-cost*bd*m*m;
       if(gain<=0n||2n*m*BigInt(d)>BigInt(D))break;
       const allowance=m===13n?remaining:up(S,m);
       subtotal+=up(gain*allowance,bd*money);
       remaining-=S/m;
       check.ok(remaining>=0n);
    }
    return subtotal;
 }
 let L=0;
 for(const cell of cs){
   const [H,p,R]=cell;
   check.ok(cell.length===3&&cell.every(Number.isSafeInteger)&&H>L&&H<=D&&p>=2&&p<=150&&R>=5&&R<=8192);
   let cost=rat(p*(D-L),100*D);
   if(L<5000)cost+=exact;
   else for(const r of smooth){
     if(r*r*p*L>=100*D||2*r*L>D)break;
     cost+=rat(100*D-p*r*r*L,100*D*r);
   }
   // Enumerate reduced centres, adding all that can contribute.
   // Ties or different centres of the same denominator never cause an underestimate.
   for(let b=5;b<=R;b+=2){
      const u=b*L,v=b*H;
      for(let h=Math.max(1,Math.floor(u/D));h<=Math.floor(v/D)+1;h++){
         const d=Math.max(u-h*D,h*D-v,0);
         if(2*d>D||d*b*p>=100*D||gcd(b,h)!==1)continue;
         cost+=group(p,b,d);
      }
   }
   // Sum_{m odd} m^-3 < 1+1/27+1/36 < 1.07.
   cost+=rat(2*(F*p+42800),100*p*(R+1));
   check.ok(100n*cost<95n*S,'cell '+[P,L,H,p,R,cost]);
   if(cost>worst){worst=cost;where=[L,H,p,R]}
   n++;L=H;
 }
 check.ok(L*(K+1)>=D);
 return {P,K,F,B,n,top:L,worst:String(worst),where,next:String(next)};
}
console.log(JSON.stringify({scale:String(S),initial:String(first),stages:params.map((_,i)=>inspect(i))},null,2));
