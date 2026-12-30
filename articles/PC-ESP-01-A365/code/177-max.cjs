'use strict';
// Generates subdivisions only. All upper bounds are checked separately with integers.
const D=1009008000;
const primes=[],gcd=(a,b)=>{while(b){const r=a%b;a=b;b=r}return a};
for(let p=2;p<5000;p++)if(primes.every(d=>p%d))primes.push(p);
function stage(mode,P,K,cap,parameter,threshold,mod=3){
 const F=cap/100,pr=primes.filter(x=>x<=P&&gcd(x,mod)===1),ok=x=>gcd(x,mod)===1;
 const rho=x=>{for(let p of pr)while(x%p===0)x/=p;return x};
 let ds=[];
 for(let i=2;ds.length<K;i++)if(ok(i)&&rho(i)===i)ds.push(i);
 const sink=mode==='sink',special=Array.isArray(mode);
 if(special)ds=mode;
 const extra=special&&P===5?(ds.includes(22)?55:ds.includes(14)?35:ds.includes(19)&&ds.includes(49)?65:0):0;
 const E=pr.reduce((s,p)=>s*p/(p-1),1),ordinary=E*ds.reduce((s,d)=>s+1/d,0);
 const next=E+ordinary-E/ds.at(-1);
 const final=mode==='hole',rank=mode==='rank',top=sink?D/2:special?(P===5?2018016:4036032):mode==='four'?Math.ceil(D/6):final?D/2:Math.ceil(D/(K+1));
 console.error('stage',mode,P,K,'E',E,'ord',ordinary,'next',next,'F',F);
 const oddset=[1].concat(ds.slice(0,-1)),ord=[],cs=[],bad=[],picks=[];
 
 let tiny=sink?0:final?.5+2*oddset.slice(1).reduce((s,d)=>s+1/d,0):rank?0:ordinary+(extra?1.25/extra:0);
 if(tiny>=threshold/1000)return {tiny,fail:true};
 const eps=threshold/1000-tiny,cut=sink?D/6:mode==='four'?D/4000:rank?(P===5?2018016:4036032):final?900000:Math.max(2,Math.floor(D*eps*eps/160));
 const mf=[],mw=[];let remainder=F;
 for(let m=1;remainder>0;m++){
  if(!ok(m))continue;
  const c=m>=64?remainder:Math.min(1/m,remainder);mf.push(m);mw.push(c);remainder-=c
 }
 for(let i=2;i<=Math.ceil(Math.sqrt(400*D/cut));i++)if(ok(i)&& (final?(i>2&&oddset.includes(rho(i))):(special?ds.some(d=>i%d===0&&rho(i/d)===1):ds.includes(rho(i)))))ord.push(i);
 if(extra){
   for(let k=extra;k<=Math.ceil(Math.sqrt(400*D/cut));k*=5)ord.push(k);
   ord.sort((a,b)=>a-b)
 }
 let bArr=[],limit=32768;
 for(let b=2;b<=limit;b++)if(ok(b)&&(sink?b>2:(final||b>K)))bArr.push(b);
 const vals=[],costs=[],coef=[],extras=[],dist=[],tmp=[],checkP=[.3,.4,.5,.6,.7,.8,.9,1,1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,74,78,82,86,90,95,100,105,110,120,125,130,140,150,160,175,200,225,250,300];
 function evalRange(L,H,R){
   let n=0,lambda0=.01;
   if(!sink&&L>=cut)for(const r of ord){
      if(2*r*L>D||r*r*L>=400*D)break;
      if(final&&H<=20000000&&rho(r)===11)continue;
      vals[n]=1/r;costs[n++]=r*L/D;
   }
   for(let b of bArr){
     if(b>R)break;
     const u=L*b,v=H*b;
     for(let h=Math.max(1,Math.ceil(u/D-.5));h<=Math.floor(v/D+.5);h++){
       if(gcd(b,h)!==1)continue;
       let d=Math.max(u-h*D,h*D-v,0);
       if(2*d>D||d*b>=400*D)continue;
       if(final){
         for(const t of oddset){
           let m=t;while(m*b<=2)m*=2;
           if(!d){vals[n]=2/(b*m);costs[n++]=0;continue;}
           for(;2*m*d<=D&&m*m*d*b<400*D;m*=2){
             vals[n]=1/(b*m);costs[n++]=m*d/D;
           }
         }
       }else{
        for(let i=0;i<mf.length;i++){
           let m=mf[i],c=mw[i];if(2*m*d>D||d*b*m*m>=400*D||sink&&(6*m*d>D||2*m*d+2*L>=D))break;
           vals[n]=c/b;costs[n++]=c*m*m*d/D;
        }
       }
     }
   }
   let size=0;
   let topgain=0;
   if(sink){
    let left=3;
    for(let r=10;r<=2000&&left;r++)if(r%3){
      const a=r*L,v=r*H,f=Math.floor(a/D);
      const lo=a-f*D,hi=v-f*D,min=hi>=D?0:Math.min(lo,D-hi);
      const max=hi>=D||2*lo<=D&&2*hi>=D?D/2:Math.max(Math.min(lo,D-lo),Math.min(hi,D-hi));
      if(6*max>D&&3*(min+L)<2*D){topgain+=1/r;left--}
    }
    topgain+=left/2001
   }
   const use=(!sink&&mode!=='four'&&!special&&L*ds[0]*2>D&&L*30>=D&&!final);
   if(use){
    for(let r=K+1;r<=R;r++)if(ok(r)){
      const u=L*r,v=H*r,j=Math.floor(u/D),left=u-j*D,right=v-j*D;
      const a=right>=D?0:Math.min(left,D-right);
      const max=2*right>=D&&2*left<=D||right>=D?D/2:Math.max(Math.min(left,D-left),Math.min(right,D-right));
      if(max<=L||a+K*L>=D)continue;
      if(right<=D && !( ( (r-1)*H>j*D && (r+K)*L<(j+1)*D && 2*left<D )|| ( (r+1)*L<(j+1)*D && (r-K)*H>j*D && 2*right>D ) ))continue;
      extras[size]=1/r;dist[size++]=Math.max(0,a-H)/D;
    }
   }
   let best=1e9,bp=0;
   for(let p of checkP){
     let price=p/100;
     let s=topgain+price*((sink?.5:1)-L/D)+2*(F+5/price)/Math.max(R+1,D/H-2/price)+(L<cut?tiny:0);
     if(use){
       let base=1/(R+1);
       for(let j=0;j<K;j++)tmp[j]=base;
       for(let j=0;j<size;j++){
          let t=Math.min(price*H/D,extras[j]-price*dist[j]);
          if(t<=tmp[K-1])continue;
          let at=K-1;
          while(at>0&&t>tmp[at-1]){tmp[at]=tmp[at-1];at--}
          tmp[at]=t;
       }
       s-=K*price*L/D;
       for(let j=0;j<K;j++)s+=tmp[j];
     }
     for(let i=0;i<n&&s<best;i++)s+=Math.max(0,vals[i]-price*costs[i]);
     if(s<best){best=s;bp=Math.round(10*p)}
   }
   return [best,bp]
 }
 let worst=[0],count=0;
 function visit(L,H){
   if(bad.length>=6)return;
   count++;
   let R=L<30000?8192:L<1000000?4096:(rank||special||mode==='four')&&L<D*.009?2048:512;
   let [s,p]=evalRange(L,H,R);
   while(s>=threshold/1000-2e-7&&(H-L<=128||s<threshold/1000+.002&&H-L<5000)&&R<limit){
    R*=2;[s,p]=evalRange(L,H,R)
   }
   if(s<((7*L>=D-10000&&7*H<=D+10000)?.999:(H*10000<=D?.985:threshold/1000))-2e-7){cs.push([H,p,R]);if(s>worst[0])worst=[s,L,H,p,R];return}
   if(H-L<=1){bad.push([L,H,s,p,R]);return}
   let M=Math.floor((L+H)/2);visit(L,M);visit(M,H);
 }
 if(!sink&&!final&&!rank&&mode!=='four')visit(0,cut);
 for(let L=cut;L<top&&bad.length<6;L+=200000)visit(L,Math.min(top,L+200000));
 console.error({cut,bad,worst,count,cells:cs.length});
 return {mode,P,K,cap,parameter,threshold,mod,cut,cs,bad}
}
const jobs=JSON.parse(process.argv[2]);
let out=[];for(let args of jobs){const a=stage(...args);if(a.fail||a.bad.length)process.exit(2);out.push(a)}
console.log(JSON.stringify(out));
