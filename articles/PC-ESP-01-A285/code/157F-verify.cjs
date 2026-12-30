"use strict";
// All quantities are integers. Four times a conditional expectation.
const abs=Math.abs;
function direct(z,r,l){
 let s=0; for(const u of [-r,r])for(const v of [-l,l])s+=abs(z+u+v); return s;
}
function closed(z,r,l){return 2*(Math.max(abs(z),r+l)+Math.max(abs(z),abs(r-l)));}
let n=0,cross=0,strict=0,equal=0;
const fail=(...x)=>{throw Error(x.join(","))};
for(let r=0;r<=16;r++)for(let l=0;l<=16;l++)
for(let a=-16;a<=16;a++)for(let b=-16;b<=16;b++){
  const x=direct(a+b,r,l),y=direct(a-b,r,l);
  if(x!==closed(a+b,r,l)||y!==closed(a-b,r,l))fail("average",r,l,a,b);
  n++;
  if(a*b<0){
    if(abs(a)+abs(b)>abs(r-l))continue;
    if(x!==y)fail("crossing",r,l,a,b);
    cross++;
  }
  if(x<y)fail("order",r,l,a,b);
  if(x>y)strict++;else equal++;
  if(r===l&&a*b>0&&x<=y)fail("diagonal",r,l,a,b);
}
// Reciprocal slope comparison in the same-height argument.
// v/(m-v) < w/(w-m) follows from v*w < m*m, v<m<w.
let tail=0;
for(let m=2;m<=80;m++)for(let v=1;v<m;v++)for(let w=m+1;w<=160;w++){
 if(v*w>=m*m)continue;
 if(v*(w-m)>=w*(m-v))fail("slope",v,m,w);
 tail++;
}
console.log("157F PASS",JSON.stringify({averages:n,cross,strict,equal,tail}));