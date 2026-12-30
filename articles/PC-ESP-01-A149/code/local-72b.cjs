"use strict";
function terminal(p,t) {
  const map=new Map();
  const all=Array(p).fill(0), sym=Array(p).fill(0);
  const refl=r=>r.map(a=>(p-a)%p).sort((x,y)=>x-y).join(",");
  function visit(lo,roots,f){
    if(roots.length<t){
      for(let a=lo;a<p;a++){
        const g=Array(f.length+1).fill(0);
        for(let i=0;i<f.length;i++){
          g[i]=(g[i]+(p-a)*f[i])%p;
          g[i+1]=(g[i+1]+f[i])%p;
        }
        visit(a,roots.concat(a),g);
      }
      return;
    }
    const k=f.slice(1).join(",");
    const prev=map.get(k)||[];
    for(const [R,b] of prev){
      const c=(f[0]-b+p)%p;
      if(!c) continue;
      all[c]++; all[p-c]++;
      const centered=t%2 ?
        refl(roots)===R.join(",") :
        refl(roots)===roots.join(",") && refl(R)===R.join(",");
      if(centered){ sym[c]++; sym[p-c]++; }
    }
    prev.push([roots,f[0]]);
    map.set(k,prev);
  }
  visit(0,[],[1]);
  return [all.slice(1,(p+1)/2),sym.slice(1,(p+1)/2)];
}
function transition(p,centered) {
  const d=Array(p).fill(0);
  const out=Array.from({length:p},()=>new Set());
  function visit(i,j){
    if(i===(centered?(p+1)/2:p)){
      for(let c=1;2*c<p;c++){
        let ok=true;
        for(let v=0;v<p;v++) if(!d[v]){
          let x=c;
          for(let a=0;a<p;a++)
            for(let r=0;r<d[a];r++) x=x*(p+v-a)%p;
          if(x!==1 && x!==p-1) ok=false;
        }
        if(ok) out[j].add(c);
      }
      return;
    }
    const w=centered&&i!==0?2:1;
    for(let a=0;j+w*a<p;a++){
      d[i]=a;
      if(w===2) d[p-i]=a;
      visit(i+1,j+w*a);
    }
  }
  visit(0,0);
  return out.map(S=>[...S].sort().join("")||"-");
}
for(const p of [5,7]){
  for(let t=1;t<p;t++) show(p,t,terminal(p,t));
  show(p,transition(p,false),transition(p,true));
}

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
