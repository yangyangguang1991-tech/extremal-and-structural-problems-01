// Exact plane census, fixed Alice (2,8), Bob eight active binary (s=8)
// Usage: node - [first_min] [first_max] [bound] e.g. 1 32 32.
// Determinant bounds: H7=32 and H8=76 for binary matrices; all primitive
// normals included.
const lo = +process.argv[2] || 1, hi = +process.argv[3] || 32,
      bound = +process.argv[4] || 32;
const S = Array.from({length : 8}, () => new Uint16Array(128));
const head = new Int16Array(225), next = new Int16Array(128),
      cnt = new Uint8Array(225), a = new Int16Array(8);
const inv = new Int16Array(101);
inv[1] = 1;
for (let i = 2; i < 101; i++)
  inv[i] = (101 - Math.floor(101 / i) * inv[101 % i] % 101) % 101;
const r2 = new Uint16Array(8), M = new Int16Array(64), used = new Uint8Array(8),
      row = new Int16Array(8);
function fullrank(u, v) {
  r2.fill(0);
  let rank = 0;
  for (let b = 0; b < 2; b++) {
    for (let i = b ? v : u; i >= 0; i = next[i]) {
      let x = i | (b << 7);
      while (x) {
        let k = 31 - Math.clz32(x);
        if (r2[k])
          x ^= r2[k];
        else {
          r2[k] = x;
          rank++;
          break;
        }
      }
      if (rank === 8)
        return true;
    }
  }
  // GF101 full rank iff true rational rank8 since every 8x8 binary det abs<=76.
  used.fill(0);
  rank = 0;
  for (let b = 0; b < 2; b++)
    for (let i = b ? v : u; i >= 0; i = next[i]) {
      let x = i | (b << 7);
      for (let j = 0; j < 8; j++)
        row[j] = (x >> j) & 1;
      for (let j = 0; j < 8; j++) {
        let z = row[j];
        if (!z)
          continue;
        if (used[j]) {
          for (let k = j + 1; k < 8; k++)
            row[k] = (row[k] + 101 - z * M[j * 8 + k] % 101) % 101;
        } else {
          let zinv = inv[z];
          for (let k = j; k < 8; k++)
            M[j * 8 + k] = row[k] * zinv % 101;
          used[j] = 1;
          if (++rank === 8)
            return true;
          break;
        }
      }
    }
  return false;
}
function gcd(a, b) {
  while (b) {
    let t = a % b;
    a = b;
    b = t
  }
  return a
}
let profiles = 0, primitive = 0, candidates = 0, planes = 0, totalC = 0;
const output = [];
function end(sum, g) {
  head.fill(-1, 0, sum + 1);
  cnt.fill(0, 0, sum + 1);
  let sp = S[7];
  for (let m = 0; m < 128; m++) {
    let j = sp[m];
    next[m] = head[j];
    head[j] = m;
    cnt[j]++
  }
  for (let w = a[6]; w <= bound && sum + w <= 152; w++) {
    profiles++;
    if (gcd(g, w) !== 1)
      continue;
    primitive++;
    a[7] = w;
    let W = sum + w, kl = Math.max(w, W - 76), ku = Math.min(76, W >> 1, sum);
    for (let k = kl; k <= ku; k++) {
      if (!cnt[k] || !cnt[k - w] || cnt[k] + cnt[k - w] < 8)
        continue;
      candidates++;
      if (fullrank(head[k], head[k - w])) {
        planes++;
        totalC += cnt[k] + cnt[k - w];
        output.push([ k, ...a, cnt[k] + cnt[k - w] ])
      }
    }
  }
}
function rec(d, sum, g) {
  if (d === 7) {
    end(sum, g);
    return
  }
  let l = d ? a[d - 1] : lo,
      h = d ? Math.min(bound, Math.floor((152 - sum) / (8 - d)))
            : Math.min(hi, bound, 19);
  let n = 1 << d;
  for (let w = l; w <= h; w++) {
    a[d] = w;
    for (let i = 0; i < n; i++) {
      S[d + 1][i] = S[d][i];
      S[d + 1][i + n] = S[d][i] + w;
    }
    rec(d + 1, sum + w, gcd(g, w));
  }
}
const t = Date.now;
for (let f = lo; f <= Math.min(hi, bound, 19); f++) {
  a[0] = f;
  S[1][1] = f;
  rec(1, f, f);
  console.error(JSON.stringify({
    f,
    profiles,
    primitive,
    candidates,
    planes,
    totalC,
    elapsed : Date.now()
  }));
}
output.sort((a, b) => {
  for (let i = 0; i < a.length; i++)
    if (a[i] !== b[i])
      return a[i] - b[i];
  return 0
});
console.log(JSON.stringify(
    {lo, hi, bound, profiles, primitive, candidates, planes, totalC, output}));