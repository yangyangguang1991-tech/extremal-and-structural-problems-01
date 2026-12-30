"use strict";
const B = 13, MOD = 2 ** B;
function mod(v, m=MOD) {
  if (!Number.isSafeInteger(v)) throw Error("unsafe integer " + v);
  return ((v % m) + m) % m;
}
function inverse(v) {
  v = mod(v);
  if (!(v & 1)) throw Error("nonunit");
  let a = 1;
  for (let j=0;j<4;j++) a = mod(a * mod(2 - a*v));
  return a;
}
function valuation(n) {
  if (n===0) throw Error("unexpected zero distance");
  let k=0;
  while(n%2===0) { k++; n/=2; }
  return k;
}
function k(n) {
  if(n<=2) return 0;
  if(n<=4) return 2;
  if(n===5) return 4;
  const u=Math.ceil(n/2);
  return u+k(u);
}
function minimum(n) {
  if(n===1) return 1;
  if(n===2) return 0;
  if(n%2) return k(n);
  if(n===4) return 4;
  if(n%4===0) return n/2+minimum(n/2);
  return (n+2)/2+k((n+2)/2);
}

// Coefficients ascend by degree. Reduce modulo the working modulus at each step.
function multiply(a,b) {
  let s=Array(a.length+b.length-1).fill(0);
  for(let i=0;i<a.length;i++) for(let j=0;j<b.length;j++)
    s[i+j]=mod(s[i+j]+a[i]*b[j]);
  return s;
}
function poly(roots) {
  return roots.reduce((s,t)=>multiply(s,[-mod(t),1]),[1]);
}
function evaluate(f,x) {
  return f.reduceRight((s,t)=>mod(s*x+t),0);
}
function derivative(f) {
  return f.slice(1).map((v,i)=>mod(v*(i+1)));
}
function remainder(f,g) {
  f=[...f];
  const n=g.length-1;
  while(f.length>n) {
    const t=f.pop();
    for(let j=0;j<n;j++) f[f.length-n+j]=mod(f[f.length-n+j]-t*g[j]);
  }
  while(f.length<n) f.push(0);
  return f;
}

function build(n,h) {
  const leaves=[];
  function put(c,d,m,kind) {
    const node={c,d,m,kind,a:Array(m).fill(0),b:Array(m).fill(1),eta:1};
    leaves.push(node);
    if(kind==="ordinary")
      leaves.push({...node,c:-c,eta:-1,kind:"mirror",source:node});
  }
  function ordinary(n,h,c,d) {
    if(h===0) {
      if(![1,2,4].includes(n)) throw Error("bad terminal");
      put(c,d,n,"ordinary"); return;
    }
    if(n===1) { put(c,d+h,1,"ordinary"); return; }
    const r=(n===5 && h===4) ? 4 : Math.ceil(n/2);
    ordinary(r,h-r,c,d+1);
    ordinary(n-r,h-(n-r),c+2**d,d+1);
  }
  function symmetric(n,h,d) {
    if(n===1 || (n===3 && h===2) || (n===5 && h===4)) {
      put(0,d+h-1,1,"centre"); leaves[leaves.length-1].a=[1];
      if(n>1) put(2**d,d+1,h,"fixed");
      return;
    }
    if(n===2 && h<3) {
      if(h===1) throw Error("impossible cost");
      put(0,d+h/2,2,"squares"); return;
    }
    const e=n===2 ? 2 : n%2===0 ? 2*Math.ceil(n/4)
                            : n<=5 ? 2 : 2*Math.round(n/4);
    if(n>e) symmetric(n-e,h-(n-e),d+1);
    ordinary(e/2,h-3*e/2,2**d,d+2);
  }
  symmetric(n,h,0);
  return leaves;
}

