// Project four binary partitions modulo a pair of ternary partitions.
#include "common.hpp"
using namespace std;
using W = array<int, 8>;
using Key = array<unsigned char, 65>;
using A3 = array<int, 3>;
using A4 = array<int, 4>;
using ll = long long;
const int P = 257;
int md(ll x) {
  x %= P;
  return x < 0 ? x + P : x;
}
int cen(int x) {
  x = md(x);
  return x > 128 ? x - P : x;
}
int iv[P];
vector<W> parts[4], perms;
vector<array<uint16_t, 966>> mp;
vector<array<unsigned char, 127>> mb;
unordered_map<int, int> ids[4];
int enc(W w) {
  int z = 0;
  for (int x : w)
    z = z * 3 + x;
  return z;
}
W norm(W w) {
  int a[3] = {-1, -1, -1}, k = 0;
  for (int &x : w) {
    if (a[x] < 0)
      a[x] = k++;
    x = a[x];
  }
  return w;
}
void gen(W w, int i, int k, int q) {
  if (i == 8) {
    if (k == q) {
      ids[q][enc(w)] = parts[q].size();
      parts[q].push_back(w);
    }
    return;
  }
  for (int x = 0; x <= k && x < q; x++) {
    w[i] = x;
    gen(w, i + 1, max(k, x + 1), q);
  }
}
void init() {
  for (int i = 1; i < P; i++)
    for (int j = 1; j < P; j++)
      if (i * j % P == 1) {
        iv[i] = j;
        break;
      }
  W p = {0, 1, 2, 3, 4, 5, 6, 7};
  do {
    perms.push_back(p);
  } while (next_permutation(p.begin(), p.end()));
  gen({}, 1, 1, 2);
  gen({}, 1, 1, 3);
  mp.resize(40320);
  mb.resize(40320);
  for (int g = 0; g < 40320; g++)
    for (int q : {2, 3})
      for (int j = 0; j < (int)parts[q].size(); j++) {
        W w;
        for (int i = 0; i < 8; i++)
          w[i] = parts[q][j][perms[g][i]];
        int y = ids[q][enc(norm(w))];
        if (q == 2)
          mb[g][j] = y;
        else
          mp[g][j] = y;
      }
}
struct Pair {
  int a, b;
  vector<int> stab;
};
ll pairidx(int a, int b) { return (ll)b * (b - 1) / 2 + a; }
vector<Pair> directPairs() {
  vector<bool> seen(966 * 965 / 2);
  vector<Pair> T;
  ll total = 0;
  for (int a = 0; a < 966; a++)
    for (int b = a + 1; b < 966; b++) {
      ll ii = pairidx(a, b);
      if (seen[ii])
        continue;
      Pair t{a, b, {}};
      for (int g = 0; g < 40320; g++) {
        int x = mp[g][a], y = mp[g][b];
        if (x > y)
          swap(x, y);
        ll j = pairidx(x, y);
        seen[j] = 1;
        if (j == ii)
          t.stab.push_back(g);
      }
      if (!t.stab.size() || 40320 % t.stab.size())
        abort();
      total += 40320 / t.stab.size();
      T.push_back(std::move(t));
    }
  if (total != 966 * 965 / 2)
    abort();
  sort(T.begin(), T.end(),
       [](auto &a, auto &b) { return tie(a.a, a.b) < tie(b.a, b.b); });
  return T;
}
vector<Pair> chainPairs() {
  vector<int> canon(966, -1), back(966, -1);
  vector<pair<int, vector<int>>> bases;
  for (int a = 0; a < 966; a++)
    if (canon[a] < 0) {
      vector<int> st;
      for (int g = 0; g < 40320; g++) {
        int x = mp[g][a];
        canon[x] = a;
        if (x == a)
          st.push_back(g);
        if (back[x] < 0) {
          W ip;
          for (int i = 0; i < 8; i++)
            ip[perms[g][i]] = i;
          back[x] = lower_bound(perms.begin(), perms.end(), ip) - perms.begin();
        }
      }
      bases.push_back({a, std::move(st)});
    }
  vector<Pair> T;
  ll total = 0;
  for (auto &[a, st] : bases) {
    vector<bool> seen(966);
    for (int b = 0; b < 966; b++)
      if (!seen[b]) {
        for (int g : st)
          seen[mp[g][b]] = 1;
        if (b == a || b < a || canon[b] < a)
          continue;
        if (canon[b] == a) {
          int y = mp[back[b]][a], mn = 966;
          for (int g : st)
            mn = min(mn, (int)mp[g][y]);
          if (mn < b)
            continue;
        }
        Pair t{a, b, {}};
        for (int g = 0; g < 40320; g++) {
          int x = mp[g][a], y = mp[g][b];
          if ((x == a && y == b) || (x == b && y == a))
            t.stab.push_back(g);
        }
        total += 40320 / t.stab.size();
        T.push_back(std::move(t));
      }
  }
  if (total != 966 * 965 / 2)
    abort();
  sort(T.begin(), T.end(),
       [](auto &a, auto &b) { return tie(a.a, a.b) < tie(b.a, b.b); });
  return T;
}
ll det(vector<vector<ll>> A) {
  int n = A.size();
  ll prev = 1, sgn = 1;
  for (int k = 0; k < n - 1; k++) {
    int p = k;
    while (p < n && !A[p][k])
      p++;
    if (p == n)
      return 0;
    if (p != k) {
      swap(A[p], A[k]);
      sgn = -sgn;
    }
    ll z = A[k][k];
    for (int i = k + 1; i < n; i++)
      for (int j = k + 1; j < n; j++) {
        ll x = A[i][j] * z - A[i][k] * A[k][j];
        if (x % prev)
          abort();
        A[i][j] = x / prev;
      }
    for (int i = k + 1; i < n; i++)
      A[i][k] = 0;
    prev = z;
  }
  return sgn * A[n - 1][n - 1];
}
int det3(A3 a, A3 b, A3 c) {
  return a[0] * (b[1] * c[2] - b[2] * c[1]) -
         a[1] * (b[0] * c[2] - b[2] * c[0]) +
         a[2] * (b[0] * c[1] - b[1] * c[0]);
}
bool gfBasis(Pair t, int M[7][7], int &D) {
  int a[7][14] = {};
  int id[2] = {t.a, t.b};
  for (int r = 0; r < 7; r++)
    for (int i = 0; i < 2; i++)
      for (int j = 1; j <= 2; j++)
        a[r][2 * i + j - 1] = parts[3][id[i]][r + 1] == j;
  for (int r = 0; r < 7; r++)
    a[r][7 + r] = 1;
  D = 1;
  for (int j = 0; j < 7; j++) {
    if (j >= 4) {
      int u = 0;
      while (u < 7 && !a[j][7 + u])
        u++;
      if (u == 7)
        abort();
      for (int r = 0; r < 7; r++)
        a[r][j] = a[r][7 + u];
    }
    int p = j;
    while (p < 7 && !a[p][j])
      p++;
    if (p == 7)
      return false;
    if (p != j) {
      for (int k = 0; k < 14; k++)
        swap(a[p][k], a[j][k]);
      D = -D;
    }
    int z = a[j][j];
    D = md((ll)D * z);
    for (int k = 0; k < 14; k++)
      a[j][k] = md(a[j][k] * iv[z]);
    for (int i = 0; i < 7; i++)
      if (i != j && a[i][j]) {
        int f = a[i][j];
        for (int k = 0; k < 14; k++)
          a[i][k] = md(a[i][k] - f * a[j][k]);
      }
  }
  for (int i = 0; i < 7; i++)
    for (int j = 0; j < 7; j++)
      M[i][j] = a[i][7 + j];
  return true;
}
bool intBasis(Pair t, int M[7][7], ll &D) {
  vector<vector<ll>> H(7, vector<ll>(7));
  int id[2] = {t.a, t.b};
  for (int r = 0; r < 7; r++)
    for (int i = 0; i < 2; i++)
      for (int j = 1; j <= 2; j++)
        H[r][2 * i + j - 1] = parts[3][id[i]][r + 1] == j;
  D = 0;
  for (int a = 0; a < 7 && !D; a++)
    for (int b = a + 1; b < 7 && !D; b++)
      for (int c = b + 1; c < 7 && !D; c++) {
        for (int r = 0; r < 7; r++) {
          H[r][4] = r == a;
          H[r][5] = r == b;
          H[r][6] = r == c;
        }
        D = det(H);
      }
  if (!D)
    return false;
  for (int i = 0; i < 7; i++)
    for (int j = 0; j < 7; j++) {
      auto A = H;
      for (int r = 0; r < 7; r++)
        A[r][i] = r == j;
      M[i][j] = det(A);
    }
  return true;
}

