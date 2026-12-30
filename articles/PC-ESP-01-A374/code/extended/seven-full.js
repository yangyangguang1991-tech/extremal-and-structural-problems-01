const N = 7, lim = 1 << N, inv = Array(101).fill(0),
      gcd = (a, b) => b ? gcd(b, a % b) : a;
for (let x = 1; x < 101; x++)
  for (let y = 1; y < 101; y++)
    if (x * y % 101 === 1) {
      inv[x] = y;
      break;
    }
function rank(A, s) {
  A = A.map(x => x.slice());
  let r = 0;
  for (let c = 0; c < s; c++) {
    let p = r;
    while (p < A.length && !A[p][c])
      p++;
    if (p === A.length)
      continue;
    [A[p], A[r]] = [ A[r], A[p] ];
    let v = inv[A[r][c]];
    for (let i = r + 1; i < A.length; i++)
      if (A[i][c]) {
        let t = A[i][c] * v % 101;
        for (let j = c; j < s; j++)
          A[i][j] = (A[i][j] - t * A[r][j] + 10100) % 101;
      }
    if (++r === s)
      break;
  }
  return r
}
const bits = Array.from(
    {length : lim}, (_, m) => Array.from({length : N}, (_, i) => (m >> i) & 1));
const cmp = (a, b) => {
  for (let i = 0; i < Math.min(a.length, b.length); i++)
    if (a[i] !== b[i])
      return a[i] - b[i];
  return a.length - b.length
};
function fullkey(k, T, R) {
  let best = null;
  for (let f = 0; f < 2; f++) {
    let Q = f ? T.map(t => t.map(x => t[t.length - 1] - x).reverse()) : T,
        rr = f ? R.map(z => z.map((x, i) => T[i].at(-1) - x)) : R,
        kk = f ? T.reduce((v, t) => v + t.at(-1), 0) - k : k;
    let n = Q.length,
        P = Array.from({length : n}, (_, i) => i)
                .sort((i, j) => Q[i].length - Q[j].length || cmp(Q[i], Q[j])),
        gs = [];
    for (let l = 0; l < n;) {
      let h = l + 1;
      while (h < n && cmp(Q[P[l]], Q[P[h]]) === 0)
        h++;
      gs.push([ l, h ]);
      l = h;
    }
    function rec(t) {
      if (t === gs.length) {
        let L = [ n, kk ];
        for (let i of P)
          L.push(Q[i].length - 1, ...Q[i].slice(1));
        L.push(rr.length, ...rr.map(z => P.map(i => z[i])).sort(cmp).flat());
        if (best === null || cmp(L, best) < 0)
          best = L;
        return
      }
      let [l, h] = gs[t];
      function perm(j) {
        if (j === h) {
          rec(t + 1);
          return
        }
        for (let i = j; i < h; i++) {
          [P[i], P[j]] = [ P[j], P[i] ];
          perm(j + 1);
          [P[i], P[j]] = [ P[j], P[i] ];
        }
      }
      perm(l);
    }
    rec(0);
  }
  return best;
}
function partitions(a, k, rows, out) {
  const cols = a.map(
            (_, i) => rows.reduce((m, b, j) => m + (((b >> i) & 1) << j), 0)),
        parts = [];
  function rec(i) {
    if (i === N) {
      if (parts.length === N)
        return;
      const cs = parts.map(
          p => p.slice().sort(
              (i, j) => cols[i] === cols[j]
                            ? 0
                            : ((cols[i] & cols[j]) === cols[j] ? -1 : 1)));
      const T = cs.map(p => {
        let s = 0;
        return [ 0, ...p.map(i => s += a[i]) ]
      });
      const R = rows.map(
          b => cs.map(p => p.reduce((z, i) => z + (((b >> i) & 1) * a[i]), 0)));
      if (R.some(x => x.reduce((x, y) => x + y, 0) !== k))
        throw Error('level');
      let h = fullkey(k, T, R), key = h.join(' ');
      out.set(key, cs.map(p => p.length).sort((x, y) => x - y).join(','));
      return
    }
    for (let p of parts) {
      if (p.every(j => (cols[i] & cols[j]) === cols[i] ||
                       (cols[i] & cols[j]) === cols[j])) {
        p.push(i);
        rec(i + 1);
        p.pop();
      }
    }
    parts.push([ i ]);
    rec(i + 1);
    parts.pop();
  }
  rec(0);
}
let layers = 0, mixedSource = 0, mixedCount = 0, census = {}, allkeys = [],
    binarykeys = [], totalPairSub = 0, totalOrbits = 0;
