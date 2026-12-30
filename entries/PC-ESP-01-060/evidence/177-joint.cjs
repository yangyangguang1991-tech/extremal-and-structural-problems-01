'use strict';
const D=1009008000,cut=1000,top=Math.ceil(D*28/1000),F=3.74;
const gcd=(a,b)=>{while(b){const r=a%b;a=b;b=r}return a};
const weight=(odd)=>{let f=F,out=[];for(let m=1;f>0;m++)if(m%3&&(!odd||m%2)){
  let c=m>=64?f:Math.min(1/m,f);out.push([m,c]);f-=c}
 return out
};
let wm=[weight(0),weight(1)];
const ordinary=[];
for(let w=1;w<100000;w*=5)for(let j=w;j<100000;j*=2)if(j>1)ordinary.push(j);
const price=[];for(let p=5;p<=600;p+=p<150?3:10)price.push(p);
function gen(odd){
 const labels=[],costs=[],cs=[],bad=[];let worst=[0],count=0;
 function bound(L,H,R){
   let n=0;
   for(let r of ordinary)if(2*r*L<=D&&r*r*L<100*D){labels[n]=.5/r;costs[n++]=r*L/D}
   if(!odd)for(let d=5;d*d*L<300*D;d*=5){labels[n]=2/(3*d);costs[n++]=d*L/(2*D)}
   for(let b=2;b<=R;b++)if(b%3){
     const u=b*L,v=b*H;
     for(let h=Math.max(1,Math.ceil(u/D-1));h<=v/D+1;h++){
        if(gcd(h,b)>1)continue;
        const z=Math.max(0,u-h*D,h*D-v);
        if(z*b>=300*D)continue;
        if(2*z<=D){
          const s=h*D<=u?.5:1;
          for(let [m,c] of wm[0]){
            if(2*m*z>D||z*b*m*m>=200*D)break;
            labels[n]=s*c/b;costs[n++]=c*m*m*z/D;
          }
        }
        if(b%2&&h%2===odd){
          for(let [m,c] of wm[1]){
            if(m*z>D||z*b*m*m>=300*D)break;
            labels[n]=2*c/(3*b);costs[n++]=c*m*m*z/(2*D)
          }
        }
     }
   }
   let min=2,bp=0;
   for(let pp of price){
     let p=pp/1000;
     let s=p*(1-L/D)+2*(F+3.125/p)/Math.max(R+1,D/H-2/p)+4/3*(F+2.14/(.75*p))/Math.max(R+1,D/H-8/(3*p));
     for(let j=0;j<n&&s<min;j++)s+=Math.max(0,labels[j]-p*costs[j]);
     if(s<min){min=s;bp=pp}
   }
   let err=Math.min(.054,3.8*Math.sqrt(4/3*Math.min(H/(5*D),1/4096)));
   return [min+err,bp,min,err]
 }
 function visit(L,H){
   if(bad.length>=4)return;
   count++;
   let R=L<100000?16384:L<2000000?16384:L<5000000?8192:2048;
   if(R<Math.ceil(1.04*D/H)&&L<100000)R=1024;
   let [s,p,v,e]=bound(L,H,R);
   while(s>=.999995&&H-L<=256&&R<32768){R*=2;[s,p,v,e]=bound(L,H,R)}
   if(s<.999995){if(s>worst[0])worst=[s,L,H,p,R];cs.push([H,p,R]);return}
   if(H-L<=1){bad.push([L,H,s,p,R,v,e]);return}
   let m=Math.floor((L+H)/2);visit(L,m);visit(m,H);
 }
 for(let l=cut;l<top&&bad.length<4;l+=100000)visit(l,Math.min(top,l+100000));
 console.error({odd,worst,count,leaves:cs.length,bad});return {odd,cs,bad};
}
let v=[gen(0),gen(1)];if(v.some(x=>x.bad.length))process.exit(2);
console.log(JSON.stringify(v));