function run(n,h,unit) {
  const leaves=build(n,h), odd=n%2;
  function actual(node,second=false) {
    let source=node;
    if(node.kind==="mirror") {
      source=node.source;
      if(odd) second=!second;
    }
    return (second ? source.b : source.a).map(
      r=>node.c+2**node.d*node.eta*r
    );
  }
  function update(node) {
    const {kind,d,c,m}=node;
    let F=[1], paid=d*m+(kind==="centre" ? 1 : 0);
    for(const other of leaves) if(other!==node) {
      for(const u of actual(other)) {
        const e=valuation(c-u);
        if(e>d && kind!=="centre") throw Error("nested leaves");
        paid+=e;
        F=multiply(F,[mod((c-u)/2**e),kind==="centre" ? 0 : mod(2**(d-e))]);
      }
    }
    if(paid!==h) throw Error("cost mismatch");
    const W=t=>mod(unit*inverse(evaluate(F,t)));
    if(kind==="centre") {
      const a=mod(-unit*inverse(F[0]));
      return [[a],[-a]];
    }
    if(kind==="squares") {
      // Search for roots directly, retaining the first root of each odd square.
      for(let i=0;i<MOD;i+=2) {
        const y=mod(i*i-W(i));
        if(y%8===1) for(let r=1;r<MOD;r+=2)
          if(mod(r*r)===y) return [[r,-r],[i,-i]];
      }
      for(let i=1;i<MOD;i+=2) {
        const y=mod(i*i-W(i));
        if(y%4===0) for(let r=0;r<MOD;r+=2)
          if(mod(r*r)===y) return [[r,-r],[i,-i]];
      }
      throw Error("square search failed");
    }
    if(kind==="fixed") {
      if(m===2) {
        const r=mod(W(-1)-1);
        return [[0,r],[-1,-1-r]];
      }
      const flip=W(0)%4===3, map=t=>flip ? -1-t : t;
      for(const r of [0,2]) {
        const xi=-1-2*r, s=map(-1-r), w=W(s);
        const wd=mod(-w*mod(evaluate(derivative(F),s)*inverse(evaluate(F,s)))
                     *(flip ? -1 : 1));
        const q=inverse(xi), j=mod(q*q);
        const L=mod(2*xi-mod(j*mod(wd-2*w*q)));
        const K=mod(xi*xi+3*w*j-wd*q);
        if(L%4!==2) throw Error("bad L");
        if(K%8===0) {
          for(let t=0;t<MOD;t+=2) if(mod(t*(L-t)-K)===0) {
            const a=[r,r,r+t,r+L-t].map(map);
            return [a,a.map(u=>-1-u)];
          }
          throw Error("quadratic split failed");
        }
      }
      throw Error("bad K");
    }
    // Ordinary terminal case. Test the remainder of f F - unit on division by g.
    const check=(a,b,prec)=>remainder(multiply(poly(a),F),poly(b))
      .every((v,j)=>mod(v-(j===0 ? unit : 0),prec)===0);
    let a=Array(m).fill(0), b=Array(m).fill(1), start=1;
    if(m===4) {
      let found=false;
      const raw=(s,r)=>[r,r+2,r+2*(s&1),r+2*(s&1)+4*((s>>1)&1)];
      for(let t=0;t<2&&!found;t++)
        for(let i=0;i<4&&!found;i++) for(let j=0;j<4&&!found;j++) {
          a=raw(i,t); b=raw(j,1-t);
          if(check(a,b,8)) found=true;
        }
      if(!found) throw Error("bad mod 8");
      start=3;
    }
    for(let i=start;i<B;i++) {
      const p=2**i;
      let found=false;
      for(let mask=0;mask<(1<<m)&&!found;mask++) {
        const u=[...a], v=[...b];
        if(m===1) v[0]+=p*(mask&1);
        else {
          u[0]+=p*(mask&1); v[0]+=p*((mask>>1)&1);
          if(m===4) {
            const du=p/2*((mask>>2)&1), dv=p/2*((mask>>3)&1);
            u[0]+=du; u[1]-=du; v[0]+=dv; v[1]-=dv;
          }
        }
        if(check(u,v,2*p)) {a=u;b=v;found=true;}
      }
      if(!found) throw Error("local lift failed");
    }
    return [a,b];
  }
  const reps=leaves.filter(l=>l.kind!=="mirror");
  for(let i=0;i<=B;i++) {
    const vals=reps.map(update);
    reps.forEach((l,j)=>[l.a,l.b]=vals[j]);
  }
  const A=leaves.flatMap(l=>actual(l)), D=leaves.flatMap(l=>actual(l,true));
  if(A.length!==n||D.length!==n) throw Error("wrong length");
  const sorted=v=>[...v].sort((a,b)=>a-b).join(",");
  const reflected=v=>sorted(v.map(r=>-r));
  if(odd ? sorted(D)!==reflected(A)
         : sorted(D)!==reflected(D)||sorted(A)!==reflected(A))
    throw Error("wrong symmetry");
  const x=poly(A), y=poly(D);
  if(!x.every((v,i)=>mod(v-y[i]-(i===0&&h<B ? unit*2**h : 0))===0))
    throw Error("polynomial check failed");
  const point=odd ? 0n : BigInt(actual(reps[0],true)[0]);
  const value=a=>a.reduce((z,u)=>z*(point-BigInt(u)),1n);
  const target=BigInt(unit)<<BigInt(h);
  if((value(A)-value(D)-target)%(1n<<BigInt(h+B))!==0n)
    throw Error("relative check failed");
  return [A,D];
}

let count=0;
for(let n=1;n<=40;n++) for(let extra=0;extra<=2;extra++)
  for(const u of [1,3,5,7]) {
    if(n===2 && extra===1) continue;
    run(n,minimum(n)+extra,u);
    count++;
  }
show(count);
count;

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
