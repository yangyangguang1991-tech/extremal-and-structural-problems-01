// Select three cube levels and an independent eight-subset modulo the
// stabilizer.
#include "common.hpp"

using namespace std;
using A = array<int, 6>;
using U = uint64_t;
using L = long long;
using Z = vector<int>;
int rk(vector<Z> M) {
  if (M.empty())
    return 0;
  int n = M.size(), m = M[0].size(), r = 0, prev = 1;
  for (int j = 0; j < m && r < n; j++) {
    int i = r;
    while (i < n && !M[i][j])
      i++;
    if (i == n)
      continue;
    swap(M[i], M[r]);
    int p = M[r][j];
    for (i = r + 1; i < n; i++) {
      for (int l = j + 1; l < m; l++) {
        L t = (L)M[i][l] * p - (L)M[i][j] * M[r][l];
        assert(t % prev == 0);
        M[i][l] = t / prev;
      }
      M[i][j] = 0;
    }
    prev = p;
    r++;
  }
  return r;
}
int inv(int x) {
  static int I[101] = {};
  if (!I[1]) {
    I[1] = 1;
    for (int i = 2; i < 101; i++)
      I[i] = 101 - 101 / i * I[101 % i] % 101;
  }
  return I[x];
}
struct Rank {
  int a[6][6]{};
  int r = 0;
  void add(int mask, int base) {
    int v[6];
    for (int j = 0; j < 6; j++)
      v[j] = ((mask >> j & 1) - (base >> j & 1) + 101) % 101;
    for (int j = 0; j < 6; j++)
      if (v[j]) {
        if (!a[j][j]) {
          int f = inv(v[j]);
          for (int k = j; k < 6; k++)
            a[j][k] = v[k] * f % 101;
          r++;
          return;
        }
        int t = v[j];
        for (int k = j; k < 6; k++)
          v[k] = (v[k] - t * a[j][k] % 101 + 101) % 101;
      }
  }
};
struct Op {
  U tab[8][256];
  U apply(U x) const {
    return tab[0][x & 255] | tab[1][x >> 8 & 255] | tab[2][x >> 16 & 255] |
           tab[3][x >> 24 & 255] | tab[4][x >> 32 & 255] |
           tab[5][x >> 40 & 255] | tab[6][x >> 48 & 255] | tab[7][x >> 56];
  }
};
U rev(U x) {
  x = ((x & 0x5555555555555555ULL) << 1) | ((x >> 1) & 0x5555555555555555ULL);
  x = ((x & 0x3333333333333333ULL) << 2) | ((x >> 2) & 0x3333333333333333ULL);
  x = ((x & 0x0F0F0F0F0F0F0F0FULL) << 4) | ((x >> 4) & 0x0F0F0F0F0F0F0F0FULL);
  return __builtin_bswap64(x);
}
bool lexless(U a, U b) { return a != b && (a & ((a ^ b) & -(a ^ b))); }
struct Sw {
  U left, right;
  int delta;
  U apply(U x) const {
    if (!delta)
      return rev(x);
    return (x & ~(left | right)) | ((x & left) << delta) |
           ((x & right) >> delta);
  }
};
struct Plane {
  A a;
  int k, t1, t2;
  U universe, grp[3];
  int n;
  vector<Sw> gens;
  vector<Op> ops;
  vector<int> cubes;
  vector<Z> rows;
  Plane(A aa, int kk, int tt1, int tt2, U x, U y, U z)
      : a(aa), k(kk), t1(tt1), t2(tt2), universe(x | y | z), grp{x, y, z} {
    n = __builtin_popcountll(universe);
    for (U m = universe; m; m &= m - 1) {
      int i = __builtin_ctzll(m);
      cubes.push_back(i);
      Z row = {-1};
      for (int j = 5; j >= 0; j--)
        row.push_back(i >> j & 1);
      row.push_back((y >> i) & 1);
      row.push_back((z >> i) & 1);
      rows.push_back(row);
    }
    bool flip =
        (2 * k == accumulate(a.begin(), a.end(), 0) + t2 && 2 * t1 == t2);
    for (int i = 0; i < 5; i++)
      if (a[i] == a[i + 1]) {
        int b = 4 - i;
        U L = 0, R = 0;
        for (int j = 0; j < 64; j++) {
          if ((j >> b & 3) == 1)
            L |= 1ULL << j;
          if ((j >> b & 3) == 2)
            R |= 1ULL << j;
        }
        gens.push_back({L, R, 1 << b});
      }
    if (flip)
      gens.push_back({0, 0, 0});
    // Small stabilizers use a lookup table. Larger ones are handled
    // recursively by less_image after the generator checks.
    A pi = {0, 1, 2, 3, 4, 5};
    do {
      bool ok = true;
      for (int i = 0; i < 6; i++)
        if (a[i] != a[pi[i]])
          ok = false;
      if (!ok)
        continue;
      for (int f = 0; f <= flip; f++) {
        if (!f && is_sorted(pi.begin(), pi.end()))
          continue;
        Op op{};
        for (int j = 0; j < 64; j++) {
          int p = 0;
          for (int i = 0; i < 6; i++)
            p |= (((j >> (5 - pi[i])) & 1) ^ f) << (5 - i);
          op.tab[j / 8][1 << (j % 8)] = 1ULL << p;
        }
        for (int b = 0; b < 8; b++)
          for (int m = 1; m < 256; m++)
            op.tab[b][m] = op.tab[b][m & (m - 1)] | op.tab[b][m & -m];
        ops.push_back(std::move(op));
        if (ops.size() > 20)
          return;
      }
    } while (next_permutation(pi.begin(), pi.end()));
  }
  bool canonical(U x) const {
    for (auto g : gens)
      if (lexless(g.apply(x), x))
        return false;
    for (auto &op : ops)
      if (lexless(op.apply(x), x))
        return false;
    return true;
  }
  int rankliteral(U x) const {
    vector<Z> M;
    for (U v = x; v; v &= v - 1) {
      int j = __builtin_ctzll(v);
      int i = lower_bound(cubes.begin(), cubes.end(), j) - cubes.begin();
      M.push_back(rows[i]);
    }
    return rk(M);
  }
  bool covered(U x) const {
    return (x & grp[0]) && (x & grp[1]) && (x & grp[2]);
  }
};
L choose[65][9];
L valid = 0;
// Every 8 by 8 binary minor has absolute value at most 76. Full
// rank modulo 101 is equivalent to full rank over the rationals.
// The constant column is redundant on a level with k > 0.
struct PrefixBasis {
  uint8_t echelon[8][8]{};
  bool insert(int x) {
    int row[8];
    for (int j = 0; j < 8; j++)
      row[j] = (x >> j) & 1;
    for (int j = 0; j < 8; j++) {
      int a = row[j];
      if (!a)
        continue;
      if (!echelon[j][j]) {
        int f = inv(a);
        for (int h = j; h < 8; h++)
          echelon[j][h] = (row[h] * f) % 101;
        return true;
      }
      for (int h = j + 1; h < 8; h++)
        row[h] = (101 + row[h] - (a * echelon[j][h]) % 101) % 101;
    }
    return false;
  }
};
int pc[64];
uint8_t labels[8];
// Given an ordered partition of interchangeable bit positions, choose the
// least image of the next row by sorting within those position classes.
// Each tie refines the partition independently. Test all tied refinements.
bool less_image(int d, int r, int rem, const array<uint8_t, 8> &G, int ng,
                bool flip) {
  if (d == r)
    return false;
  int best = 256, choice = 0;
  for (int j = 0; j < r; j++)
    if (rem >> j & 1) {
      int x = labels[j] ^ (flip ? 63 : 0), b = 0;
      for (int i = 0; i < ng; i++) {
        int g = G[i];
        b = (b << pc[g]) | ((1 << pc[g & x]) - 1);
      }
      if (b < best) {
        best = b;
        choice = 1 << j;
      } else if (b == best)
        choice |= 1 << j;
    }
  if (best < labels[d])
    return true;
  if (best > labels[d])
    return false;
  if (ng == 6) {
    array<int, 8> v{};
    int n = 0;
    for (int j = 0; j < r; j++)
      if (rem >> j & 1) {
        int x = labels[j] ^ (flip ? 63 : 0), b = 0;
        for (int i = 0; i < 6; i++)
          b = (b << 1) | bool(G[i] & x);
        v[n++] = b;
      }
    sort(v.begin(), v.begin() + n);
    for (int j = 0; j < n; j++) {
      if (v[j] < labels[d + j])
        return true;
      if (v[j] > labels[d + j])
        return false;
    }
    return false;
  }
  for (int q = choice; q; q &= q - 1) {
    int j = __builtin_ctz(q), x = labels[j] ^ (flip ? 63 : 0);
    array<uint8_t, 8> H{};
    int h = 0;
    for (int i = 0; i < ng; i++) {
      int g = G[i];
      if (g & ~x)
        H[h++] = g & ~x;
      if (g & x)
        H[h++] = g & x;
    }
    if (less_image(d + 1, r, rem ^ (1 << j), H, h, flip))
      return true;
  }
  return false;
}

