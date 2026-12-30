// Project two binary partitions modulo a triple of ternary partitions.
#include "common.hpp"
using namespace std;
using U = uint16_t;
using W = array<int, 8>;
using Key = array<unsigned char, 56>;
const int P = 257;
int mod(int x) {
  x %= P;
  return x < 0 ? x + P : x;
}
int cen(int x) {
  x = mod(x);
  return x > 128 ? x - P : x;
}
int inv[P];
vector<W> perms, parts[4];
vector<array<U, 966>> mp;
vector<array<unsigned char, 127>> mb;
unordered_map<int, int> idx[4];
int enc(W w) {
  int x = 0;
  for (int i = 0; i < 8; i++)
    x = x * 3 + w[i];
  return x;
}
W norm(W w) {
  int l[3] = {-1, -1, -1}, k = 0;
  for (int &x : w) {
    if (l[x] < 0)
      l[x] = k++;
    x = l[x];
  }
  return w;
}
void gen(W w, int i, int k, int q) {
  if (i == 8) {
    if (k == q) {
      idx[q][enc(w)] = parts[q].size();
      parts[q].push_back(w);
    }
    return;
  }
  for (int j = 0; j <= k && j < q; j++) {
    w[i] = j;
    gen(w, i + 1, max(k, j + 1), q);
  }
}
struct Base {
  int a;
  vector<int> stab;
  vector<int> trans, rep;
  vector<vector<int>> st2;
  vector<vector<int>> to;
};
vector<Base> bases;
vector<int> canon, firstT, baseID;
struct Triple {
  int a, b, c;
  vector<int> stab;
};
vector<Triple> build() {
  W p = {0, 1, 2, 3, 4, 5, 6, 7};
  do {
    perms.push_back(p);
  } while (next_permutation(p.begin(), p.end()));
  gen({}, 1, 1, 2);
  gen({}, 1, 1, 3);
  mp.resize(perms.size());
  mb.resize(perms.size());
  for (int g = 0; g < (int)perms.size(); g++) {
    for (int q : {2, 3})
      for (int j = 0; j < (int)parts[q].size(); j++) {
        W w;
        for (int i = 0; i < 8; i++)
          w[i] = parts[q][j][perms[g][i]];
        int y = idx[q][enc(norm(w))];
        if (q == 2)
          mb[g][j] = y;
        else
          mp[g][j] = y;
      }
  }
  canon.assign(966, -1);
  firstT.assign(966, -1);
  baseID.assign(966, -1);
  for (int a = 0; a < 966; a++)
    if (canon[a] < 0) {
      Base b;
      b.a = a;
      b.to.resize(966);
      for (int g = 0; g < 40320; g++) {
        int x = mp[g][a];
        canon[x] = a;
        b.to[x].push_back(g);
        if (x == a)
          b.stab.push_back(g);
        if (firstT[x] < 0) { // inverse group map target -> representative
          W ip;
          for (int i = 0; i < 8; i++)
            ip[perms[g][i]] = i;
          firstT[x] =
              lower_bound(perms.begin(), perms.end(), ip) - perms.begin();
        }
      }
      b.trans.assign(966, -1);
      b.rep.assign(966, -1);
      b.st2.resize(966);
      for (int j = 0; j < 966; j++)
        if (b.rep[j] < 0) {
          for (int g : b.stab) {
            int x = mp[g][j];
            b.rep[x] = j;
            if (x == j)
              b.st2[j].push_back(g);
            if (b.trans[x] < 0) {
              W ip;
              for (int i = 0; i < 8; i++)
                ip[perms[g][i]] = i;
              b.trans[x] =
                  lower_bound(perms.begin(), perms.end(), ip) - perms.begin();
            }
          }
        }
      baseID[a] = bases.size();
      bases.push_back(std::move(b));
    }
  vector<Triple> T;
  long long ordered = 0;
  for (auto &B : bases) {
    int a = B.a;
    for (int b = 0; b < 966; b++)
      if (B.rep[b] == b && b != a) {
        vector<bool> seen(966);
        for (int c = 0; c < 966; c++)
          if (!seen[c]) {
            for (int g : B.st2[b])
              seen[mp[g][c]] = 1;
            if (c == a || c == b)
              continue;
            ordered++;
            array<int, 3> v = {a, b, c}, h = v;
            sort(v.begin(), v.end());
            bool ok = true;
            do {
              int x = canon[v[0]], g = firstT[v[0]], y = mp[g][v[1]],
                  z = mp[g][v[2]];
              auto &BB = bases[baseID[x]];
              int j = BB.trans[y];
              z = mp[j][z];
              y = BB.rep[y];
              int z0 = 966;
              for (int f : BB.st2[y])
                z0 = min(z0, (int)mp[f][z]);
              if (array<int, 3>{x, y, z0} < h) {
                ok = false;
                break;
              }
            } while (next_permutation(v.begin(), v.end()));
            if (!ok)
              continue;
            vector<int> stab;
            for (int target : h)
              for (int g : B.to[target]) {
                array<int, 3> x = {mp[g][a], mp[g][b], mp[g][c]};
                sort(x.begin(), x.end());
                auto y = h;
                sort(y.begin(), y.end());
                if (x == y)
                  stab.push_back(g);
              }
            T.push_back({a, b, c, std::move(stab)});
          }
      }
  }
  cerr << "parts " << parts[2].size() << " " << parts[3].size() << " bases "
       << bases.size() << " ordered " << ordered << " triples " << T.size()
       << endl;
  return T;
}
// 7x7 invertible completion of six ternary level columns.
bool basis(const Triple &t, int out[7][7], int &det) {
  int a[7][14] = {};
  int ids[3] = {t.a, t.b, t.c};
  for (int r = 0; r < 7; r++)
    for (int i = 0; i < 3; i++)
      for (int j = 1; j <= 2; j++)
        a[r][2 * i + j - 1] = (parts[3][ids[i]][r + 1] == j);
  for (int r = 0; r < 7; r++)
    a[r][7 + r] = 1;
  det = 1;
  for (int j = 0; j < 6; j++) {
    int p = j;
    while (p < 7 && !a[p][j])
      p++;
    if (p == 7)
      return false;
    if (p != j) {
      for (int k = 0; k < 14; k++)
        swap(a[p][k], a[j][k]);
      det = -det;
    }
    int x = a[j][j];
    det = mod(det * x);
    for (int k = 0; k < 14; k++)
      a[j][k] = mod(a[j][k] * inv[x]);
    for (int i = 0; i < 7; i++)
      if (i != j && a[i][j]) {
        int f = a[i][j];
        for (int k = 0; k < 14; k++)
          a[i][k] = mod(a[i][k] - f * a[j][k]);
      }
  }
  // pick standard unit completing basis; column six is current transform of it.
  int u = 0;
  while (!a[6][7 + u])
    u++;
  for (int r = 0; r < 7; r++)
    a[r][6] = a[r][7 + u];
  int x = a[6][6];
  det = mod(det * x);
  for (int k = 0; k < 14; k++)
    a[6][k] = mod(a[6][k] * inv[x]);
  for (int i = 0; i < 6; i++) {
    int f = a[i][6];
    for (int k = 0; k < 14; k++)
      a[i][k] = mod(a[i][k] - f * a[6][k]);
  }
  for (int i = 0; i < 7; i++)
    for (int j = 0; j < 7; j++)
      out[i][j] = a[i][7 + j];
  return true;
}
Key key(const Triple &t, int b, int c, array<int, 8> co) {
  int g = 0;
  for (int v : co)
    g = gcd(g, abs(v));
  for (int &v : co)
    v /= g;
  Key best;
  best.fill(255);
  int ids[5] = {b, c, t.a, t.b, t.c};
  for (int sign : {1, -1}) {
    int level[5][3] = {}, k = 0;
    for (int j = 0; j < 5; j++) {
      int q = j < 2 ? 2 : 3;
      for (int x = 1; x < q; x++)
        level[j][x] = sign * co[j < 2 ? 6 + j : 2 * (j - 2) + x - 1];
      int z = *min_element(level[j], level[j] + q);
      k -= z;
      for (int x = 0; x < q; x++)
        level[j][x] -= z;
    }
    int order[5] = {0, 1, 2, 3, 4};
    do {
      do {
        Key now;
        int ix = 0;
        now[ix++] = 5;
        now[ix++] = k;
        for (int j : order) {
          int q = j < 2 ? 2 : 3;
          now[ix++] = q - 1;
          int v[3];
          copy(level[j], level[j] + q, v);
          sort(v, v + q);
          for (int x = 1; x < q; x++)
            now[ix++] = v[x];
        }
        now[ix++] = 8;
        array<array<unsigned char, 5>, 8> R;
        for (int r = 0; r < 8; r++)
          for (int j = 0; j < 5; j++) {
            int u = order[j], q = u < 2 ? 2 : 3;
            R[r][j] = level[u][parts[q][ids[u]][r]];
          }
        sort(R.begin(), R.end());
        for (auto r : R)
          for (auto y : r)
            now[ix++] = y;
        assert(ix == 56);
        best = min(best, now);
      } while (next_permutation(order + 2, order + 5));
    } while (next_permutation(order, order + 2));
  }
  return best;
}
int main(int argc, char **argv) {
  binary_output();
  for (int i = 1; i < P; i++)
    for (int j = 1; j < P; j++)
      if (i * j % P == 1) {
        inv[i] = j;
        break;
      }
  auto T = build();
  int lo = argc > 1 ? atoi(argv[1]) : 0,
      hi = argc > 2 ? atoi(argv[2]) : T.size();
  hi = min(hi, (int)T.size());
  long long rank6 = 0, pairs = 0, valid = 0;
  vector<Key> keys;
  for (int tt = lo; tt < hi; tt++) {
    auto &t = T[tt];
    int M[7][7], det;
    if (!basis(t, M, det))
      continue;
    rank6++;
    int X[127][7] = {};
    for (int i = 0; i < 127; i++)
      for (int r = 0; r < 7; r++)
        for (int j = 0; j < 7; j++)
          X[i][r] = mod(X[i][r] + M[r][j] * parts[2][i][j + 1]);
    for (int b = 0; b < 127; b++)
      if (X[b][6])
        for (int c = b + 1; c < 127; c++)
          if (X[c][6]) {
            int r = X[b][6], s = X[c][6];
            array<int, 8> co;
            bool ok = true;
            for (int j = 0; j < 6; j++) {
              co[j] = mod(r * X[c][j] - s * X[b][j]);
              if (!co[j] || (j % 2 && co[j] == co[j - 1])) {
                ok = false;
                break;
              }
            }
            if (!ok)
              continue;
            pairs++;
            for (int f : t.stab) {
              int u = mb[f][b], v = mb[f][c];
              if (u > v)
                swap(u, v);
              if (pair<int, int>{u, v} < pair<int, int>{b, c}) {
                ok = false;
                break;
              }
            }
            if (!ok)
              continue;
            valid++;
            co[6] = s;
            co[7] = -r;
            for (int &x : co) {
              x = cen(det * x);
              assert(abs(x) <= 32);
            }
            keys.push_back(key(t, b, c, co));
          }
    if (tt % 1000 == 0)
      cerr << "at " << tt << " valid " << valid << endl;
  }
  sort(keys.begin(), keys.end());
  assert(adjacent_find(keys.begin(), keys.end()) == keys.end());
  for (auto &k : keys)
    cout.write((char *)k.data(), k.size());
  cerr << "range " << lo << " " << hi << " rank6 " << rank6
       << " valid before quotient " << pairs << " orbits " << valid << endl;
}
