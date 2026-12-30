'use strict';
// This floating-point search only selects a partition and prices.
const D=960000000,G=31*D/64,third=D/6;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const pp=[5,6,7,8,9,10,12,15,18,20,25,30,35,40,45,50,55,60,70,80,90,100,110,125,140,160,180,200,220,250,280,300,320,360,400,450,500,550,600,650,700,800,900,1000,1100,1200,1300,1400,1600,1800,2000,2400,2700,3000,3500,4000,5000];
function possible(L,H,lo,hi) {
  for(let r=4;r<=256;r++) if(r%3){
    const a=r*L,b=r*H;
    for(let k=Math.ceil((a-hi)/D);k*D<=b+hi;k++){
       if((a-k*D<=hi&&b-k*D>=lo)||(k*D-b<=hi&&k*D-a>=lo))return 1/r;
    }
  }
  return 1/257;
}
function make(mode,K){
 const small=mode==='small',sink=mode==='sink',start=small?D/10000:third;
 const B=small?D:sink?D-(K-1)*third:D-G-(K-2)*third;
 const end=small?third:Math.min(D/2,B),limit=small?D/2:third;
 const F=[0,2,2.40,2.69][K],columns=[1,5,7].slice(0,K),cs=[],vals=[],cost=[],bad=[];
 function evalRange(L,H,R){
   let bonus=0,n=0;
   if(sink)bonus=(K>=2?1/17:0)+(K===3?1/19:0);
   else if(!small)bonus=possible(L,H,G,D/2)+(K===3?possible(L,H,third,D-G-L):0);
   if(small)for(let s of [4,5])for(let r=s;2*r*L<=D;r*=2){
      vals[n]=1/r;cost[n++]=r*L/D
   }
   for(let b=2;b<=R;b++)if(b%3){
     const low=b*L,high=b*H;
     for(let h=Math.max(1,Math.ceil((low-limit)/D));h*D<=high+limit;h++)if(gcd(h,b)===1){
       let d=Math.max(0,low-h*D,h*D-high);
       if(d*b>=200*D||d>B-L)continue;
       for(let s of columns){
         let m=b===2&&s===1?2:s;
         if(!d){vals[n]=2/(m*b);cost[n++]=0;continue}
         for(;m*d<=limit&&m*d<=B-L&&m*m*d*b<200*D;m*=2){
            vals[n]=1/(m*b);cost[n++]=m*d/D
         }
       }
     }
   }
   let best=1e9,price;
   for(let p of pp){
      let lambda=p/1000;
      let c=bonus+lambda*(B-L)/D+2*(F+5/lambda)/Math.max(R+1,D/H-2/lambda);
      for(let j=0;j<n&&c<best;j++)c+=Math.max(0,vals[j]-lambda*cost[j]);
      if(c<best){best=c;price=p}
   }
   return [best,price];
 }
 let peak=[0];
 function visit(L,H){
   if(bad.length>=5)return;
   let R=L<5000000?2048:512,[c,p]=evalRange(L,H,R);
   while(c>.984999&&R<32768&&H-L<=Math.max(64,500000/R*10)){R*=2;[c,p]=evalRange(L,H,R)}
   if(c<.984999){cs.push([H,p,R]);if(c>peak[0])peak=[c,L,H,p,R];return}
   if(H-L<=1){bad.push([L,H,p,R,c]);return}
   const mid=Math.floor((L+H)/2);
   visit(L,mid);visit(mid,H);
 }
 for(let l=start;l<end&&bad.length<5;l+=400000)visit(l,Math.min(l+400000,end));
 console.error({mode,K,peak,cells:cs.length,bad});
 if(bad.length)process.exitCode=1;
 return {mode,K,cs}
}
const all=[make('sink',3),make('sink',2),make('sink',1),make('other',3),make('other',2),make('small',2)];
if(!process.exitCode)console.log(JSON.stringify(all));
