function verify74() {
  const H7=[0,-36,0,49,0,-14,0,1], H5=[0,4,0,-5,0,1];
  function check(H, m, ratios) {
    const d=H.length-1;
    const dh=H.slice(1).map((a,i)=>a*(i+1));
    for(let k=0;k<3;k++){
      const f=Array(k).fill(0).concat(H.map(a=>a*m));
      for(let j=f.length-1;j>=d-1;j--){
        if(f[j]%d) throw Error('denominator');
        const q=f[j]/d;
        for(let i=0;i<d;i++) f[j-d+1+i]-=q*dh[i];
      }
      if(f.some((z,i)=>z!==(ratios[k][i]||0))) throw Error('remainder');
    }
  }
  check(H7,7,[[0,-216,0,196,0,-28],[-144,0,372,0,-84],[0,-144,0,372,0,-84]]);
  check(H5,5,[[0,16,0,-10],[8,0,-14],[0,8,0,-14]]);
  // Scale 7(R_2 - 3 R_0) and 25(R_2 - 7 R_0/5) respectively.
  // The negatives of these combinations are the square factors in the text.
  for(let [r0,r2,b,a,square] of [
    [[0,-216,0,196,0,-28],[0,-144,0,372,0,-84],1,3,[0,-504,0,216,0,0]],
    [[0,16,0,-10],[0,8,0,-14],5,7,[0,72,0,0]]
  ]){
    if(square.some((v,i)=>a*r0[i]-b*r2[i]!==v))throw Error('square identity')
  }
  let cases=0, extra=0, rootCases=0;
  for(let p=7;p<10000;p++){
    let prime=true;
    for(let i=2;i*i<=p;i++)if(p%i===0){prime=false;break}
    if(!prime)continue;
    for(let d=1;5*d<p;d++){
      const n=p-1-d, y=11*d-2*p-2;
      const square=d>6*y+12&&d+2*y-12+y*y<2*p;
      if(y>0&&!square)continue;
      if(p>=6*d) {
        if(7*d-p-2>=p-5*d)throw Error('budget');
      } else if(y===0) {
        if((d-12)%(2*p)===0)throw Error('endpoint');
      } else if(y>0)rootCases++;
      cases++;
      if(9*p<=11*n+13&&6*p>=7*n+9)extra++;
    }
  }
  return {cases,extra,rootCases};
}
show(verify74());

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
