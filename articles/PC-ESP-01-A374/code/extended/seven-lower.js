const fs = require('fs'), crypto = require('crypto'), N = 7, bin = 1 << N;
function rankExact(M, n) { // integer elimination with per-row gcd
  let A = M.map(x => x.slice()), r = 0,
      g = (a, b) => b ? g(b, a % b) : Math.abs(a);
  for (let j = 0; j < n && r < A.length; j++) {
    let p = r;
    while (p < A.length && !A[p][j])
      p++;
    if (p === A.length)
      continue;
    [A[r], A[p]] = [ A[p], A[r] ];
    for (let i = r + 1; i < A.length; i++)
      if (A[i][j]) {
        let u = A[r][j], v = A[i][j], h = g(u, v);
        u /= h;
        v /= h;
        for (let l = j; l < n; l++)
          A[i][l] = u * A[i][l] - v * A[r][l];
        let d = 0;
        for (let l = j + 1; l < n; l++)
          d = g(d, A[i][l]);
        if (d > 1)
          for (let l = j + 1; l < n; l++)
            A[i][l] /= d;
      }
    r++;
  }
  return r;
}

const comp = (a, b) => {
  for (let i = 0; i < Math.min(a.length, b.length); i++)
    if (a[i] !== b[i])
      return a[i] - b[i];
  return a.length - b.length
};
const tsort = (a, b) => a.length - b.length || comp(a, b);
const key =
    (k, T) => [T.length, k, ...T.flatMap(t => [t.length - 1, ...t.slice(1)])];
function ref(k, T) {
  return [
    T.reduce((s, t) => s + t.at(-1), 0) - k,
    T.map(t => t.map(x => t.at(-1) - x).reverse()).sort(tsort)
  ];
}
function canonPlane(k, T) {
  T = T.slice().sort(tsort);
  let [l, U] = ref(k, T), p = key(k, T), q = key(l, U);
  return comp(p, q) <= 0 ? p : q;
}

function parse(p) {
  let n = p[0], k = p[1], u = 2, T = [];
  for (let i = 0; i < n; i++) {
    let r = p[u++];
    T.push([ 0, ...p.slice(u, u + r) ]);
    u += r;
  }
  return [ k, T ];
}
function product(T, i = 0, R = [], out = []) {
  if (i === T.length) {
    out.push(R.slice());
    return out;
  }
  for (let x of T[i]) {
    R.push(x);
    product(T, i + 1, R, out);
    R.pop()
  }
  return out;
}
function combinations(L, n, fn) {
  let C = [];
  function rec(i, left) {
    if (!left) {
      fn(C);
      return
    }
    for (let j = i; j + left <= L.length; j++) {
      C.push(L[j]);
      rec(j + 1, left - 1);
      C.pop()
    }
  }
  rec(0, n);
}
const file = process.argv[2] || 'seven-planes.txt',
      planes = fs.readFileSync(file, 'utf8')
                   .trim()
                   .split('\n')
                   .map(l => l.trim().split(/\s+/).map(Number));
let globalG = Array.from({length : 8}, () => []),
    globalR = Array.from({length : 8}, () => []), rawRows = 0, rankTests = 0;
