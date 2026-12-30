"use strict";
/* Independent orbit enumeration for PC-ESP-01-A155.
   No input files, packages, recorded counts or imported search functions. */
function gcd(a, b) {
    a = Math.abs(a);
    b = Math.abs(b);
    while (b) [a,b] = [b, a % b];
    return a;
}

function enumerate(D, P, totals) {
    const B = (D + 1)*P + (D - 1)*(D - 1), C = 2*(P-D);
    const A = P < 5*D ? 10*(P + 2*D) : 70*D;
    const T = P < 5*D ? P + 9*D : 14*D;
    if (P < 5*D) {
        if (8*P*P - 31*P*D - 17*D*D - 35*P + 70*D - 35 > 0) return;
    } else if ((7*D - 5)*P > 31*D*D - 10*D + 5) return;
    ++totals[0];
    // Subtract the true integral minimum for each signed index.
    const f = (j,b) => 70*b*b - 2*(A - j*T)*b;
    const min = [];
    let slack = 35*B - 2*A*P + 2*T*C;
    for (let j = 0; j <= 4; ++j) {
        min[j] = 0;
        for (let v = 1; v <= D; ++v) min[j] = Math.min(min[j], f(j,v));
        slack -= (j ? 2 : 1)*min[j];
    }
    if (slack < 0) return;
    // For j >= 5 the minimum is zero. A single occurrence already costs f(j,1).
    let last = 4;
    while (last < C && f(last+1,1) <= slack) ++last;
    const options = [];
    for (let j=1; j<=last; ++j) {
        let values = [], pairs = [];
        for (let n=0; n<=D; ++n) {
            const cost = f(j,n) - (min[j] || 0);
            if (cost <= slack) values.push([n,cost]);
        }
        for (const [a,c] of values) for (const [b,d] of values) {
            if (c+d > slack) continue;
            const s = a+b, delta = a-b;
            pairs.push([c+d,s,j*s,2*(a*a + b*b),j*delta,j*j*s,j**3*delta,j**4*s]);
        }
        pairs.sort((a,b)=>a[0]-b[0]);
        options[j] = pairs;
    }
    function descend(j, count, cost, abs, sq, m1, m2, m3, m4) {
        if (count > D*(2*j+1) || count < 0 || abs < 0 || sq < 0) return;
        if (j) {
            for (const pair of options[j]) {
                if (pair[0] > cost) break;
                descend(j-1,count-pair[1],cost-pair[0],abs-pair[2],sq-pair[3],
                        m1+pair[4],m2+pair[5],m3+pair[6],m4+pair[7]);
            }
            return;
        }
        if (2*count*count > sq) return;
        if (f(0,count)-min[0] > cost) throw Error("Inconsistent residual budget");
        ++totals[1];
        if (Math.abs(m1) <= P-abs && Math.abs(m1) > abs) return;
        ++totals[2];
        const variance = P*m2 - m1*m1;
        const skew = P*P*m3 - m1*m1*m1;
        if (!(variance > 0 && Number.isSafeInteger(skew))) throw Error("Moment bounds");
        let g = gcd(variance, skew);
        if (g <= P) return;
        const high = BigInt(P)**3n*BigInt(m4) - BigInt(m1)**4n;
        g = gcd(g, Number(high % BigInt(g)));
        if (g <= P) return;
        ++totals[3];
        // Test only odd integers congruent to one modulo P.
        for (let d=1+(P%2 ? 2 : 1)*P; d<=g; d+=P%2 ? 2*P : P) {
            if (g%d === 0) throw Error("Candidate divisor " + [D,P,d]);
        }
    }
    descend(last,P,slack,C,B,0,0,0,0);
}
let main = [0,0,0,0], boundary = [0,0,0,0];
for (let D=1; D<=166; ++D) {
    for (let P=4*D+1; P<=829; ++P) {
        if (8*P >= 35*D) enumerate(D,P,main);
        else if (D<=64 && 8*P*P >= 31*P*D + 17*D*D) enumerate(D,P,boundary);
    }
}
console.log("Main", ...main);
console.log("Boundary", ...boundary);
console.log("No odd divisor of the required form.");
