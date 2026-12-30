'use strict';
// Run with Node.js. No third-party packages and no floating-point bounds.
const assert=require('node:assert/strict');
const abs=x=>x<0n?-x:x;

// Lower bound, ordered parameters f,g,h,w0,w1,wA,wB.
const seeds=[
  [92902336777624n,-37002105632746n],
  [99839142396082n,5669713009915n],
  [58960249274933n,80769356846751n],
  [98495680975917n,-17280070286038n],
  [99294492403914n,11857646404286n],
  [94408128779938n,-32971278717555n],
  [99814314325694n,6091194931335n]
];
const roots=seeds.map(([p,q])=>[p*p-q*q,2n*p*q,p*p+q*q]);
const D=roots.reduce((t,[x,y,d])=>t*d*d,1n);
const sum=(...args)=>args.reduce((a,b)=>a.map((x,i)=>x+b[i]));
const mul=(a,b)=>a.map((x,i)=>{
  const n=x*b[0]+(i?a[0]*b[i]:0n);
  assert(n%D===0n);
  return n/D;
});
const sc=(r,a)=>a.map(x=>BigInt(r)*x);
function trig(sine,...indices){
  let x=D,y=0n;
  const u=Array(7).fill(0n);
  for(const t of indices){
    const j=Math.abs(t)-1,sign=t>0?1n:-1n;
    const [a,b,d]=j===7?[0n,1n,1n]:roots[j];
    const re=x*a-y*b*sign,im=y*a+x*b*sign;
    assert(re%d===0n&&im%d===0n);
    x=re/d;y=im/d;
    if(j<7)u[j]+=sign;
  }
  return sine?[y,...u.map(t=>t*x)]:[x,...u.map(t=>-t*y)];
}
const C=(...t)=>trig(false,...t),S=(...t)=>trig(true,...t);
const zval=f=>sum(f(4,4),sc(3,f(5,5)),f(6,6),f(7,7));
const Z=zval(C), F=[sc(2,zval(S))];
for(const t of [[],[8],[8,8]]){
  // Double both transverse coordinates so all coefficients are integral.
  const X=sum(mul(C(1),C(4,-5)),
              sc(2,mul(C(2),C(5,6,...t))),
              sc(2,mul(C(3),C(5,-7))),
              sc(-1,mul(S(3,-2),S(6,7,...t))));
  const Y=sum(mul(S(1),C(4,5,...t)),
              sc(2,mul(S(2),C(5,-6))),
              sc(2,mul(S(3),C(5,7,...t))),
              sc(-1,S(6,6,...t)),S(7,7,...t),
              mul(C(3,-2),S(7,-6)));
  for(const v of [X,Y])F.push(sum(sc(2,v),sc(-1,mul(C(...t),Z))));
}
const J=F.map(v=>v.slice(1));
const minor=(A,i,j)=>A.filter((_,r)=>r!==i).map(a=>a.filter((_,s)=>s!==j));
const determinant=A=>A.length?A[0].reduce((x,y,j)=>
  y?x+(j%2?-y:y)*determinant(minor(A,0,j)):x,0n):1n;
const det=abs(determinant(J));
assert(det>0n);
for(let j=0;j<7;j++){
  assert(10n**11n*abs(F[j][0])<D);
  const row=J.reduce((v,_,i)=>v+abs(determinant(minor(J,i,j))),0n);
  assert(D*row<100n*det);
  const replaced=J.map((r,i)=>r.map((value,k)=>k===j?F[i][0]:value));
  assert(10n**15n*abs(determinant(replaced))<9n*det);
}
assert(Z[0]*10n**15n>4630835575320627n*D);
assert(Z[0]*10n**15n<4630835575320628n*D);
console.log('lower certificate passed');

