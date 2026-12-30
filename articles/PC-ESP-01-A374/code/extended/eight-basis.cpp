// Canonical binary bases by lexicographic prefix pruning and incremental rank.
#include "common.hpp"
using namespace std;
using U = uint8_t;
using Key = uint64_t;
int pc[256], inv[101];
struct Basis {
  U piv = 0;
  array<array<U, 8>, 8> row{};
  bool add(U x) {
    array<int, 8> v;
    for (int i = 0; i < 8; i++)
      v[i] = (x >> (7 - i)) & 1;
    for (int j = 0; j < 8; j++)
      if (v[j]) {
        int c = v[j];
        if (piv & (1 << j)) {
          for (int k = j + 1; k < 8; k++)
            v[k] = (v[k] + 101 - c * row[j][k] % 101) % 101;
        } else {
          piv |= 1 << j;
          for (int k = j; k < 8; k++)
            row[j][k] = v[k] * inv[c] % 101;
          return true;
        }
      }
    return false;
  }
};
struct Plane {
  int idx, k, C;
  array<int, 8> a;
  vector<U> R;
  array<U, 8> G{};
  int ng = 0;
  bool ref = false;
};
array<U, 8> A{};
uint64_t levels[9], rankfail, canfail;
bool less_image(int d, int r, int rem, const array<U, 8> &G, int ng,
                bool flip) {
  if (d == r)
    return false;
  int best = 256, choice = 0;
  for (int j = 0; j < r; j++)
    if (rem >> j & 1) {
      int x = A[j] ^ (flip ? 255 : 0), b = 0;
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
  if (best < A[d])
    return true;
  if (best > A[d])
    return false;
  if (ng == 8) {
    array<int, 8> v{};
    int n = 0;
    for (int j = 0; j < r; j++)
      if (rem >> j & 1) {
        int x = A[j] ^ (flip ? 255 : 0), b = 0;
        for (int i = 0; i < 8; i++)
          b = (b << 1) | bool(G[i] & x);
        v[n++] = b;
      }
    sort(v.begin(), v.begin() + n);
    for (int j = 0; j < n; j++) {
      if (v[j] < A[d + j])
        return true;
      if (v[j] > A[d + j])
        return false;
    }
    return false;
  }
  for (int q = choice; q; q &= q - 1) {
    int j = __builtin_ctz(q), x = A[j] ^ (flip ? 255 : 0);
    array<U, 8> H{};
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
bool canonical(const Plane &P, int r) {
  return !less_image(0, r, (1 << r) - 1, P.G, P.ng, false) &&
         (!P.ref || !less_image(0, r, (1 << r) - 1, P.G, P.ng, true));
}
void emit(int r) {
  Key K = 0;
  for (int i = 0; i < r; i++)
    K = (K << 8) | A[i];
  cout << hex << setw(16) << setfill('0') << K << dec << '\n';
}
bool emitkeys = true, orderly = true;
void dfs(const Plane &P, int r, int start, const Basis &B) {
  if (r == 8) {
    levels[r]++;
    if (emitkeys)
      emit(r);
    return;
  }
  for (int i = start; i <= int(P.R.size()) - (8 - r); i++) {
    A[r] = P.R[i];
    Basis C = B;
    if (!C.add(A[r])) {
      rankfail++;
      continue;
    }
    if ((orderly || r == 7) && !canonical(P, r + 1)) {
      canfail++;
      continue;
    }
    if (r < 7)
      levels[r + 1]++;
    dfs(P, r + 1, i + 1, C);
  }
}
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for (int i = 1; i < 256; i++)
    pc[i] = pc[i >> 1] + (i & 1);
  inv[1] = 1;
  for (int i = 2; i < 101; i++)
    inv[i] = (101 - (101 / i) * inv[101 % i] % 101) % 101;
  int lo = argc > 1 ? atoi(argv[1]) : 0,
      hi = argc > 2 ? atoi(argv[2]) : INT_MAX;
  string mode = argc > 3 ? argv[3] : "orderly";
  orderly = mode != "direct";
  emitkeys = !(argc > 4 && string(argv[4]) == "count");
  int idx, k;
  while (cin >> idx >> k) {
    Plane P;
    P.idx = idx;
    P.k = k;
    int W = 0;
    for (int &i : P.a) {
      cin >> i;
      W += i;
    }
    cin >> P.C;
    if (idx < lo || idx > hi)
      continue;
    for (int m = 0; m < 256; m++) {
      int sum = 0;
      for (int i = 0; i < 8; i++)
        if (m >> (7 - i) & 1)
          sum += P.a[i];
      if (sum == k)
        P.R.push_back(m);
    }
    assert(int(P.R.size()) == P.C);
    P.ref = (2 * k == W);
    for (int i = 0; i < 8;) {
      int j = i + 1;
      while (j < 8 && P.a[i] == P.a[j])
        j++;
      P.G[P.ng++] = ((1 << (j - i)) - 1) << (8 - j);
      i = j;
    }
    fill(begin(levels), end(levels), 0);
    rankfail = canfail = 0;
    if (emitkeys) {
      cout << "P " << idx << ' ' << k;
      for (int w : P.a)
        cout << ' ' << w;
      cout << ' ' << P.C << '\n';
    }
    dfs(P, 0, 0, Basis{});
    cout << "C " << idx << ' ' << levels[8] << '\n';
    cerr << "plane " << idx << " C " << P.C << " count " << levels[8]
         << " levels";
    for (int i = 1; i <= 8; i++)
      cerr << ' ' << levels[i];
    cerr << " rankfail " << rankfail << " canfail " << canfail << '\n';
  }
}
