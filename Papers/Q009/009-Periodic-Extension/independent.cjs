"use strict";
// Run with Node.js. No packages and no files are read.
const assert = require("node:assert/strict");
const mod = (v, b) => ((v % b) + b) % b;
function coeffs(n, b) {
    // Exact binomial coefficients, reduced only after the integer divisions.
    let term = 1n;
    const ans = new Uint16Array(n + 1);
    for (let k = 0; k <= n; k++) {
        ans[k] = Number(term % BigInt(b));
        term = term * BigInt(n - k) / BigInt(k + 1);
    }
    return ans;
}
function derivative(u, n, b) {
    const c = coeffs(n, b);
    return u.map((_, a) => {
        let y = 0;
        for (let k = 0; k <= n; k++) y += c[k] * u[(a + k) % u.length];
        return y % b;
    });
}
function solve(parts, P) {
    // The word 2,0,1 has U_j = 2,-1,-1 on the first three indices.
    // Vanishing alternating sum fixes U_3=2, and all other letters are zero.
    const m = parts.reduce((v, [b]) => v * b, 1);
    const lifts = parts.map(([b, R]) => {
        const u = Array(R).fill(0);
        u.splice(0, 4, 2, b - 1, b - 1, 2);
        const rows = [];
        let a = 1, c = 0;
        for (let i = 0; i <= P; i++) {
            const w = derivative(u, i, b);
            rows.push([w, a, c]);
            c = (2 * c + a) % b;
            a = 2 * a % b;
        }
        assert.deepEqual(rows[0], rows[P]);
        return rows;
    });
    // Recover the unique common representative by exhaustive search.
    const points = Array.from({length: P}, (_, i) => {
        const line = new Uint16Array(P);
        for (let j = 0; j < P; j++) {
            const want = parts.map(([b, R], k) => {
                const [w, a, c] = lifts[k][i];
                return (w[j % R] + a * j + c) % b;
            });
            let v = 0;
            while (v < m && !parts.every(([b], k) => v % b === want[k])) v++;
            assert.ok(v < m);
            line[j] = v;
        }
        return line;
    });
    assert.deepEqual(Array.from(points[0].slice(0, 3)), [2, 0, 1]);
    function histogram(i, j, n) {
        const h = new Int32Array(m);
        for (let t = 0; t < n; t++) {
            const line = points[(i + t) % P];
            for (let k = 0; k < n - t; k++) h[line[mod(j + k, P)]]++;
        }
        return Array.from(h, x => m * x - n * (n + 1) / 2);
    }
    for (const [i, j] of [[0, 0], [3, -1], [P - 1, 1 - P]]) {
        for (const n of [0, 1, 3, 5, P - 1, P]) {
            const d = histogram(i, j, n);
            assert.deepEqual(d, histogram(i, j, n + P));
            if (n === P - 1 || n === P) assert.ok(d.every(x => x === 0));
        }
    }
    console.log("Binomial convolution, translated triangles: m=" + m + ", P=" + P);
}
function direct(m, R) {
    // Seed from Lin's coordinate rule. Compute the long triangle explicitly.
    const n = (m + 1) * R;
    const f = new Uint16Array(n);
    for (let j = 0; j < n; j++) {
        const a = j % R, b = R - 1 - a;
        const seed = [a - b, b, -a][(2 * a + b) % 3];
        f[j] = mod(seed + j - a, m);
    }
    const h = new Uint32Array(m);
    const short = new Uint32Array(m);
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n - i; j++) {
            const x = f[j];
            h[x]++;
            if (i + j < R) short[x]++;
            if (j + 1 < n - i) f[j] = (x + f[j + 1]) % m;
        }
    }
    assert.ok(short.every(x => x === R * (R + 1) / (2 * m)));
    assert.ok(h.every(x => x === n * (n + 1) / (2 * m)));
    console.log("Full count: m=" + m + ", sides " + R + " and " + n +
                ", multiplicities " + short[0] + " and " + h[0]);
}
solve([[9, 8]], 72);
solve([[3, 8], [5, 4]], 120);
solve([[3, 8], [7, 6]], 168);
solve([[9, 8], [5, 4]], 360);
solve([[9, 8], [7, 6]], 504);
solve([[3, 8], [5, 4], [7, 6]], 840);
direct(17, 16);
direct(125, 124);
