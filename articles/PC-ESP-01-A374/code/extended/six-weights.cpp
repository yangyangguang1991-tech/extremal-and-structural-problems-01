// Primitive binary weights with within-level differences spanning a hyperplane.
#include "common.hpp"
using namespace std;
using A = array<int, 6>;
using U = uint64_t;
using L = long long;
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
  bool add(int mask, int base) {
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
          return true;
        }
        int t = v[j];
        for (int k = j; k < 6; k++)
          v[k] = (v[k] - t * a[j][k] % 101 + 101) % 101;
      }
    return false;
  }
};
struct IRank {
  vector<A> a;
  int r = 0;
  void add(int mask, int base) {
    A v;
    for (int j = 0; j < 6; j++)
      v[j] = (mask >> j & 1) - (base >> j & 1);
    for (auto &b : a) {
      int j = find_if(b.begin(), b.end(), [](int x) { return x; }) - b.begin();
      if (!v[j])
        continue;
      int u = b[j], t = v[j], g = gcd(abs(u), abs(t));
      for (int k = 0; k < 6; k++)
        v[k] = v[k] * (u / g) - b[k] * (t / g);
      int h = 0;
      for (int k = 0; k < 6; k++)
        h = gcd(h, abs(v[k]));
      if (h)
        for (int k = 0; k < 6; k++)
          v[k] /= h;
    }
    int j = find_if(v.begin(), v.end(), [](int x) { return x; }) - v.begin();
    if (j == 6)
      return;
    auto it = lower_bound(a.begin(), a.end(), j, [](A b, int j) {
      return (find_if(b.begin(), b.end(), [](int x) { return x; }) -
              b.begin()) < j;
    });
    a.insert(it, v);
    r++;
  }
};
int sums[64];
void sum6(const A &a) {
  sums[0] = 0;
  for (int i = 1; i < 64; i++)
    sums[i] = sums[i & (i - 1)] + a[__builtin_ctz(i)];
}
bool primitive(A a) {
  int g = 0;
  for (int x : a)
    g = gcd(g, x);
  return g == 1;
}
bool valid(A a, bool independent) {
  if (!primitive(a))
    return false;
  sum6(a);
  int seen[289];
  fill(seen, seen + 289, -1);
  if (independent) {
    IRank r;
    for (int i = 0; i < 64; i++) {
      int s = sums[i];
      if (seen[s] >= 0) {
        r.add(i, seen[s]);
        if (r.r == 5)
          return true;
      } else
        seen[s] = i;
    }
  } else {
    Rank r;
    for (int i = 0; i < 64; i++) {
      int s = sums[i];
      if (seen[s] >= 0) {
        r.add(i, seen[s]);
        if (r.r == 5)
          return true;
      } else
        seen[s] = i;
    }
  }
  return false;
}
vector<A> gen(bool independent) {
  vector<A> out;
  A a{};
  L tried = 0;
  function<void(int, int)> rec = [&](int t, int lo) {
    if (t == 5) {
      int sm = accumulate(a.begin(), a.begin() + 5, 0);
      if (!independent) {
        for (int x = lo; x <= min(48, sm); x++) {
          a[5] = x;
          tried++;
          if (valid(a, 0))
            out.push_back(a);
        }
      } else {
        bool seen[49]{};
        int ss[32] = {};
        for (int i = 1; i < 32; i++)
          ss[i] = ss[i & (i - 1)] + a[__builtin_ctz(i)];
        for (int i = 0; i < 32; i++)
          for (int j = 0; j < i; j++) {
            int v = abs(ss[i] - ss[j]);
            if (v >= lo && v <= 48)
              seen[v] = true;
          }
        for (int x = lo; x <= 48; x++)
          if (seen[x]) {
            a[5] = x;
            tried++;
            if (valid(a, 1))
              out.push_back(a);
          }
      }
      return;
    }
    for (int x = lo; x <= 48; x++) {
      a[t] = x;
      rec(t + 1, x);
    }
  };
  rec(0, 1);
  cerr << "tried " << tried << " weights " << out.size() << "\n";
  return out;
}
int main(int argc, char **argv) {
  bool ind = argc > 1;
  auto W = gen(ind);
  for (auto a : W) {
    for (int x : a)
      cout << x << ' ';
    cout << '\n';
  }
}
