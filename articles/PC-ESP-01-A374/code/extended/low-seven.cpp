// Build the planes of excess two through six for the seven-label search.
#include "core.hpp"

int main() {
  set<Key> planes;
  for (int s = 2; s <= 6; s++)
    for (auto &r : profiles(s)) {
      auto X = grids(r);
      M F;
      for (auto &x : X)
        F.push_back(feature(r, x));
      int n = X.size();
      vector<uint64_t> adj(n);
      for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
          bool le = true, ge = true;
          for (int k = 0; k < (int)r.size(); k++) {
            le &= X[i][k] <= X[j][k];
            ge &= X[i][k] >= X[j][k];
          }
          if (!le && !ge)
            adj[i] |= 1ull << j;
        }
      V chosen;
      long long bases = 0, good = 0;
      set<Key> local;
      function<void(uint64_t, int)> rec = [&](uint64_t opts, int left) {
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
          if (__builtin_popcountll(opts) < left)
            return;
          int i = __builtin_ctzll(opts);
          opts &= opts - 1;
          chosen.push_back(i);
          rec(opts & adj[i], left - 1);
          chosen.pop_back();
        }
      };
      rec(n == 64 ? ~0ull : ((1ull << n) - 1), s);
      planes.insert(local.begin(), local.end());
      cout << "s " << s << " profile ";
      for (int x : r)
        cout << x << ',';
      cout << " antichain bases " << bases << " positive " << good << " planes "
           << local.size() << endl;
    }
  save("seven-planes.txt", planes);
  cout << "PLANES " << planes.size() << endl;
}
