// Extend each basis of seven binary settings by a single legal label.
#include "common.hpp"
using namespace std;
using V = vector<int>;
using Key = vector<int>;
using Row = array<int, 7>;
using U = uint64_t;
using MS = array<uint8_t, 8>;
struct Plane {
  V key;
  int k;
  Row a;
  vector<Row> L;
  vector<int> C, G;
  vector<vector<uint8_t>> ops, gens;
  vector<uint8_t> binary;
};
long long choose[40][10];
int rankZ(vector<Row> A) {
  int n = A.size(), r = 0;
  for (int c = 0; c < 7; c++) {
    int p = r;
    while (p < n && !A[p][c])
      p++;
    if (p == n)
      continue;
    swap(A[p], A[r]);
    for (int i = r + 1; i < n; i++)
      if (A[i][c]) {
        int u = A[r][c], v = A[i][c], g = gcd(abs(u), abs(v));
        for (int j = c; j < 7; j++)
          A[i][j] = u / g * A[i][j] - v / g * A[r][j];
        int h = 0;
        for (int j = c + 1; j < 7; j++)
          h = gcd(h, abs(A[i][j]));
        if (h)
          for (int j = c + 1; j < 7; j++)
            A[i][j] /= h;
      }
    if (++r == n)
      break;
  }
  return r;
}
Plane build(Key pk) {
  Plane P;
  P.key = pk;
  P.k = pk[1];
  for (int i = 0; i < 7; i++)
    P.a[i] = pk[3 + 2 * i];
  int W = accumulate(P.a.begin(), P.a.end(), 0);
  set<Row> L;
  // literal complete binary box plus all one-coordinate interior integer
  // replacements
  for (int mask = 0; mask < 128; mask++) {
    Row z{};
    int s = 0;
    for (int i = 0; i < 7; i++)
      s += (z[i] = (mask >> i & 1) ? P.a[i] : 0);
    if (s == P.k)
      L.insert(z);
    for (int i = 0; i < 7; i++) {
      int v = P.k - s + z[i];
      if (v > 0 && v < P.a[i]) {
        Row y = z;
        y[i] = v;
        L.insert(y);
      }
    }
  }
  P.L.assign(L.begin(), L.end());
  assert(P.L.size() < 256);
  map<Row, int> ids;
  for (int i = 0; i < (int)P.L.size(); i++) {
    ids[P.L[i]] = i;
    bool b = true;
    for (int j = 0; j < 7; j++)
      if (P.L[i][j] != 0 && P.L[i][j] != P.a[j])
        b = false;
    (b ? P.C : P.G).push_back(i);
  }
  assert(P.C.size() <= 35);
  auto op = [&](Row pi, bool f) {
    vector<uint8_t> op;
    for (Row z : P.L) {
      Row y;
      for (int i = 0; i < 7; i++)
        y[i] = f ? P.a[i] - z[pi[i]] : z[pi[i]];
      op.push_back(ids.at(y));
    }
    return op;
  };
  Row pi;
  iota(pi.begin(), pi.end(), 0);
  do {
    bool ok = true;
    for (int i = 0; i < 7; i++)
      if (P.a[i] != P.a[pi[i]])
        ok = false;
    if (!ok)
      continue;
    P.ops.push_back(op(pi, 0));
    if (2 * P.k == W)
      P.ops.push_back(op(pi, 1));
  } while (next_permutation(pi.begin(), pi.end()));
  iota(pi.begin(), pi.end(), 0);
  for (int i = 0; i < 6; i++)
    if (P.a[i] == P.a[i + 1]) {
      swap(pi[i], pi[i + 1]);
      P.gens.push_back(op(pi, 0));
      swap(pi[i], pi[i + 1]);
    }
  if (2 * P.k == W)
    P.gens.push_back(op(pi, 1));
  sort(P.ops.begin(), P.ops.end());
  P.ops.erase(unique(P.ops.begin(), P.ops.end()), P.ops.end());
  vector<Row> A;
  for (int c : P.C) {
    Row z = P.L[c];
    for (int i = 0; i < 7; i++)
      z[i] = (z[i] > 0);
    A.push_back(z);
  }
  assert(rankZ(A) == 7);
  return P;
}
MS canon(MS y, const Plane &P) {
  MS best;
  best.fill(255);
  for (auto &op : P.ops) {
    MS z;
    for (int i = 0; i < 8; i++)
      z[i] = op[y[i]];
    sort(z.begin(), z.end());
    if (z < best)
      best = z;
  }
  return best;
}
void emit(const Plane &P, const set<MS> &S, ostream &o) {
  for (auto y : S) {
    for (int x : P.key)
      o << x << ' ';
    o << 8 << ' ';
    for (int i : y)
      for (int z : P.L[i])
        o << z << ' ';
    o << '\n';
  }
}
map<Key, vector<array<Row, 7>>> readParent(string f) {
  ifstream in(f);
  assert(in);
  string s;
  map<Key, vector<array<Row, 7>>> M;
  while (getline(in, s)) {
    istringstream r(s);
    Key key(16);
    for (int &x : key)
      r >> x;
    assert(key[0] == 7);
    int v;
    r >> v;
    assert(v == 7);
    array<Row, 7> rows;
    for (auto &z : rows)
      for (int &x : z)
        r >> x;
    M[key].push_back(rows);
  }
  return M;
}
int combidx(U x) {
  int idx = 0, j = 1;
  while (x) {
    int i = __builtin_ctzll(x);
    idx += choose[i][j++];
    x &= x - 1;
  }
  return idx;
}
bool lexless(U a, U b) { return a != b && (a & ((a ^ b) & -(a ^ b))); }
set<MS> direct(const Plane &P, long long &tested, long long &raw) {
  int n = P.C.size();
  vector<int> index(P.L.size(), -1);
  for (int i = 0; i < n; i++)
    index[P.C[i]] = i;
  vector<vector<int>> g;
  for (auto &op : P.gens) {
    vector<int> v;
    for (int x : P.C) {
      int j = index[op[x]];
      assert(j >= 0);
      v.push_back(j);
    }
    g.push_back(v);
  }
  set<MS> out;
  for (int k : {7, 8}) {
    if (k > n)
      continue;
    long long N = choose[n][k];
    raw += N;
    vector<uint8_t> seen(N);
    U mask = (1ull << k) - 1, end = 1ull << n;
    long long idx = 0;
    while (mask < end) {
      if (!seen[idx]) {
        assert(combidx(mask) == idx);
        vector<U> Q = {mask};
        seen[idx] = 1;
        U best = mask;
        for (size_t h = 0; h < Q.size(); h++) {
          U u = Q[h];
          if (lexless(u, best))
            best = u;
          for (auto &perm : g) {
            U v = 0;
            for (U z = u; z; z &= z - 1)
              v |= 1ull << perm[__builtin_ctzll(z)];
            long long i = combidx(v);
            if (!seen[i]) {
              seen[i] = 1;
              Q.push_back(v);
            }
          }
        }
        tested++;
        vector<Row> A;
        MS y{};
        int h = 0;
        for (U z = best; z; z &= z - 1) {
          int i = __builtin_ctzll(z);
          y[h++] = P.C[i];
          Row a = P.L[P.C[i]];
          for (int &v : a)
            v = (v > 0);
          A.push_back(a);
        }
        if (rankZ(A) == 7) {
          if (k == 8) {
            assert(is_sorted(y.begin(), y.end()));
            out.insert(y);
          } else {
            for (int i = 0; i < 7; i++) {
              y[7] = y[i];
              out.insert(canon(y, P));
            }
            for (int j : P.G) {
              y[7] = j;
              out.insert(canon(y, P));
            }
          }
        }
      }
      U low = mask & -mask, v = mask + low;
      if (v == 0)
        break;
      mask = v + (((v ^ mask) / low) >> 2);
      idx++;
    }
    assert(idx == N);
    assert(all_of(seen.begin(), seen.end(), [](int x) { return x != 0; }));
  }
  return out;
}
set<MS> extension(const Plane &P, const vector<array<Row, 7>> &pr,
                  long long &app) {
  map<Row, int> ids;
  for (int i = 0; i < (int)P.L.size(); i++)
    ids[P.L[i]] = i;
  set<MS> out;
  for (auto rows : pr) {
    MS y;
    for (int i = 0; i < 7; i++)
      y[i] = ids.at(rows[i]);
    for (int j = 0; j < (int)P.L.size(); j++) {
      y[7] = j;
      out.insert(canon(y, P));
      app++;
    }
  }
  return out;
}
int main(int argc, char **argv) {
  assert(argc >= 4);
  string method = argv[1], base = argv[2], outfile = argv[3];
  for (int i = 0; i < 40; i++) {
    choose[i][0] = 1;
    for (int j = 1; j <= min(i, 9); j++)
      choose[i][j] = choose[i - 1][j - 1] + choose[i - 1][j];
  }
  auto p = readParent(base + "/binary.keys");
  assert(p.size() == 560);
  ofstream out(outfile);
  long long tot = 0, distinct = 0, raw = 0, tested = 0, app = 0, old = 0,
            planes = 0;
  for (auto &[pk, pr] : p) {
    Plane P = build(pk);
    set<MS> S =
        method == "direct" ? direct(P, tested, raw) : extension(P, pr, app);
    old += pr.size();
    for (auto y : S) {
      bool distinct8 = adjacent_find(y.begin(), y.end()) == y.end();
      distinct += distinct8;
    }
    tot += S.size();
    emit(P, S, out);
    if (++planes % 25 == 0)
      cerr << "progress " << planes << " total " << tot << " tested " << tested
           << " raw " << raw << " apps " << app << endl;
  }
  cerr << "planes " << planes << " old " << old << " total " << tot
       << " distinct " << distinct << " copies " << tot - distinct << " tested "
       << tested << " raw " << raw << " apps " << app << endl;
}
