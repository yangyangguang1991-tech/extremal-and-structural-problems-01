// Exhaust antichain bases with up to four active settings and excess at most
// eight.
#include "core.hpp"
using UInt128 = unsigned __int128;

int main() {
  set<Key> planes;
  for (int s = 2; s <= 8; s++)
    for (auto &r : profiles(s)) {
      if (r.size() > 4)
        continue;
      auto X = grids(r);
      M F;
      for (auto &x : X)
        F.push_back(feature(r, x));
      int n = X.size();
      vector<UInt128> adj(n);
      for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
          bool le = true, ge = true;
          for (int k = 0; k < (int)r.size(); k++) {
            le &= X[i][k] <= X[j][k];
            ge &= X[i][k] >= X[j][k];
          }
          if (!le && !ge)
            adj[i] |= (UInt128(1)) << j;
        }
      V chosen;
      long long bases = 0, good = 0;
      set<Key> local;
      function<void(UInt128, int)> rec = [&](UInt128 opts, int left) {
        if (!left) {
          bases++;
          array<int, 8> normal{};
          if (!positive_normal(F, chosen, s, normal))
            return;
          Plane P;
          int pos = 0;
          for (int m : r) {
            V t = {0};
            for (int j = 0; j < m; j++) {
              int x = normal[pos++];
              if (x <= t.back())
                return;
              t.push_back(x);
            }
            P.tau.push_back(t);
          }
          P.k = 0;
          for (int i = 0; i < s; i++)
            P.k += normal[i] * F[chosen[0]][i];
          if (P.k <= 0)
            return;
          int g = P.k;
          for (auto &a : P.tau)
            for (int x : a)
              g = gcd(g, x);
          P.k /= g;
          for (auto &a : P.tau)
            for (int &x : a)
              x /= g;
          good++;
          local.insert(canonicalPlane(P));
          return;
        }
        while (opts) {
          if ((__builtin_popcountll(uint64_t(opts)) +
               __builtin_popcountll(uint64_t(opts >> 64))) < left)
            return;
          int i = (uint64_t(opts) ? __builtin_ctzll(uint64_t(opts))
                                  : 64 + __builtin_ctzll(uint64_t(opts >> 64)));
          opts &= opts - 1;
          chosen.push_back(i);
          rec(opts & adj[i], left - 1);
          chosen.pop_back();
        }
      };
      rec(n == 128 ? ~UInt128(0) : (((UInt128(1)) << n) - 1), s);
      planes.insert(local.begin(), local.end());
      cout << "s " << s << " profile ";
      for (int x : r)
        cout << x << ',';
      cout << " antichain bases " << bases << " positive " << good << " planes "
           << local.size() << endl;
    }
  save("low-planes.txt", planes);
  cout << "PLANES " << planes.size() << endl;
  produce("low", planes);
}
