"use strict";
// Integer comparisons for the high-degree bound. No modules or binary floats.
const D=10n**64n, N=10n**22n, T=10n**11n, MILLION=10n**6n;
function run(label, ...tests) {
    const bad=tests.findIndex(x=>x!==true);
    if (bad>=0) throw Error(label+" failed at comparison "+(bad+1));
    console.log(label,tests.length,"integer checks passed");
}
function ceil(a,b){if(a<0n||b<=0n)throw Error("division");return (a+b-1n)/b}
// For 0 <= x <= 100 sum through term 480, rounding each term outwards.
// Successive terms past that point have ratio less than one half.
function exp(a,b=1n) {
    if (a<0n) return ceil(D*D,series(-a,b)[0]);
    return series(a,b)[1];
}
function series(a,b){
    if(a<0n||b<=0n||a>100n*b)throw Error("exponential range");
    let lo=D,hi=D,s=D,t=D;
    for(let j=1n;j<=480n;j++){
        lo=lo*a/(j*b);hi=ceil(hi*a,j*b);
        s+=lo;t+=hi;
    }
    return [s,t+hi];
}
run("derivatives",
    T*T===N,651n*32n<T,
    exp(1n)<3n*D,
    exp(1104n**2n,1000n**2n)<4n*D,
    90n*(N-1n)<91n*(N-2n),
    9n*(N-2n)>8n*(N-1n),
    // 3/T + 4N/(10^6 m .08^2) < .001
    1000n*(3n*MILLION*(N-1n)*64n+40000n*N*T)<T*MILLION*(N-1n)*64n,
    3000n*exp(-9n)<D);
run("products",
    144n*(N-1n)>121n*T*T,
    100n*(640n**2n-100n)>72n*640n**2n,
    100n*(640n**2n-200n)>44n*640n**2n,
    51n*exp(-99n)*10n**20n<D,
    2n*N*5n*500n**2n<3n*MILLION*(N-1n),
    12n*500n*5n>7n*8n*512n,
    exp(-79n,5n)*(65n*7n+25n)*100000n<D*49n);
run("gaussian",
    2n*103n*D+240n*exp(-1n,2n)<354n*D,
    1254n**2n*7n>11n*10n**6n,
    10102n**2n*98n>100n*10000n**2n,
    1254n*102n*98n+2n*10n**7n<34n*98n*10000n,
    734n*98n+2500n<770n*98n,
    12n*1000n<9n*3n*(500n-12n),
    12n*1000n<25n*(500n-12n));
const U=T-12n*640n;
run("normalized",
    12n*640n*10n**8n<8n*T,
    12n*640n**3n*1000n<11n*3n*U,
    12n*640n*10n**7n<U,
    98n*(T+12n*640n)<100n*T,
    3n*exp(24n)<T*D,
    7000001n*exp(11n,1000n)<7100000n*D,
    24n*49n**2n-220n>57000n,
    49n>6n*8n,
    2n*10000n*exp(-57n,10n)<12n*6n*D,
    1000n*(T-12n*640n)>998n*T,
    23989n*8n*49n**2n>90000n*5n*1000n,
    100000n*exp(-223n,100n)<23n*498n*D,
    7100n*T+2300n*T+30000n<9500n*T,
    6n*12n*640n*100n<5n*T,
    1000n*exp(12n*100n**3n,3n*(T-1200n))<1002n*D,
    1200n*1000000n<T-1200n,
    600n*(T+12n*640n)<640n*T,
    185n**2n*600n>20n*1000n**2n,
    1003n*9n<23n*400n,
    1002n*700001n<710n*1000000n);
run("endpoint",
    11n*100n*exp(-54n,11n)<9n*D,
    65n*N*101n**2n*1000n<104n*640n*(N-1n)*100n**2n,
    65n*5n*N*101n**2n*100n<52n*640n*(N-1n)*100n**2n,
    1500n*exp(-197n,3n)*10n**20n<D,
    10201n*N<10400n*(N-1n),
    10n**5n*5n*104n*1000n<T,
    100n*exp(-1n,25n)<97n*D,
    7n*exp(34n,100n)<10n*D,
    14n*exp(-36n,100n)<10n*D,
    280n**2n<9n*97n**2n,
    55n*(N-1n)**2n<64n*(N-3n)**2n,
    9n*55n**10n*5n<100n**10n,
    49n*(N-1n)**2n<100n*(N-3n)**2n);
const K=510000n, W=200000000n, G=51n*(N/10n**10n);
run("linear",
    K*(2n*N/MILLION-W)>N-1n,
    K+2n+N/W<=G,
    100n*exp(K*K*W+2n*(K+3n)*G,N)<102n*D,
    102n*(2n*K+1n)*(2n*G+2n+K+2n)*10000n<54n*200n*N,
    102n*K*K*W*100n<54n*N,
    64n>30n,
    8n*exp(-1n)<3n*D,
    35n*64n>16n*100n,
    80n**2n>5n*35n**2n,
    4n*36n<6n*25n,
    9n*36n<16n*25n,
    48n-7n*5n===13n,
    7n*22n*100n<=55n*10n*7n*4n,
    55n**2n<6n*6n*100n,
    13n*(94n*7n)**2n*64n*100n>48n*8n*35n*(100n*15n)**2n,
    2n*N/MILLION>10n,1000n*exp(-9n)<D,
    10000n>64n*(54n+64n));