for (let p of planes) {
  let [k, T] = parse(p), n = T.length,
          s = T.reduce((x, t) => x + t.length - 1, 0), words = product(T),
          C = words.filter(z => z.reduce((x, y) => x + y, 0) === k),
          gap = new Map();
  for (let z of words)
    for (let i = 0; i < n; i++) {
      let t = z[i] + k - z.reduce((a, b) => a + b, 0);
      if (t > 0 && t < T[i].at(-1) && !T[i].includes(t)) {
        let w = z.slice();
        w[i] = t;
        gap.set(w.join(','), w);
      }
    }
  let G = Array.from(gap.values()), L = [...C, ...G ].sort(comp),
      ids = new Map(L.map((z, i) => [z.join(','), i])),
      ci = C.map(z => ids.get(z.join(','))),
      gi = G.map(z => ids.get(z.join(',')));
  let A =
      L.map(z => T.flatMap((t, i) => t.slice(1).map(x => Number(x === z[i]))));
  if (rankExact(ci.map(i => A[i]), s) !== s)
    throw Error('rank');
  const maps = [];
  for (let i = 0; i < n - 1; i++)
    if (comp(T[i], T[i + 1]) === 0) {
      maps.push(L.map(z => {
        let b = z.slice();
        [b[i], b[i + 1]] = [ b[i + 1], b[i] ];
        return ids.get(b.join(','));
      }));
    }
  let [k2, T2] = ref(k, T);
  if (k2 === k && T2.every((t, i) => comp(t, T[i]) === 0)) {
    let U = T.map(t => t.map(x => t.at(-1) - x).reverse()),
        I = Array.from({length : n}, (_, i) => i)
                .sort((i, j) => tsort(U[i], U[j]));
    maps.push(L.map(z => ids.get(I.map(i => T[i].at(-1) - z[i]).join(','))));
  }
  // Alphabet indices <256, fixed-width code points give numeric lexicographic
  // order.
  const code = R => String.fromCharCode(...R),
        uncode = x => Array.from(x, c => c.charCodeAt(0)),
        raw = Array.from({length : 8}, () => new Set());
  for (let c = s; c <= Math.min(7, C.length); c++)
    combinations(ci, c, sel => {
      rankTests++;
      if (rankExact(sel.map(i => A[i]), s) !== s)
        return;
      for (let g = 0; g <= Math.min(7 - c, G.length); g++)
        combinations(gi, g, gs => {
          let R = [...sel, ...gs ].sort((a, b) => a - b), h = R.length;
          function expand(i, left, Z, V) {
            if (i === h) {
              if (!left) {
                raw[V].add(code(Z));
                rawRows++;
              }
              return;
            }
            for (let m = 1; m <= left - (h - i - 1); m++) {
              for (let q = 0; q < m; q++)
                Z.push(R[i]);
              expand(i + 1, left - m, Z, V);
              Z.length -= m;
            }
          }
          for (let V = h; V <= 7; V++)
            expand(0, V, [], V);
        });
    });
  for (let v = s; v <= 7; v++)
    while (raw[v].size) {
      const x = raw[v].values().next().value;
      raw[v].delete(x);
      let Q = [ x ], min = x;
      for (let q = 0; q < Q.length; q++) {
        let R = uncode(Q[q]);
        for (let M of maps) {
          let y = code(R.map(i => M[i]).sort((a, b) => a - b));
          if (raw[v].delete(y)) {
            Q.push(y);
            if (y < min)
              min = y;
          }
        }
      }
      let Z = uncode(min), K = [...p, v, ...Z.flatMap(i => L[i]) ].join(' ');
      globalR[v].push(K);
      if (new Set(Z).size === v)
        globalG[v].push(K);
    }
}
function hash(S) {
  S.sort((a, b) => comp(a.split(' ').map(Number), b.split(' ').map(Number)));
  if (new Set(S).size !== S.length)
    throw Error('dup');
  return crypto.createHash('sha256')
      .update(S.map(x => x + ' \n').join(''))
      .digest('hex');
}
for (let v = 2; v <= 7; v++) {
  console.log(JSON.stringify({
    v,
    genuine : globalG[v].length,
    retained : globalR[v].length,
    genuineHash : hash(globalG[v]),
    retainedHash : hash(globalR[v])
  }));
}
console.log(JSON.stringify({planes : planes.length, rawRows, rankTests}));
if (process.env.EMIT) {
  for (let [marker, S] of [[ 'GENUINE', globalG[7] ],
                           [ 'RETAINED', globalR[7] ]]) {
    console.log('BEGIN_' + marker);
    for (let x of S)
      console.log(x + ' ');
  }
  console.log('END_KEYS');
}