// Upper bound. Every row holds 16 diagonal entries, then 14 multipliers.
// The final Z multiplier is chosen to make the sum 10^9.
const certificates=[
  [0,1,[670346394n,449672977n,561448380n,210020038n,478733566n,222595018n,227481645n,478733566n,222595018n,270095207n,172900255n,561448380n,210020038n,316925161n,270095207n,227481645n,59473464n,90339832n,136429736n,19553750n,21696605n,89469076n,70238653n,31713437n,124206963n,70238653n,31713437n,124206963n,19553750n,21696605n]],
  [0,7,[644256822n,509448506n,479804410n,211236085n,509448506n,277003316n,211236085n,480278503n,260183424n,260819789n,200541086n,480278503n,200541086n,260819789n,260183424n,238077220n,35896646n,47287932n,104632370n,37798452n,64757257n,117634194n,35896646n,47287932n,104632370n,55847157n,40910855n,105330090n,55847157n,40910855n]],
  [0,11,[687390021n,490404316n,490404316n,232146561n,490758217n,232824681n,198152289n,537332905n,282106668n,282106668n,208111277n,490758217n,198152289n,232824681n,258374681n,208111277n,24562553n,56863674n,105772954n,24562553n,56863674n,105772954n,64333064n,34646956n,124294439n,24221251n,40055016n,114776454n,64333064n,34646956n]],
  [0,31,[773508493n,552622380n,552622380n,179277382n,552622380n,267257438n,179277382n,552622380n,267257438n,267257438n,179277382n,552622380n,179277382n,267257438n,267257438n,179277382n,17n,45298309n,154701674n,17n,45298309n,154701674n,17n,45298309n,154701674n,17n,45298309n,154701674n,17n,45298309n]],
  [1,1,[520969705n,550792328n,724129283n,284809569n,724129283n,284809569n,276157071n,240424687n,155989748n,288772281n,288772281n,240424687n,155989748n,288772281n,288772281n,103635150n,139905955n,72514925n,59248173n,32063658n,86156715n,19286201n,32063658n,86156715n,19286201n,143089381n,33736505n,49833013n,143089381n,33736505n]],
  [1,7,[705235341n,617807516n,617807516n,304725376n,617807516n,304725376n,304725376n,385772162n,198997070n,198997070n,198997070n,385772162n,198997070n,198997070n,198997070n,183396638n,65364830n,20106717n,97779794n,65364830n,20106717n,97779794n,65364830n,20106717n,97779794n,59630042n,51224113n,114268834n,59630042n,51224113n]],
  [1,8,[499108338n,575804133n,575804133n,203161042n,575804133n,203161042n,203161042n,256640452n,205104309n,205104309n,205104309n,444293254n,328710684n,328710684n,328710684n,250175319n,34158961n,45331067n,49869503n,34158961n,45331067n,49869503n,34158961n,45331067n,49869503n,76253347n,161441457n,76380744n,180050890n,92208276n]],
  [1,11,[496258791n,601890827n,601890827n,190839817n,561039185n,222368119n,222368119n,307661111n,312500812n,312500812n,217866028n,286932427n,227250610n,227250610n,287801094n,183817171n,60431249n,41278845n,44266505n,60431249n,41278845n,44266505n,60553861n,92920833n,43228063n,55856655n,175660316n,45459883n,140658276n,51373929n]],
  [1,25,[536273333n,668364211n,645447161n,292587583n,645447161n,292587583n,261331113n,258512723n,268091356n,221406683n,221406683n,258512723n,268091356n,221406683n,221406683n,127513640n,150074498n,63744902n,40270005n,36600501n,82266227n,44239279n,36600501n,82266227n,44239279n,30624690n,127151371n,52073229n,30624690n,127151371n]],
  [1,31,[865265505n,551187812n,551187812n,295359061n,551187812n,295359061n,295359061n,539140078n,178497429n,178497429n,178497429n,539140078n,178497429n,178497429n,178497429n,202621799n,42559123n,34412593n,105292565n,42559123n,34412593n,105292565n,42559123n,34412593n,105292565n,63975088n,15009084n,147619406n,63975088n,15009084n]]
];
const weight=x=>x.toString(2).split('1').length-1;
const light=Array.from({length:32},(_,x)=>x).filter(x=>weight(x)<=2);
const bit=i=>1<<(i-1);
const graphs=[[12,23,34,45,15],[12,23,13,45]];
const reps=[[1,7,11,31],[1,7,8,11,25,31]];
function positive(M){
  // Symmetric fraction-free elimination. The successive pivots are leading minors.
  let d=1n;
  for(let k=0;k<M.length;k++){
    const p=M[k][k];
    assert(p>0n);
    for(let i=k+1;i<M.length;i++)for(let j=i;j<M.length;j++){
      const t=p*M[i][j]-M[k][i]*M[k][j];
      assert(t%d===0n);
      M[i][j]=t/d;
    }
    d=p;
  }
}
const total=a=>a.reduce((x,y)=>x+y,0n);
for(let graph=0;graph<2;graph++)for(const mask of reps[graph]){
  const row=certificates.find(([f,m])=>f===graph&&m===mask)[2];
  assert(row.length===30);
  const d=row.slice(0,16),lambda=row.slice(16);
  lambda.push(1000000000n-total(lambda));
  assert(total(d)<=5769294493n);
  if(graph===0 && mask===31) assert.equal(total(d),5769294493n);
  const sig=[1];
  for(let i=1;i<=5;i++)sig[bit(i)]=mask&bit(i)?-1:1;
  for(let i=1;i<=5;i++)for(let j=i+1;j<=5;j++)
    sig[bit(i)|bit(j)]=sig[bit(i)]*sig[bit(j)]*(graphs[graph].includes(10*i+j)?1:-1);
  const M=Array.from({length:64},()=>Array(64).fill(0n));
  for(let j=0;j<16;j++){
    const x=light[j];
    sig[31^x]=sig[x];
    for(const v of [x,31^x])M[v][v]=M[v+32][v+32]=d[j];
  }
  function edge(i,j,c){M[i][j]+=c;M[j][i]+=c}
  for(let j=0;j<5;j++)for(let a=0;a<32;a++)if(!(a&(1<<j))){
    const b=a|(1<<j),[x,y,z]=lambda.slice(3*j,3*j+3);
    for(const n of [0,32]){
      M[n+a][n+a]-=z;
      M[n+b][n+b]+=z;
    }
    if(sig[a]!==sig[b]){
      edge(a,b,-x);edge(a+32,b+32,-x);
    }else{
      edge(a,b+32,-y);edge(a+32,b,y);
    }
  }
  positive(M);
  console.log('upper certificate',graph,mask,String(total(d))+'/1000000000');
}
