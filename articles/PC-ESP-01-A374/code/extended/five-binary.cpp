// Independent within-level differences for one four-output setting.
#include "common.hpp"
using namespace std;
using Z = vector<int>;
using U = uint32_t;
using L = long long;
int rk(vector<Z> A) {
  int r = 0, n = A.size();
  if (!n)
    return 0;
  int m = A[0].size();
  for (int j = 0; j < m && r < n; j++) {
    int k = r;
    while (k < n && A[k][j] == 0)
      k++;
    if (k == n)
      continue;
    swap(A[k], A[r]);
    for (int i = r + 1; i < n; i++)
      if (A[i][j]) {
        int u = A[r][j], v = A[i][j], g = gcd(abs(u), abs(v));
        for (int l = j; l < m; l++)
          A[i][l] = (u / g) * A[i][l] - (v / g) * A[r][l];
        int h = 0;
        for (int l = j; l < m; l++)
          h = gcd(h, abs(A[i][l]));
        if (h)
          for (int l = j; l < m; l++)
            A[i][l] /= h;
      }
    r++;
  }
  return r;
}
vector<Z> cube;
vector<Z> weights;
vector<Z> keys[4];
L planes[4]{}, tested[4]{}, valid[4]{};
map<int, vector<Z>> groups(const Z &a) {
  map<int, vector<Z>> G;
  for (auto x : cube)
    G[inner_product(a.begin(), a.end(), x.begin(), 0)].push_back(x);
  return G;
}
vector<Z> diffs(const map<int, vector<Z>> &G, const Z &sum) {
  vector<Z> D;
  for (int t : sum) {
    auto &g = G.at(t);
    for (int i = 1; i < (int)g.size(); i++) {
      Z z(5);
      for (int j = 0; j < 5; j++)
        z[j] = g[i][j] - g[0][j];
      D.push_back(z);
    }
  }
  return D;
}
Z pk(Z a, Z b) {
  Z p = {6, b.back()};
  for (int x : a) {
    p.push_back(1);
    p.push_back(x);
  }
  p.push_back(b.size() - 1);
  for (int i = (int)b.size() - 2; i >= 0; i--)
    p.push_back(b.back() - b[i]);
  return p;
}
void plane(const Z &a, const Z &b, const map<int, vector<Z>> &G, int r) {
  Z p = pk(a, b), bb = b;
  int W = accumulate(a.begin(), a.end(), 0);
  reverse(bb.begin(), bb.end());
  for (int &x : bb)
    x = W - x;
  if (pk(a, bb) < p)
    return;
  planes[r]++;
  int k = b.back(), s = 5 + r;
  vector<Z> C;
  for (int t : b)
    for (auto x : G.at(t)) {
      for (int j = 0; j < 5; j++)
        x[j] *= a[j];
      x.push_back(k - t);
      C.push_back(x);
    }
  sort(C.begin(), C.end());
  int n = C.size();
  map<Z, int> ids;
  for (int i = 0; i < n; i++)
    ids[C[i]] = i;
  vector<Z> ops;
  Z pi = {0, 1, 2, 3, 4}, T;
  for (int t : b)
    T.push_back(k - t);
  sort(T.begin(), T.end());
  do {
    bool ok = true;
    for (int i = 0; i < 5; i++)
      if (a[i] != a[pi[i]])
        ok = false;
    if (!ok)
      continue;
    for (int f = 0; f < 2; f++) {
      if (f) {
        if (W + T.back() != 2 * k)
          continue;
        Z t = T;
        reverse(t.begin(), t.end());
        for (int &x : t)
          x = T.back() - x;
        if (t != T)
          continue;
      }
      Z op;
      for (auto z : C) {
        Z q;
        for (int i = 0; i < 5; i++)
          q.push_back(f ? a[i] - z[pi[i]] : z[pi[i]]);
        q.push_back(f ? T.back() - z.back() : z.back());
        op.push_back(ids.at(q));
      }
      ops.push_back(op);
    }
  } while (next_permutation(pi.begin(), pi.end()));
  sort(ops.begin(), ops.end());
  ops.erase(unique(ops.begin(), ops.end()), ops.end());
  vector<vector<int>> grp(r + 1);
  for (int i = 0; i < n; i++)
    grp[lower_bound(T.begin(), T.end(), C[i].back()) - T.begin()].push_back(i);
  // All s-subsets meeting every high-threshold group. Independent difference
  // rank.
  vector<Z> ch(r + 1);
  function<void(int, int, U)> go = [&](int g, int rem, U mask) {
    if (g == r + 1) {
      if (rem)
        return;
      tested[r]++;
      vector<Z> D;
      for (auto &v : ch)
        for (int j = 1; j < (int)v.size(); j++) {
          Z d(5);
          for (int i = 0; i < 5; i++)
            d[i] = (C[v[j]][i] - C[v[0]][i]) / a[i];
          D.push_back(d);
        }
      if (rk(D) != 4)
        return;
      valid[r]++;
      for (auto &op : ops) {
        U q = 0;
        for (U m = mask; m; m &= m - 1)
          q |= U(1) << op[__builtin_ctz(m)];
        if (q != mask && (q & (U(1) << __builtin_ctz(q ^ mask))))
          return;
      }
      Z z = p;
      z.push_back(s);
      for (int i = 0; i < n; i++)
        if (mask >> i & 1)
          z.insert(z.end(), C[i].begin(), C[i].end());
      keys[r].push_back(z);
      return;
    }
    if (rem < r + 1 - g)
      return;
    auto &v = grp[g];
    for (U m = 1; m < (U(1) << v.size()); m++) {
      int c = __builtin_popcount(m);
      if (c > rem - (r - g))
        continue;
      U q = mask;
      ch[g].clear();
      for (int j = 0; j < (int)v.size(); j++)
        if (m >> j & 1) {
          q |= U(1) << v[j];
          ch[g].push_back(v[j]);
        }
      go(g + 1, rem - c, q);
    }
  };
  go(0, s, 0);
}
int main(int argc, char **argv) {
  for (int i = 0; i < 32; i++) {
    Z x;
    for (int j = 4; j >= 0; j--)
      x.push_back(i >> j & 1);
    cube.push_back(x);
  }
  Z a(5);
  function<void(int, int)> gen = [&](int i, int lo) {
    if (i == 5) {
      int g = 0;
      for (int x : a)
        g = gcd(g, x);
      if (g != 1)
        return;
      auto G = groups(a);
      Z b;
      for (auto [u, v] : G)
        b.push_back(u);
      if (rk(diffs(G, b)) == 4)
        weights.push_back(a);
      return;
    }
    for (int x = lo; x <= 16; x++) {
      a[i] = x;
      gen(i + 1, x);
    }
  };
  gen(0, 1);
  cerr << "weights " << weights.size() << endl;
  {
    ofstream f("five.weights");
    for (auto a : weights) {
      for (int x : a)
        f << x << " ";
      f << "\n";
    }
  }
  if (argc > 1)
    return 0;
  for (auto a : weights) {
    auto G = groups(a);
    Z vals;
    for (auto [u, v] : G)
      vals.push_back(u);
    for (int r : {3}) {
      Z b;
      function<void(int)> rec = [&](int i) {
        if ((int)b.size() == r + 1) {
          int n = 0;
          for (int t : b)
            n += G[t].size();
          if (n < 5 + r || rk(diffs(G, b)) != 4)
            return;
          plane(a, b, G, r);
          return;
        }
        for (int j = i; j <= (int)vals.size() - (r + 1 - b.size()); j++) {
          b.push_back(vals[j]);
          rec(j + 1);
          b.pop_back();
        }
      };
      rec(0);
    }
  }
  for (int r : {3}) {
    sort(keys[r].begin(), keys[r].end());
    assert(adjacent_find(keys[r].begin(), keys[r].end()) == keys[r].end());
    ofstream f("five-four.keys");
    for (auto &z : keys[r]) {
      for (int x : z)
        f << x << " ";
      f << "\n";
    }
    cerr << "r " << r << " planes " << planes[r] << " tested " << tested[r]
         << " valid " << valid[r] << " keys " << keys[r].size() << endl;
  }
}
