#include "common.hpp"
using namespace std;
using I = long long;
using V = vector<int>;
using M = vector<V>;
using Key = vector<int>;
// A positive normal must have a nonzero final coordinate. Its cofactor
// is therefore nonzero on a basis. Solve the leading square system by
// fraction-free elimination, taking that cofactor's magnitude as scale.
// The signed minors are bounded by 32 after changing column signs.
bool positive_normal(const M &F, const V &chosen, int s,
                     array<int, 8> &normal) {
  const int n = s - 1;
  long long a[7][8];
  for (int i = 0; i < n; i++)
    for (int j = 0; j < s; j++)
      a[i][j] = F[chosen[i + 1]][j] - F[chosen[0]][j];
  long long prev = 1;
  for (int j = 0; j < n; j++) {
    int k = j;
    while (k < n && !a[k][j])
      k++;
    if (k == n)
      return false;
    if (k != j)
      for (int l = j; l < s; l++)
        swap(a[k][l], a[j][l]);
    long long d = a[j][j];
    for (int i = j + 1; i < n; i++)
      for (int l = j + 1; l < s; l++) {
        long long value = d * a[i][l] - a[i][j] * a[j][l];
        assert(value % prev == 0);
        a[i][l] = value / prev;
      }
    prev = d;
  }
  normal[n] = int(abs(prev));
  for (int i = n - 1; i >= 0; i--) {
    long long value = 0;
    for (int l = i + 1; l < s; l++)
      value -= a[i][l] * normal[l];
    assert(value % a[i][i] == 0);
    normal[i] = int(value / a[i][i]);
    if (normal[i] <= 0)
      return false;
  }
  return true;
}
int rankQ(M a) { // exact rank via fraction-free elimination with
                 // pivot/remainder rescaling, small integer entries
  int n = a.size(), m = n ? a[0].size() : 0, r = 0;
  vector<vector<I>> x(n, vector<I>(m));
  for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++)
      x[i][j] = a[i][j];
  for (int c = 0; c < m; c++) {
    int p = r;
    while (p < n && !x[p][c])
      p++;
    if (p == n)
      continue;
    swap(x[r], x[p]);
    for (int i = r + 1; i < n; i++)
      if (x[i][c]) {
        I u = x[r][c], v = x[i][c], g = gcd(llabs(u), llabs(v));
        u /= g;
        v /= g;
        for (int j = c; j < m; j++)
          x[i][j] = u * x[i][j] - v * x[r][j];
        I h = 0;
        for (int j = c + 1; j < m; j++)
          h = gcd(h, llabs(x[i][j]));
        if (h)
          for (int j = c + 1; j < m; j++)
            x[i][j] /= h;
      }
    if (++r == n)
      break;
  }
  return r;
}
vector<V> grids(const V &r) {
  vector<V> out;
  V x(r.size());
  function<void(int)> rec = [&](int i) {
    if (i == (int)r.size()) {
      out.push_back(x);
      return;
    }
    for (x[i] = 0; x[i] <= r[i]; x[i]++)
      rec(i + 1);
  };
  rec(0);
  return out;
}
V feature(const V &r, const V &x) {
  V v;
  for (int i = 0; i < (int)r.size(); i++)
    for (int j = 1; j <= r[i]; j++)
      v.push_back(x[i] == j);
  return v;
}
vector<V> profiles(int s) {
  vector<V> out;
  V v;
  function<void(int, int)> rec = [&](int rem, int lo) {
    if (!rem) {
      if (v.size() >= 2)
        out.push_back(v);
      return;
    }
    for (int x = lo; x <= rem; x++) {
      v.push_back(x);
      rec(rem - x, x);
      v.pop_back();
    }
  };
  rec(s, 1);
  return out;
}
struct Plane {
  int k;
  M tau;
};
Key planeKey(const Plane &P) {
  Key z = {(int)P.tau.size(), P.k};
  for (auto &a : P.tau) {
    z.push_back(a.size() - 1);
    for (int i = 1; i < (int)a.size(); i++)
      z.push_back(a[i]);
  }
  return z;
}
Plane parsePlane(const Key &z, int &pos) {
  int n = z[pos++], k = z[pos++];
  M t;
  for (int i = 0; i < n; i++) {
    int r = z[pos++];
    V a = {0};
    for (int j = 0; j < r; j++)
      a.push_back(z[pos++]);
    t.push_back(a);
  }
  return {k, t};
}
Plane reflected(Plane p) {
  int W = 0;
  for (auto &a : p.tau) {
    int b = a.back();
    W += b;
    for (int &x : a)
      x = b - x;
    reverse(a.begin(), a.end());
  }
  p.k = W - p.k;
  return p;
}
Key canonicalPlane(Plane p) {
  sort(p.tau.begin(), p.tau.end(), [](V a, V b) {
    return make_pair(a.size(), a) < make_pair(b.size(), b);
  });
  Plane q = reflected(p);
  sort(q.tau.begin(), q.tau.end(), [](V a, V b) {
    return make_pair(a.size(), a) < make_pair(b.size(), b);
  });
  return min(planeKey(p), planeKey(q));
}
Key fullKey(Plane p, M rows) {
  Key best;
  for (int flip = 0; flip < 2; flip++) {
    Plane q = flip ? reflected(p) : p;
    M x = rows;
    if (flip)
      for (auto &z : x)
        for (int i = 0; i < (int)z.size(); i++)
          z[i] = p.tau[i].back() - z[i];
    int n = q.tau.size();
    V perm(n);
    iota(perm.begin(), perm.end(), 0);
    sort(perm.begin(), perm.end(), [&](int i, int j) {
      return make_pair(q.tau[i].size(), q.tau[i]) <
             make_pair(q.tau[j].size(), q.tau[j]);
    });
    vector<pair<int, int>> groups;
    for (int lo = 0, hi; lo < n; lo = hi) {
      for (hi = lo + 1; hi < n && q.tau[perm[lo]] == q.tau[perm[hi]]; hi++)
        ;
      groups.push_back({lo, hi});
    }
    function<void(int)> go = [&](int t) {
      if (t == (int)groups.size()) {
        Plane z = {q.k, {}};
        for (int i : perm)
          z.tau.push_back(q.tau[i]);
        M y;
        for (auto &r : x) {
          V a;
          for (int i : perm)
            a.push_back(r[i]);
          y.push_back(a);
        }
        sort(y.begin(), y.end());
        Key K = planeKey(z);
        K.push_back(y.size());
        for (auto &r : y)
          K.insert(K.end(), r.begin(), r.end());
        if (best.empty() || K < best)
          best = K;
        return;
      }
      auto [lo, hi] = groups[t];
      sort(perm.begin() + lo, perm.begin() + hi);
      do {
        go(t + 1);
      } while (next_permutation(perm.begin() + lo, perm.begin() + hi));
    };
    go(0);
  }
  return best;
}
M completeIndex(const Plane &P, const M &rows) {
  V r;
  for (auto &t : P.tau)
    r.push_back(t.size() - 1);
  M A;
  for (auto &z : rows) {
    V x;
    bool ok = true;
    for (int i = 0; i < (int)r.size(); i++) {
      auto p = find(P.tau[i].begin(), P.tau[i].end(), z[i]);
      if (p == P.tau[i].end()) {
        ok = false;
        break;
      }
      x.push_back(p - P.tau[i].begin());
    }
    if (ok) {
      V v = feature(r, x);
      v.insert(v.begin(), -1);
      A.push_back(v);
    }
  }
  return A;
}
void candidates(const Key &pkey, vector<set<Key>> &out) {
  int pos = 0;
  Plane P = parsePlane(pkey, pos);
  V r;
  for (auto &t : P.tau)
    r.push_back(t.size() - 1);
  int s = accumulate(r.begin(), r.end(), 0);
  M grid = grids(r), C, G;
  set<V> gg;
  for (auto &x : grid) {
    V z;
    int sum = 0;
    for (int i = 0; i < (int)r.size(); i++) {
      z.push_back(P.tau[i][x[i]]);
      sum += z.back();
    }
    if (sum == P.k)
      C.push_back(z);
    for (int i = 0; i < (int)r.size(); i++) {
      int b = P.k - sum + z[i];
      if (b > 0 && b < P.tau[i].back() &&
          !binary_search(P.tau[i].begin(), P.tau[i].end(), b)) {
        V y = z;
        y[i] = b;
        gg.insert(y);
      }
    }
  }
  G.assign(gg.begin(), gg.end());
  assert(rankQ(completeIndex(P, C)) == s);
  M sel;
  function<void(int, int)> gorec = [&](int start, int need) {
    if (!need) {
      out[sel.size()].insert(fullKey(P, sel));
      return;
    }
    for (int j = start; j + need <= (int)G.size(); j++) {
      sel.push_back(G[j]);
      gorec(j + 1, need - 1);
      sel.pop_back();
    }
  };
  function<void(int, int)> crec = [&](int start, int need) {
    if (!need) {
      if (rankQ(completeIndex(P, sel)) != s)
        return;
      int c = sel.size();
      for (int q = 0; q <= 8 - c; q++)
        gorec(0, q);
      return;
    }
    for (int j = start; j + need <= (int)C.size(); j++) {
      sel.push_back(C[j]);
      crec(j + 1, need - 1);
      sel.pop_back();
    }
  };
  for (int c = s; c <= min(8, (int)C.size()); c++)
    crec(0, c);
}
void save(const string &f, const set<Key> &S) {
  ofstream o(f);
  for (auto &x : S) {
    for (int z : x)
      o << z << ' ';
    o << '\n';
  }
}
void produce(const string &prefix, const set<Key> &planes) {
  vector<set<Key>> genuine(9), all(9);
  for (auto &p : planes)
    candidates(p, genuine);
  for (int v = 2; v <= 8; v++) {
    for (int h = 2; h <= v; h++)
      for (auto &K : genuine[h]) {
        int pos = 0;
        Plane P = parsePlane(K, pos);
        assert(K[pos] == h);
        ++pos;
        M z(h, V(P.tau.size()));
        for (auto &a : z)
          for (int &x : a)
            x = K[pos++];
        M rows;
        function<void(int, int)> rec = [&](int i, int left) {
          if (i == h) {
            if (left == 0)
              all[v].insert(fullKey(P, rows));
            return;
          }
          for (int j = 1; j <= left - (h - i - 1); j++) {
            for (int k = 0; k < j; k++)
              rows.push_back(z[i]);
            rec(i + 1, left - j);
            rows.resize(rows.size() - j);
          }
        };
        rec(0, v);
      }
    save(prefix + "-genuine-v" + to_string(v) + ".txt", genuine[v]);
    save(prefix + "-retained-v" + to_string(v) + ".txt", all[v]);
    cout << prefix << " v " << v << " genuine " << genuine[v].size()
         << " retained " << all[v].size() << endl;
  }
}