vector<U> orderly(const Plane &p) {
  array<uint8_t, 8> groups{};
  int ng = 0;
  for (int i = 0; i < 6;) {
    int j = i + 1;
    while (j < 6 && p.a[i] == p.a[j])
      j++;
    groups[ng++] = ((1 << (j - i)) - 1) << (6 - j);
    i = j;
  }
  bool flip = 2 * p.k == accumulate(p.a.begin(), p.a.end(), 0) + p.t2 &&
              2 * p.t1 == p.t2;
  for (int j = 0; j < 64; j++)
    pc[j] = __builtin_popcount(j);

  vector<U> out;
  int features[64]{};
  for (int j = 0; j < 64; j++)
    features[j] = j + 64 * ((p.grp[1] >> j) & 1) + 128 * ((p.grp[2] >> j) & 1);
  auto visit = [&](auto &self, U mask, U todo, int r,
                   const PrefixBasis &B) -> void {
    if (r == 8) {
      assert(p.covered(mask));
      out.push_back(mask);
      valid++;
      return;
    }
    while (todo) {
      int j = __builtin_ctzll(todo);
      U x = mask | (1ULL << j);
      todo &= todo - 1;
      if (__builtin_popcountll(todo) < 7 - r)
        break;
      if (!((x | todo) & p.grp[0]) || !((x | todo) & p.grp[1]) ||
          !((x | todo) & p.grp[2]))
        continue;

      labels[r] = j;
      // A smaller image of a prefix also improves every completion.
      if (p.ops.size() > 20) {
        bool reject = false;
        for (auto g : p.gens)
          if (lexless(g.apply(x), x)) {
            reject = true;
            break;
          }
        if (reject)
          continue;
        int mask = (1 << (r + 1)) - 1;
        if (less_image(0, r + 1, mask, groups, ng, false))
          continue;
        if (flip && less_image(0, r + 1, mask, groups, ng, true))
          continue;
      } else if (!p.canonical(x))
        continue;

      PrefixBasis C = B;
      if (C.insert(features[j]))
        self(self, x, todo, r + 1, C);
    }
  };
  visit(visit, 0, p.universe, 0, PrefixBasis{});
  assert(is_sorted(out.begin(), out.end(), lexless));
  return out;
}
int main(int argc, char **argv) {
  assert(argc == 3);
  ifstream in(argv[1]);
  assert(in);
  ofstream fout(argv[2], ios::binary);
  assert(fout);
  fout.write("CUBEMASK1", 9);
  auto put = [&](U v, int bytes) {
    for (int j = 0; j < bytes; j++)
      fout.put(char(v >> (8 * j)));
  };
  for (int i = 0; i < 65; i++) {
    choose[i][0] = 1;
    for (int j = 1; j <= min(i, 8); j++)
      choose[i][j] = choose[i - 1][j - 1] + choose[i - 1][j];
  }
  A a;
  L planes = 0, allraw = 0;
  int maxn = 0;
  int wi = 0;
  while (in >> a[0]) {
    for (int j = 1; j < 6; j++)
      in >> a[j];
    wi++;
    int W = accumulate(a.begin(), a.end(), 0);
    map<int, U> G;
    for (int i = 0; i < 64; i++) {
      int s = 0;
      for (int j = 0; j < 6; j++)
        s += a[j] * (i >> (5 - j) & 1);
      G[s] |= 1ULL << i;
    }
    vector<pair<int, U>> V(G.begin(), G.end());
    int g = V.size();
    // ordered canonical planes by k, t1, t2; within one a this is key order.
    vector<tuple<int, int, int, U, U, U>> P;
    for (int i = 0; i < g; i++)
      for (int j = i + 1; j < g; j++)
        for (int l = j + 1; l < g; l++) {
          int k = V[l].first, t1 = k - V[j].first, t2 = k - V[i].first;
          if (make_tuple(W - V[i].first, t2 - t1, t2) < make_tuple(k, t1, t2))
            continue;
          U x = V[l].second, y = V[j].second, z = V[i].second;
          int n = __builtin_popcountll(x | y | z);
          if (n < 8)
            continue;
          Rank r;
          for (U u : {x, y, z}) {
            int b = __builtin_ctzll(u);
            u &= u - 1;
            for (; u; u &= u - 1)
              r.add(__builtin_ctzll(u), b);
          }
          if (r.r != 5)
            continue;
          P.emplace_back(k, t1, t2, x, y, z);
        }
    sort(P.begin(), P.end());
    for (auto [k, t1, t2, x, y, z] : P) {
      int n = __builtin_popcountll(x | y | z);
      planes++;
      maxn = max(maxn, n);
      allraw += choose[n][8];
      Plane p(a, k, t1, t2, x, y, z);
      assert(p.rankliteral(p.universe) == 8);
      auto out = orderly(p);
      for (int v : a)
        put(v, 1);
      put(k, 2);
      put(t1, 2);
      put(t2, 2);
      put(out.size(), 8);
      for (U v : out)
        put(v, 8);
    }
    if (wi <= 20 || wi % 100 == 0)
      cerr << "weight " << wi << " planes " << planes << " allraw " << allraw
           << " valid " << valid << endl;
  }

  fout.flush();
  assert(in.eof() && fout);
  cerr << "Weights " << wi << " planes " << planes << " maximum size " << maxn
       << " raw subsets " << allraw << " representatives " << valid << endl;
}
