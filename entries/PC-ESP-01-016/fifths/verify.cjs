"use strict";
// A closed rational cover for the variance estimate at exponent 4/5.
// Run with node verify.cjs. No modules, floating-point bounds or input files.
const D = 10n**16n;
function check(ok){ if(!ok) throw Error('verification failed') }
const min = (a,b) => a < b ? a : b;
const max = (a,b) => a > b ? a : b;
function ceil(a,b){check(a>=0n && b>0n);return (a+b-1n)/b}
const mul = (a,b) => ceil(a*b,D);
function pow(a,k){
    let r=D;
    for(let i=0;i<k;i++) r=mul(r,a);
    return r;
}
function root(a){
    check(a>=0n);
    if(!a) return 0n;
    const q=a*D;
    let r=1n<<BigInt((q.toString(2).length+1)>>1);
    for(;;) {
        const s=(r+q/r)>>1n;
        if(s>=r) break;
        r=s;
    }
    if(r*r<q)r++;
    check((r-1n)**2n<q && q<=r*r);
    return r;
}
const pow54 = a=>mul(a,root(root(a)));

// Compare the squared modulus of the diagonal polynomial on |z|=H/K
// with (a/b)^2. Coefficients are in order of increasing powers.
function boundary(n,H,K,a,b){
    const m=n-1;
    function add(x,y){
        return Array.from({length:Math.max(x.length,y.length)},
            (_,i)=>(x[i]||0n)+(y[i]||0n));
    }
    function scale(x,r){return x.map(t=>t*r)}
    function product(x,y){
        const z=Array(x.length+y.length-1).fill(0n);
        x.forEach((v,i)=>y.forEach((w,j)=>z[i+j]+=v*w));
        return z;
    }
    const d=[];
    let choose=1n;
    for(let j=0;j<=m;j++){
        choose=choose*BigInt(n-j)/BigInt(j+1);
        d.push(choose*(-H)**BigInt(j)*K**BigInt(m-j));
    }
    const T=[[1n],[0n,1n]];
    let P=[-a*a*K**BigInt(2*m)];
    for(let k=0;k<=m;k++){
        if(k>1)T.push(add([0n,...scale(T[k-1],2n)],scale(T[k-2],-1n)));
        let c=0n;
        for(let j=k;j<=m;j++)c+=d[j]*d[j-k];
        P=add(P,scale(T[k],b*b*c*(k===0?1n:2n)));
    }
    const Q=64n;
    let low=null;
    for(let x=-Q;x<Q;x++){
        let F=[0n];
        for(let i=0;i<=m;i++){
            let p=[P[i]];
            for(let j=0;j<m;j++)p=product(p,j<i?[x,x+1n]:[Q,Q]);
            F=add(F,p);
        }
        for(const u of F){
            check(u>0n);
            if(low===null||u<low) low=u;
        }
    }
    console.log("circle",n,String(H),String(K),String(a),String(b),String(low));
}
boundary(4,4n,5n,11n,10n);
boundary(4,32n,25n,1n,3n);
boundary(5,1n,1n,2n,3n);
check((64n*10n)**4n < 11n**4n*3n**15n);
check(27n**5n*5n**4n<100n**5n);
check((64n*3n)**4n*73n**15n < 300n**15n);
check(625n*3n < 2n*4n**5n);

// Upper bound for max_{0<=s<=A} [sV - max(0,(s^2-W)/(m-1))].
function gain(V,W,r) {
    const Z=V*r;
    if(W>=0n && Z*Z<=4n*W*D) return mul(V,root(W));
    // The vertex of the downward parabola is on or beyond the kink.
    // Signed division below uses truncation only for nonpositive numbers.
    const c = W<=0n ? W/r : ceil(W,r);
    return c+ceil(r*V*V,4n*D);
}
function cover(n,scale=D){
    const m=n-1,r=m-1,N=BigInt(n),M=BigInt(m),R=BigInt(r);
    let outside=0, accepted=0, tested=0, deep=0, high=0n;
    const width=D;
    function box(a,c,w,level) {
        deep=Math.max(deep,level);
        if(a+c>D || D-a-w-c-w>R*(c+w)){outside++;return;}
        const t=mul(scale,pow54(a+w)), L=mul(scale,pow54(c+w)), U=D-a-c;
        if(n===4 && 100n*t<=32n*D || n===5 && 5n*t<=D){outside++;return;}
        const E=mul(scale,mul(U,root(root(min(U,c+w)))));
        const A=min(ceil(scale*9n,10n),t+L+E);
        const Y=ceil(E,R);
        if((t+L)*(t+Y)**R*N**(M-1n)<D**M){outside++;return;}
        const I=mul(N*L,pow(N*mul(scale,pow54(ceil(U,R))),r));
        // Coefficients of (1+nt z)(1+nL z)(1+nY z)^(n-2).
        let caps=[D,N*(t+L),mul(N*t,N*L)];
        for(let i=0;i<r;i++) {
            caps.push(0n);
            for(let j=caps.length-1;j>=1;j--)caps[j]+=mul(caps[j-1],N*Y);
        }
        let comb=1n;
        for(let j=1;j<=m;j++){
            comb=comb*(N+1n-BigInt(j))/BigInt(j);
            caps[j]=ceil(caps[j],comb);
        }
        const A2=mul(A,A);
        const end=min(caps[2],A2);
        let largest=0n;
        function band(lo,hi,lev) {
            const v=root(hi);
            let ub=A2,power=hi;
            for(let j=2;j<m;j++){
                const k=max(0n,A-D+ceil(BigInt(j)*D,M));
                ub+=mul(k,min(power,caps[j]));
                power=mul(power,v);
            }
            let last=min(power,caps[m]);
            const W=A2-2n*R*lo/M;
            ub+=min(mul(N*t,I)+gain(last,W,R),I+gain(last+I,W,R));
            tested++;
            if(ub*100n<99n*D){
                largest=max(largest,ub);
                return true;
            }
            if(lev===0 || hi-lo<=1n)return false;
            const mid=(hi+lo)/2n;
            return band(lo,mid,lev-1) && band(mid,hi,lev-1);
        }
        if(band(0n,end,level<4?1:level<7?4:6)){
            high=max(high,largest);accepted++;return;
        }
        if(level>=16)throw Error([n,a,c,w,A,I,end].map(String).join(" "));
        const q=w/2n;check(q*2n===w);
        for(const x of [a,a+q])for(const y of [c,c+q])box(x,y,q,level+1);
    }
    box(0n,0n,width,0);
    check(100n*high<99n*D && (outside+accepted)%3===1);
    console.log(n,outside,accepted,deep,tested,String(high));
}
for(let n=4;n<=16;n++)cover(n);

const a=1001n,b=1000n;
check((64n*10n*a**3n)**4n < 11n**4n*3n**15n*b**12n);
check(27n**5n*(5n*a)**4n<100n**5n*b**4n);
check((64n*3n*a**3n)**4n*73n**15n < 300n**15n*b**12n);
check(625n*3n*a**4n < 2n*4n**5n*b**4n);
console.log("Concentration scale 1001/1000");
for(let n=4;n<=16;n++)cover(n,D*a/b);
