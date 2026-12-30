'use strict';
// Independent piecewise-linear dual search. All products are integers.
const ok=require('node:assert/strict'), M=100000000, goal=95000000;
function gcd(x,y){while(y){let z=x%y;x=y;y=z}return x}
function ceil(x,y){let q=Math.ceil(x/y);ok((q-1)*y<x&&q*y>=x);return q}
let visits=0,tests=0,dep=[0,0,0],len=0,prices=0;
for(let q=8;q<=4096;q+=2){
    const xs=[],w=new Int32Array(q),inverse=new Int32Array(q),b=Math.floor(M/(3*q));
    for(let x=1;2*x<q;x+=2)if(gcd(x,q)===1){
        xs.push(x);
        w[x]=ceil(M,x)+ceil(5*M*x,2*q*q);
        let t=1;
        while((t*x)%q!==1)t+=2;
        ok(t<q);inverse[x]=t;
    }
    function weight(x,y){let h=(inverse[x]*y)%q;return w[Math.min(h,q-h)]}
    let reached=0;
    function go(limit,total,set){
        visits++;
        let k=set.length;
        ok(k<3);
        reached=Math.max(reached,k);
        for(const x of xs){
            if(x>=limit||x>total)break;
            tests++;
            let rem=total-x;
            let fixed=0;
            for(const y of set)fixed+=weight(x,y);
            let bound=fixed+b*rem;
            let items=[];
            for(const y of xs){
                if(y>=x)break;
                let rate=weight(x,y);
                if(rate>b*y){bound+=rate-b*y;items.push([rate,y])}
            }
            if(bound<goal)continue;
            // A fractional knapsack optimum is attained at a slope break or b.
            let pass=true;
            for(const [num,den] of items){
                let val=fixed*den+num*rem;
                prices++;
                for(const [price,y] of items)val+=Math.max(0,price*den-num*y);
                ok(Number.isSafeInteger(val));
                if(val<goal*den){pass=false;break}
            }
            if(pass)go(x,rem,[...set,x]);
        }
    }
    go(q, q, []);
    dep[reached]++;len++;
}
ok.equal(len,2045);
ok.deepEqual(dep,[1172,547,326]);
ok.equal(visits,4030);ok.equal(tests,1780419);
console.log(JSON.stringify({moduli:len,visits,tests,dep,prices}));
