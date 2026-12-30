'use strict';
// Build a subdivision, retaining only integer triples for the separate check.
function build(){

'use strict';
const assert=require('node:assert/strict');
const D=100000000, M=100*D;
const stages=[[41,20,1000,431],[13,10,431,344],[7,7,344,297],[3,5,297,227],[1,3,227,159]];
const gcd=(a,b)=>{while(b!==0){let r=a%b;a=b;b=r}return a};
function up(a,b){
 const v=Math.ceil(a/b);
 if(!Number.isSafeInteger(v*b)||v*b<a||(v-1)*b>=a)throw Error("ceil");
 return v
}
function op(P,M0,F,cap){

 const top=up(D,M0+1),allowed=[],sels=[],pr=[];
 for(let p=3;p<=P;p+=2)if(pr.every(a=>p%a!==0))pr.push(p);
 const rough=x=>{for(const p of pr)while(x%p===0)x/=p;return x};
 for(let i=3;sels.length<M0;i+=2)if(rough(i)===i)sels.push(i);
 const rat=pr.reduce(([a,b],p)=>[a*BigInt(p),b*BigInt(p-1)],[1n,1n]);
 function euler(ds,one){
    let [u,v]=[BigInt(one),1n];
    for(const d of ds){u=u*BigInt(d)+v;v*=BigInt(d)}
    const a=rat[0]*u*BigInt(M),b=rat[1]*v;
    return Number((a+b-1n)/b)
 }
 const all=euler(sels,0),next=euler(sels.slice(0,-1),1);
 assert.ok(next<=cap*D);
 for(let r=3;r<=10001;r+=2)if(sels.includes(rough(r)))allowed.push(r);
 let nodes=0,leaves=0, worst=[0],bad=[],cs=[];
 const terms=[],cost=[];
 function evalRange(L,H,R){
   let k=0;
   const short=L<5000;
   if(!short)for(const r of allowed){
     if(2*r*L>D||r*r*L*2>M)break;
     terms[k]=up(M,r);cost[k++]=r*L;
   }
   for(let b=5;b<=R;b+=2){
     const u=L*b,v=H*b;
     let d=D;
     for(let h=Math.max(1,Math.ceil((u-D/2)/D));h*D<=v+D/2;h++){
       if(gcd(h,b)===1)d=Math.min(d,Math.max(u-h*D,h*D-v,0));
     }
     if(b*d*2>=M||2*d>D)continue;
     for(let m=1;m<=9;m+=2){
       if(2*m*d>D||2*b*d*m*m>=M)break;
       terms[k]=up(M,b*m);cost[k++]=m*d;
     }
     if(22*d<=D&&242*b*d<M){
       terms[k]=up((F-178)*D,b);cost[k++]=Math.floor((F-178)*121*d/100);
     }
   }
   let best=Infinity,bp=0;
   for(let p of [2,3,4,5,6,7,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,55,60,65,70,75,80,90,100,120,150]){
     let s=p*(D-L)+up(2*D*(F*p+44000),p*(R+1))+(short?all:0);
     for(let j=0;j<k&&s<best;j++)s+=Math.max(0,terms[j]-p*cost[j]);
     if(!Number.isSafeInteger(s))throw Error('overflow');
     if(s<best){best=s;bp=p}
   }
   return [best,bp]
 }
 function visit(L,H){
   if(bad.length>40)return;
   nodes++;
   let R=H<=5000?32768:L<200000?4096:2048;
   let [s,p]=evalRange(L,H,R);
   if(s>=(P===1?94:93)*D&&H-L<=400&&R<32768){R=32768;[s,p]=evalRange(L,H,R)}
   if(s<(P===1?94:93)*D){leaves++;if(s>worst[0])worst=[s,L,H,p,R];cs.push([H,p,R]);return}
   if(H-L<=1){bad.push([L,H,s/M,p]);return}
   let mid=(L+H)>>1;
   visit(L,mid);visit(mid,H);
 }
 visit(0,5000);
 for(let L=5000;L<top;L+=50000)visit(L,Math.min(top,L+50000));
 assert.deepEqual(bad,[]);assert.equal(cs.at(-1)[0],top);
 return {P,M0,F,cap,pr,sels,all,next,nodes,leaves,worst,cs};
}
const result=stages.map(row=>op(...row));
return result.map(r=>({cs:r.cs}));
}
const rows=build(),check=require('node:assert/strict');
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
   check.ok(cell.length===3&&cell.every(Number.isSafeInteger)&&H>L&&H<=D&&p>=2&&p<=150&&R>=5&&R<=32768);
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
   check.ok(100n*cost<(P===1?94n:93n)*S,'cell '+[P,L,H,p,R,cost]);
   if(cost>worst){worst=cost;where=[L,H,p,R]}
   n++;L=H;
 }
 check.ok(L*(K+1)>=D);
 return {P,K,F,B,n,top:L,worst:String(worst),where,next:String(next)};
}
console.log(JSON.stringify({scale:String(S),initial:String(first),stages:params.map((_,i)=>inspect(i))},null,2));
