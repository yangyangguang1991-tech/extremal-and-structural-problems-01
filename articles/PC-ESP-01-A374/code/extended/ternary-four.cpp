// Combine ternary and quaternary partitions with three binary settings.
#include "common.hpp"
using namespace std;
using V = vector<int>;
int md(int x) {
  x %= 257;
  return x < 0 ? x + 257 : x;
}
int iv[257];
int rankM(vector<V> A) {
  int n = A.size(), r = 0;
  for (int j = 0; j < 8 && r < n; j++) {
    int p = r;
    while (p < n && !A[p][j])
      p++;
    if (p == n)
      continue;
    swap(A[p], A[r]);
    int f = iv[A[r][j]];
    for (int k = j; k < 8; k++)
      A[r][k] = md(A[r][k] * f);
    for (int i = r + 1; i < n; i++)
      if (A[i][j]) {
        int t = A[i][j];
        for (int k = j; k < 8; k++)
          A[i][k] = md(A[i][k] - t * A[r][k]);
      }
    r++;
  }
  return r;
}
V ref(V a) {
  int m = a.back();
  for (int &x : a)
    x = m - x;
  reverse(a.begin(), a.end());
  return a;
}
V head(V a, V B, V C, int k) {
  return {5, k, 1, a[0], 1, a[1], 1, a[2], 2, B[1], B[2], 3, C[1], C[2], C[3]};
}
vector<V> wts() {
  vector<V> o;
  for (int a = 1; a <= 18; a++)
    for (int b = a; b <= 18; b++)
      for (int c = b; c <= 18; c++)
        if (gcd(gcd(a, b), c) == 1) {
          V f;
          bool ok = false;
          for (int x = -3; x <= 3 && !ok; x++)
            for (int y = -3; y <= 3 && !ok; y++)
              for (int z = -3; z <= 3; z++)
                if ((x || y || z) && a * x + b * y + c * z == 0) {
                  V g = {x, y, z};
                  if (f.empty())
                    f = g;
                  else if (f[0] * y != f[1] * x || f[0] * z != f[2] * x ||
                           f[1] * z != f[2] * y) {
                    ok = true;
                    break;
                  }
                }
          if (ok)
            o.push_back({a, b, c});
        }
  return o;
}
int main() {
  for (int i = 1; i < 257; i++)
    for (int j = 1; j < 257; j++)
      if (i * j % 257 == 1) {
        iv[i] = j;
        break;
      }
  long long candidate = 0, planes = 0, tested = 0, valid = 0;
  int maxR = 0;
  vector<V> keys;
  auto wt = wts();
  cerr << "weights " << wt.size() << endl;
  for (V a : wt) {
    int M = accumulate(a.begin(), a.end(), 0);
    vector<vector<V>> bucket(M + 1);
    V S;
    for (int m = 0; m < 8; m++) {
      V x = {m & 1, (m >> 1) & 1, (m >> 2) & 1};
      int u = inner_product(x.begin(), x.end(), a.begin(), 0);
      if (bucket[u].empty())
        S.push_back(u);
      bucket[u].push_back(x);
    }
    sort(S.begin(), S.end());
    set<int> D;
    for (int u : S)
      for (int v : S)
        if (u != v)
          D.insert(abs(u - v));
    set<V> Bs;
    for (int b1 : D)
      for (int d : D)
        for (int s : {-1, 1})
          for (int base : {0, b1}) {
            int b2 = base + s * d;
            if (b2 <= 0 || b2 == b1 || b2 > 2 * M)
              continue;
            V B = {0, b1, b2};
            sort(B.begin(), B.end());
            Bs.insert(B);
          } // connected 3-set rooted at zero
    vector<V> perms;
    V perm = {0, 1, 2};
    do {
      bool ok = true;
      for (int i = 0; i < 3; i++)
        if (a[i] != a[perm[i]])
          ok = false;
      if (ok)
        perms.push_back(perm);
    } while (next_permutation(perm.begin(), perm.end()));
    for (V B : Bs) {
      set<int> K;
      for (int x : B)
        for (int u : S)
          K.insert(x + u);
      for (int k : K) {
        struct Col {
          int c, mask, cnt;
        };
        vector<Col> cs;
        for (int c = 0; c <= 3 * M; c++) {
          int mask = 0, cnt = 0;
          for (int i = 0; i < 3; i++) {
            int t = k - B[i] - c;
            if (t >= 0 && t <= M && !bucket[t].empty()) {
              mask |= 1 << i;
              cnt += bucket[t].size();
            }
          }
          if (mask)
            cs.push_back({c, mask, cnt});
        }
        if (cs.empty() || cs[0].c != 0)
          continue;
        for (int i = 1; i < (int)cs.size(); i++)
          for (int j = i + 1; j < (int)cs.size(); j++)
            for (int l = j + 1; l < (int)cs.size(); l++) {
              vector<Col> Q = {cs[0], cs[i], cs[j], cs[l]};
              int n = 0;
              for (auto x : Q)
                n += x.cnt;
              if (n < 8)
                continue;
              int mask = 1;
              for (int t = 0; t < 3; t++)
                for (auto x : Q)
                  if (x.mask & mask)
                    mask |= x.mask;
              if (mask != 7)
                continue;
              V C = {0, cs[i].c, cs[j].c, cs[l].c};
              V h = head(a, B, C, k),
                rh = head(a, ref(B), ref(C), M + B.back() + C.back() - k);
              if (rh < h)
                continue;
              candidate++;
              vector<V> R, I;
              for (int ii = 0; ii < 3; ii++)
                for (int jj = 0; jj < 4; jj++) {
                  int u = k - B[ii] - C[jj];
                  if (u < 0 || u > M)
                    continue;
                  for (V x : bucket[u]) {
                    R.push_back(
                        {x[0] * a[0], x[1] * a[1], x[2] * a[2], B[ii], C[jj]});
                  }
                }
              sort(R.begin(), R.end());
              for (V r : R) {
                V v = {int(r[0] > 0),     int(r[1] > 0),     int(r[2] > 0),
                       int(r[3] == B[1]), int(r[3] == B[2]), int(r[4] == C[1]),
                       int(r[4] == C[2]), int(r[4] == C[3])};
                I.push_back(v);
              }
              if (rankM(I) != 8)
                continue;
              planes++;
              maxR = max(maxR, (int)R.size());
              vector<int> sel;
              function<void(int)> go = [&](int t) {
                if (sel.size() == 8) {
                  tested++;
                  vector<V> I0, rr;
                  for (int u : sel) {
                    I0.push_back(I[u]);
                    rr.push_back(R[u]);
                  }
                  if (rankM(I0) != 8)
                    return;
                  valid++;
                  for (V P : perms)
                    for (int f = 0; f <= 1; f++)
                      if (!f || rh == h) {
                        vector<V> r0;
                        for (V r : rr) {
                          V x = {r[P[0]], r[P[1]], r[P[2]], r[3], r[4]};
                          if (f) {
                            for (int u = 0; u < 3; u++)
                              x[u] = a[u] - x[u];
                            x[3] = B.back() - x[3];
                            x[4] = C.back() - x[4];
                          }
                          r0.push_back(x);
                        }
                        sort(r0.begin(), r0.end());
                        if (r0 < rr)
                          return;
                      }
                  V w = h;
                  w.push_back(8);
                  for (V r : rr)
                    w.insert(w.end(), r.begin(), r.end());
                  keys.push_back(w);
                  return;
                }
                for (int u = t; u <= (int)R.size() - (8 - (int)sel.size());
                     u++) {
                  sel.push_back(u);
                  go(u + 1);
                  sel.pop_back();
                }
              };
              go(0);
            }
      }
    }
  }
  sort(keys.begin(), keys.end());
  for (V k : keys) {
    for (int x : k)
      cout << x << " ";
    cout << "\n";
  }
  cerr << "candidate " << candidate << " planes " << planes << " tested "
       << tested << " valid " << valid << " orbits " << keys.size() << " maxR "
       << maxR << endl;
}