Key key(Pair t, A4 bin, array<ll, 8> co) {
  ll g = 0;
  for (ll x : co)
    g = gcd(g, abs(x));
  for (ll &x : co)
    x /= g;
  Key best;
  best.fill(255);
  int id[6] = {bin[0], bin[1], bin[2], bin[3], t.a, t.b};
  for (int s : {1, -1}) {
    int L[6][3] = {}, v[6][3] = {}, k = 0;
    for (int j = 0; j < 6; j++) {
      int q = j < 4 ? 2 : 3;
      for (int x = 1; x < q; x++)
        L[j][x] = s * co[j < 4 ? 4 + j : 2 * (j - 4) + x - 1];
      int z = *min_element(L[j], L[j] + q);
      k -= z;
      for (int x = 0; x < q; x++)
        L[j][x] -= z;
      copy(L[j], L[j] + q, v[j]);
      sort(v[j], v[j] + q);
    }
    if (k <= 0 || k > 255)
      abort();
    int order[6] = {0, 1, 2, 3, 4, 5};
    auto lt = [&](int a, int b) {
      return lexicographical_compare(v[a], v[a] + (a < 4 ? 2 : 3), v[b],
                                     v[b] + (b < 4 ? 2 : 3));
    };
    do {
      if (!is_sorted(order, order + 4, lt))
        continue;
      do {
        if (!is_sorted(order + 4, order + 6, lt))
          continue;
        Key now;
        int n = 0;
        now[n++] = 6;
        now[n++] = k;
        for (int j : order) {
          int q = j < 4 ? 2 : 3;
          now[n++] = q - 1;
          for (int x = 1; x < q; x++) {
            if (v[j][x] > 255)
              abort();
            now[n++] = v[j][x];
          }
        }
        now[n++] = 8;
        bool skip = false;
        for (int i = 0; i < n; i++) {
          if (now[i] < best[i])
            break;
          if (now[i] > best[i]) {
            skip = true;
            break;
          }
        }
        if (skip)
          continue;
        array<array<unsigned char, 6>, 8> R;
        for (int r = 0; r < 8; r++)
          for (int j = 0; j < 6; j++) {
            int u = order[j], q = u < 4 ? 2 : 3;
            R[r][j] = L[u][parts[q][id[u]][r]];
          }
        sort(R.begin(), R.end());
        for (auto r : R)
          for (auto x : r)
            now[n++] = x;
        if (n != 65)
          abort();
        best = min(best, now);
      } while (next_permutation(order + 4, order + 6));
    } while (next_permutation(order, order + 4));
  }
  if (best[0] != 6)
    abort();
  return best;
}
int triidx(int a, int b, int c) {
  return c * (c - 1) * (c - 2) / 6 + b * (b - 1) / 2 + a;
}
int quadidx(A4 b) {
  return b[3] * (b[3] - 1) * (b[3] - 2) * (b[3] - 3) / 24 +
         triidx(b[0], b[1], b[2]);
}
int main(int argc, char **argv) {
  binary_output();
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  init();
  bool decode = argc > 1 && string(argv[1]) == "decode";
  bool primary = argc < 2 || string(argv[1]) == "primary";
  auto T = primary ? chainPairs() : directPairs();
  cerr << "high pair orbits " << T.size() << "\n";
  if (argc > 2 && string(argv[2]) == "pairs") {
    for (auto &t : T)
      cout << t.a << " " << t.b << " " << t.stab.size() << "\n";
    return 0;
  }
  if (decode) {
    int prev = -1;
    int X[127][7];
    ll D = 0;
    char buf[6];
    while (cin.read(buf, 6)) {
      uint64_t z = 0;
      for (int j = 0; j < 6; j++)
        z |= (uint64_t)(unsigned char)buf[j] << (8 * j);
      A4 b;
      for (int q = 3; q >= 0; q--) {
        b[q] = z & 127;
        z >>= 7;
      }
      int tt = z;
      if (tt < 0 || tt >= (int)T.size() || b[3] >= 127 ||
          !is_sorted(b.begin(), b.end()) ||
          adjacent_find(b.begin(), b.end()) != b.end())
        abort();
      auto &t = T[tt];
      if (tt != prev) {
        int M[7][7];
        if (!intBasis(t, M, D))
          abort();
        for (int i = 0; i < 127; i++)
          for (int r = 0; r < 7; r++) {
            int x = 0;
            for (int j = 0; j < 7; j++)
              x += M[r][j] * parts[2][i][j + 1];
            X[i][r] = x;
          }
        prev = tt;
      }
      A3 L[4];
      for (int q = 0; q < 4; q++)
        L[q] = {X[b[q]][4], X[b[q]][5], X[b[q]][6]};
      array<ll, 8> co{};
      co[4] = det3(L[1], L[2], L[3]);
      co[5] = -det3(L[0], L[2], L[3]);
      co[6] = det3(L[0], L[1], L[3]);
      co[7] = -det3(L[0], L[1], L[2]);
      for (int r = 0; r < 4; r++)
        for (int q = 0; q < 4; q++)
          co[r] -= co[q + 4] * X[b[q]][r];
      for (int q = 4; q < 8; q++)
        co[q] *= D;
      for (int r = 0; r < 8; r++)
        if (!co[r] || (r < 4 && r % 2 && co[r] == co[r - 1]))
          abort();
      Key K = key(t, b, co);
      for (auto v : K)
        cout << int(v) << " ";
      cout << "\n";
    }
    if (cin.gcount() != 0)
      abort();
    return 0;
  }
  vector<uint64_t> encoded;
  bool compact = argc > 4 && string(argv[4]) == "compact";
  int lo = argc > 2 ? atoi(argv[2]) : 0,
      hi = argc > 3 && string(argv[3]) != "all" ? atoi(argv[3]) : int(T.size());
  hi = min(hi, (int)T.size());
  ll r4 = 0, cand = 0, valid = 0;
  for (int tt = lo; tt < hi; tt++) {
    auto &t = T[tt];
    int M[7][7], dg = 0;
    ll D = 0;
    if (primary) {
      if (!gfBasis(t, M, dg))
        continue;
    } else if (!intBasis(t, M, D))
      continue;
    r4++;
    int X[127][7] = {};
    A3 L[127];
    for (int i = 0; i < 127; i++) {
      for (int r = 0; r < 7; r++) {
        ll z = 0;
        for (int j = 0; j < 7; j++)
          z += (ll)M[r][j] * parts[2][i][j + 1];
        X[i][r] = primary ? md(z) : z;
      }
      L[i] = {X[i][4], X[i][5], X[i][6]};
    }
    vector<int> ds(127 * 126 * 125 / 6);
    for (int k = 2; k < 127; k++)
      for (int j = 1; j < k; j++)
        for (int i = 0; i < j; i++) {
          int d = det3(L[i], L[j], L[k]);
          ds[triidx(i, j, k)] = primary ? md(d) : d;
        }
    vector<bool> done(primary ? 0 : 127 * 126 * 125 * 124 / 24);
    for (int l = 3; l < 127; l++)
      for (int k = 2; k < l; k++)
        for (int j = 1; j < k; j++) {
          int a0 = ds[triidx(j, k, l)];
          if (!a0)
            continue;
          for (int i = 0; i < j; i++) {
            int a1 = ds[triidx(i, k, l)], a2 = ds[triidx(i, j, l)],
                a3 = ds[triidx(i, j, k)];
            if (!a1 || !a2 || !a3)
              continue;
            A4 b = {i, j, k, l};
            array<ll, 8> co{};
            co[4] = a0;
            co[5] = -a1;
            co[6] = a2;
            co[7] = -a3;
            bool ok = true;
            for (int r = 0; r < 4; r++) {
              ll z = 0;
              for (int q = 0; q < 4; q++)
                z -= co[q + 4] * X[b[q]][r];
              co[r] = primary ? md(z) : z;
              if (!co[r] || (r % 2 && co[r] == co[r - 1])) {
                ok = false;
                break;
              }
            }
            if (!ok)
              continue;
            if (primary) {
              for (ll &x : co) {
                x = cen(md(x * dg));
                if (abs(x) > 32)
                  abort();
              }
            } else {
              for (int q = 4; q < 8; q++)
                co[q] *= D;
              ll g = 0;
              for (ll x : co)
                g = gcd(g, abs(x));
              for (ll &x : co) {
                x /= g;
                if (abs(x) > 32)
                  abort();
              }
            }
            cand++;
            if (primary) {
              for (int f : t.stab) {
                A4 z;
                for (int q = 0; q < 4; q++)
                  z[q] = mb[f][b[q]];
                sort(z.begin(), z.end());
                if (z < b) {
                  ok = false;
                  break;
                }
              }
              if (!ok)
                continue;
            } else {
              int id = quadidx(b);
              if (done[id])
                continue;
              for (int f : t.stab) {
                A4 z;
                for (int q = 0; q < 4; q++)
                  z[q] = mb[f][b[q]];
                sort(z.begin(), z.end());
                done[quadidx(z)] = true;
              }
            }
            valid++;
            if (compact) {
              A4 z = b;
              for (int f : t.stab) {
                A4 w;
                for (int q = 0; q < 4; q++)
                  w[q] = mb[f][b[q]];
                sort(w.begin(), w.end());
                z = min(z, w);
              }
              uint64_t v = tt;
              for (int j : z)
                v = (v << 7) | j;
              if (v >> 48)
                abort();
              encoded.push_back(v);
            } else {
              Key z = key(t, b, co);
              cout.write((char *)z.data(), 65);
            }
          }
        }
    // Emit compact identifiers in increasing numerical order.
    sort(encoded.begin(), encoded.end());
    assert(adjacent_find(encoded.begin(), encoded.end()) == encoded.end());
    for (uint64_t v : encoded)
      for (int j = 0; j < 6; j++)
        cout.put((v >> (8 * j)) & 255);
    encoded.clear();
    if (tt % 10 == 0)
      cerr << "pair " << tt << " valid " << valid << "\n";
  }
  cerr << "range " << lo << " " << hi << " rank4 " << r4 << " valid_before "
       << cand << " orbits " << valid << "\n";
}
