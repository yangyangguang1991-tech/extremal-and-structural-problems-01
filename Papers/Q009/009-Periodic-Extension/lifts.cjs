"use strict";
// Spot checks of the increment lemma by exact binomial transforms.
// Signed top indices are essential when the third direction crosses column 0.
const assert = require("node:assert/strict");
const mod = (x, b) => ((x % b) + b) % b;
function bin(n, k) {
    let y = 1n;
    for (let r = 1; r <= k; r++) y = y * BigInt(n + 1 - r) / BigInt(r);
    return y;
}
function check(p, e, R, degree) {
    const b = p ** e;
    const v = Array.from({length:R}, (_, k) => (k ** 3 + 7 * k + 1) % b);
    const cache = new Map();
    function top(a) {
        if (!cache.has(a)) {
            cache.set(a, BigInt(v[mod(a, R)] + v[mod(a + 1, R)]) + bin(a, degree));
        }
        return cache.get(a);
    }
    function cell(i, j) {
        let y = 0n, coeff = 1n;
        for (let k = 0; k <= i; k++) {
            y += coeff * top(j + k);
            coeff = coeff * BigInt(i - k) / BigInt(k + 1);
        }
        return Number(y % BigInt(b));
    }
    let count = 0;
    for (let h = 0; h <= e; h++) {
        const modulus = p ** Math.min(e, h + 1);
        for (const u of [1, 2]) {
            const T = u * (p ** h), H = degree * R * T;
            for (const [i, j] of [[0, 1], [1, -3], [4, 2], [11, -19]]) {
                const base = cell(i, j);
                const across = cell(i, j + H) - base;
                const down = cell(i + H, j) - base;
                const diagonal = cell(i + H, j - H) - base;
                const scale = (2 ** i) * R * T;
                assert.equal(mod(across - scale, modulus), 0);
                assert.equal(mod(2 * down - scale, modulus), 0);
                assert.equal(mod(2 * diagonal + scale, modulus), 0);
                count += 3;
            }
        }
    }
    console.log("p=" + p + " e=" + e + " R=" + R + " K=" + degree + " congruences=" + count);
}
for (const spec of [[3,2,8,1], [3,2,8,3], [3,2,8,9], [3,1,26,9],
                    [5,2,4,5], [5,1,24,25], [7,1,6,7]]) check(...spec);