const start = Date.now();
function plane(a, k, rows) {
  const m = rows.length;
  if (m > 35)
    throw Error("width");
  const idx = new Map(rows.map((v, i) => [v, i])),
        powers = rows.map((_, i) => 2 ** i);
  const ctx = [];
  // Adjacent equal-weight transpositions plus full reflection generate the
  // exact physical layer stabilizer.
  function gen(map) {
    let chunk = [];
    for (let j = 0; j < Math.ceil(m / 8); j++) {
      let t = new Float64Array(256);
      for (let x = 1; x < 256; x++) {
        let b = Math.clz32(x & -x) ^ 31;
        let i = j * 8 + b;
        t[x] = t[x & (x - 1)] + (i < m ? powers[map[i]] : 0);
      }
      chunk.push(t);
    }
    ctx.push(chunk);
  }
  for (let i = 0; i < N - 1; i++)
    if (a[i] === a[i + 1])
      gen(rows.map(
          b => idx.get(b ^ ((((b >> i) ^ (b >> (i + 1))) & 1) * (3 << i)))));
  if (2 * k === a.reduce((x, y) => x + y, 0))
    gen(rows.map(b => idx.get(b ^ (lim - 1))));
  function apply(x, T) {
    const low = x >>> 0;
    return (T[0]?.[low & 255] || 0) + (T[1]?.[(low >>> 8) & 255] || 0) +
           (T[2]?.[(low >>> 16) & 255] || 0) +
           (T[3]?.[(low >>> 24) & 255] || 0) +
           (T[4]?.[Math.floor(x / 4294967296) & 255] || 0) +
           (T[5]?.[Math.floor(x / 1099511627776) & 255] || 0);
  }
  const seen = new Set(), pairs = new Set(), out = new Map();
  function test(x) {
    totalPairSub++;
    if (seen.has(x))
      return;
    let q = [ x ];
    seen.add(x);
    let min = x;
    for (let t = 0; t < q.length; t++) {
      for (let G of ctx) {
        const y = apply(q[t], G);
        if (!seen.has(y)) {
          seen.add(y);
          q.push(y);
          if (y < min)
            min = y;
        }
      }
    }
    totalOrbits++;
    let L = [];
    for (let i = 0; i < m; i++)
      if (Math.floor(min / powers[i]) % 2)
        L.push(rows[i]);
    if (L.length !== 7)
      throw Error('subset size');
    if (rank(L.map(b => bits[b]), N) !== N)
      return;
    binarykeys.push(fullkey(k, a.map(x => [0, x]),
                            L.map(b => a.map((x, i) => x * ((b >> i) & 1))))
                        .join(' '));
    const before = out.size;
    partitions(a, k, L, out);
    if (out.size > before)
      mixedSource++;
  }
  const good = rows.map((_, i) => i);
  function choose(h, left, x) {
    if (!left) {
      test(x);
      return
    }
    for (let i = h; i + left <= good.length; i++)
      choose(i + 1, left - 1, x + powers[good[i]]);
  }
  choose(0, 7, 0);
  for (let [key, p] of out) {
    census[p] = (census[p] || 0) + 1;
    allkeys.push(key);
  }
  mixedCount += out.size;
}
let A = [];
function search(lo) {
  if (A.length < N) {
    for (let x = lo; x <= 14; x++) {
      A.push(x);
      search(x);
      A.pop();
    }
    return;
  }
  let W = A.reduce((x, y) => x + y, 0);
  if (W < 7 || W > 64 || A[6] > Math.floor(W / 2) || W - 32 > Math.floor(W / 2))
    return;
  if (A.reduce(gcd, 0) !== 1)
    return;
  let weights = Array(lim).fill(0);
  for (let b = 1; b < lim; b++) {
    let bit = b & -b;
    weights[b] = weights[b ^ bit] + A[Math.clz32(bit) ^ 31];
  }
  for (let k = Math.max(A[6], W - 32); k <= Math.floor(W / 2); k++) {
    let rows = [];
    for (let b = 0; b < lim; b++)
      if (weights[b] === k)
        rows.push(b);
    if (rows.length < 7 || rank(rows.map(b => bits[b]), N) !== N)
      continue;
    layers++;
    plane(A.slice(), k, rows);
    if (layers % 50 === 0)
      console.log('PROGRESS', layers, mixedCount, totalPairSub, totalOrbits,
                  Date.now() - start);
  }
}
search(1);
if (new Set(allkeys).size !== allkeys.length)
  throw Error('cross plane duplicates');
const crypto = require('crypto');
allkeys.sort((a, b) => cmp(a.split(' ').map(Number), b.split(' ').map(Number)));
binarykeys.sort((a, b) =>
                    cmp(a.split(' ').map(Number), b.split(' ').map(Number)));
if (new Set(binarykeys).size !== binarykeys.length)
  throw Error('binary dup');
if (process.env.EMIT) {
  console.log('BEGIN_MIXED');
  for (let x of allkeys)
    console.log(x + ' ');
  console.log('BEGIN_BINARY');
  for (let x of binarykeys)
    console.log(x + ' ');
  console.log('END_KEYS');
}
console.log(JSON.stringify({
  binaryCount : binarykeys.length,
  binaryHash : crypto.createHash('sha256')
                   .update(binarykeys.map(k => k + ' \n').join(''))
                   .digest('hex'),
  layers,
  mixedSource,
  mixedCount,
  census,
  totalPairSub,
  totalOrbits,
  hash : crypto.createHash('sha256')
             .update(allkeys.map(k => k + ' \n').join(''))
             .digest('hex'),
  ms : Date.now() - start
}));
