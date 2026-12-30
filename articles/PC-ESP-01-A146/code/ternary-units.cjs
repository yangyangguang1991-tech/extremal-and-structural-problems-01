function verifyTerminal(){
  function mul(a,b){
    const q=Array(a.length+b.length-1).fill(0);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++) q[i+j]+=a[i]*b[j];
    return q;
  }
  const vals=[];
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let h=0;h<3;h++)
    vals.push({s:i+j+h,r:i*j+i*h+j*h,a:[i,j,h]});
  let cases=0, good=0;
  for(let l=0;l<9;l++)for(let m=0;m<3;m++)for(let gamma=0;gamma<9;gamma++){
    let ok=false;
    for(const {s:S,r:R,a:x} of vals)for(const {s:T,r:Q,a:y} of vals){
      let h=[1+3*l+9*m,9*l+54*m,81*m],g=[1];
      for(const a of x)h=mul(h,[1-3*a,3]);
      for(const a of y)g=mul(g,[-a,1]);
      h[0]-=1+3*gamma;
      for(let d=h.length-1;d>=3;d--)for(let i=0;i<3;i++)h[d-3+i]-=h[d]*g[i];
      const [b,c,d]=[h[0]/3,h[1]/9,h[2]/27];
      if(![b,c,d].every(Number.isInteger))throw Error("integrality");
      if((b-(l-S-gamma+3*(m-l*S+R)))%9||
         (c-(1-2*S+l+3*(R+l+2*m-Q)))%9||
         (d-1+S-T)%3)throw Error("expansion");
      if(b%3===0&&d%3===0&&(c-2*b)%9===0)ok=true;
      cases++;
    }
    if(ok!==((gamma-1+l)%3===0))throw Error("criterion");
    if(ok)good++;
  }
  return [cases,good]
}

function checkTree(limit){
  const m3=x=>(x%3+3)%3,m9=x=>(x%9+9)%9;
  const unit=[1,2,4,5,7,8],inv=[0,1,5,0,7,2,0,4,8];
  function lower(n){let H=0;while(n>3){n=Math.ceil(n/3);H+=n}return H}
  const cache=new Map();
  function poss(n,H,eta,l){
    if(!n)return 1;
    if(!unit.includes(eta)||![0,1,2].includes(l))throw Error("invalid transfer state");
    if(H<lower(n))return 0;
    if(H===0)return n<=2?7:(n===3&&(l!==0||eta===4||eta===5)?1:0);
    const key=[n,H,eta,l].join(",");
    if(cache.has(key))return cache.get(key);
    let out=0,M=n;while(M+lower(M)>H)M--;
    for(let a=Math.max(0,n-2*M);a<=M;a++)
    for(let b=Math.max(0,n-a-M);b<=Math.min(M,n-a);b++){
      const r=[a,b,n-a-b],c=[0,1,-1],branch=1<<m3(b-r[2]);
      if(out&branch)continue;
      const L=[],W=[];
      for(let i=0;i<3;i++){
        let w=m9(eta*(1+3*c[i]*l)),v=0;
        for(let j=0;j<3;j++)if(j!==i){
          // The inverse of a nonzero residue modulo three is itself.
          v-=r[j]*(c[i]-c[j]);
          const scale=inv[m9(c[i]-c[j])];
          for(let q=0;q<r[j];q++)w=m9(w*scale);
        }
        L.push(m3(v)); W.push(w)
      }
      for(let t=0;t<27;t++){
        const s=[t%3,Math.floor(t/3)%3,Math.floor(t/9)];
        let ok=true;
        for(let i=0;i<3;i++){
          let h=0;
          for(let j=0;j<3;j++)if(j!==i)h+=(c[i]-c[j])*s[j];
          let e=m9(W[i]*(1+3*h));
          if(!(poss(r[i],H-r[i],e,L[i])&(1<<s[i]))){ok=false;break}
        }
        if(ok){out|=branch;break}
      }
    }
    cache.set(key,out);return out
  }
  let bad=[],checked=0;
  for(let n=3;n<=limit;n++){
    let L=lower(n),k=0;while(3**(k+1)<n)k++;
    const d=3**(k+1)-n;
    let extra=0;for(let i=0;i<=k-2;i++)if(3**i<=d&&d<2*3**i)extra=1;
    let ok=false;
    for(let u of unit){
      let has=poss(n,L,u,0)!==0;
      if(has!==(!extra&&(d!==0||u===4||u===5)))throw Error("unit at n "+n);
      if(!poss(n,L+1,u,0))throw Error("next at n "+n);
      ok=ok||has;
      checked+=2;
    }
    if(ok===(extra===1))throw Error("at n "+n);
    if(!ok)bad.push(n);
    if(!poss(n,L+extra,4,0))throw Error("upper at n "+n);
  }
  return [cache.size,bad,checked]
}

show(verifyTerminal());
show(checkTree(250));

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
