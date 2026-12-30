
let seed=12455,rand=()=> (seed=(Math.imul(1664525,seed)+1013904223)>>>0),entry=()=>BigInt((rand()>>>16)%7-3),pop=x=>{let p=0;while(x){p^=1;x&=x-1}return p},count=0,npre=0;
for(let na=1;na<=3;na++)for(let nb=1;nb<=3;nb++)for(let l=0;l<Math.min(na,nb);l++)for(let [a,b] of [[1n,0n],[1n,1n],[2n,1n],[3n,1n],[5n,2n],[12n,5n],[13n,8n]]){
 let L=1<<l,B=1<<nb,D=1<<(na+nb),x=Array(D).fill(0n),y=x.slice();
 for(let i=0;i<2*L;i++)x[i*(B+1)]=i<L?a:b;
 for(let [side,d] of [B,D/B,B,D/B].entries()){
  let vr=Array.from({length:d},entry),vi=Array.from({length:d},entry),R=vr.reduce((s,v,i)=>s+v*v+vi[i]*vi[i],0n);if(!R)throw 'bad seed';
  let stride=side%2===0?1:B;
  for(let j=0;j<D/d;j++){
   let ax=0n,ay=0n;
   for(let i=0;i<d;i++){let k=stride===1?j*d+i:j+i*stride;ax+=x[k]*vr[i]+y[k]*vi[i];ay+=y[k]*vr[i]-x[k]*vi[i]}
   for(let i=0;i<d;i++){let k=stride===1?j*d+i:j+i*stride;x[k]=R*x[k]-2n*(ax*vr[i]-ay*vi[i]);y[k]=R*y[k]-2n*(ax*vi[i]+ay*vr[i])}
  }
 }
 let v=[];
 for(let h=0;h<D;h++)for(let z=0;z<D;z++){
  let rx=0n,ry=0n;
  for(let i=0;i<D;i++){let j=i^h,sign=pop(i&z)?-1n:1n;rx+=sign*(x[i]*x[j]+y[i]*y[j]);ry+=sign*(x[i]*y[j]-y[i]*x[j])}
  v.push(rx*rx+ry*ry)
 }
 let N=v[0],u=(a*a-b*b)**2n,w=4n*a*a*b*b,s=u>w?u:w;
 v.sort((l,r)=>l>r?-1:l===r?0:1)
 let gap=0n;
 for(let k=0;k<v.length;k++){
  gap+=N*(k<D/2?u+w:k<D?s:k<3*D/2?u+w-s:0n)-v[k]*(u+w);
  npre++;
  if(gap<0n)throw [na,nb,l,a,b,k].join();
 }
 if(gap!==0n)throw 'sum';count++;
}
console.log({count,npre})

