// Exact three-setting search on the 3 x 4 grid. C++17, one thread.
// Input: the output of three.py. Output: one canonical tight-set key per line.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>

using namespace std;
using Z = int64_t;
using Bits = uint64_t;
using Vec = array<Z, 6>;
using Space = vector<Vec>;
using Row = array<int, 12>;
using Block = array<uint16_t, 11>; // arity followed by sorted contact masks
using Key = array<Block, 3>;

static void check(bool ok) {
    if (!ok) throw runtime_error("Failed exact search invariant");
}

static Z dot(const Vec &a, const Vec &b) {
    return inner_product(a.begin(), a.end(), b.begin(), Z(0));
}

static Z normalize(Vec &v, bool projective) {
    Z g = 0;
    for (Z x: v) g = gcd(g, x);
    if (g == 0) return 0;
    if (projective) {
        for (Z x: v) if (x) {
            if (x < 0) g = -g;
            break;
        }
    }
    for (Z &x: v) x /= g;
    return g;
}

// Rank inputs consist only of grid normals (at most 6 columns, entries <=1),
// anchor bases (rank <=4, entries <=32), or projected normals (rank <=3,
// entries <=192 by the input check and projection onto a kernel line).
// Their maximal minors have absolute value bounded by 6!, 4!*32^4 or
// 3!*192^3, respectively. The prime exceeds all three bounds.
struct Basis {
    array<Vec, 6> pivots{};
    int n = 0;
    void add(Vec v) {
        constexpr Z P = 1000000007;
        for (int i = 0; i < 6; ++i) if (v[i]) {
            auto &b = pivots[i];
            if (!b[i]) {
                b = v;
                ++n;
                return;
            }
            for (int j = i + 1; j < 6; ++j)
                v[j] = (b[i]*v[j] - v[i]*b[j]) % P;
            v[i] = 0;
        }
    }
};

static Vec project(const Vec &r, const Space &u) {
    Vec v{};
    for (size_t i = 0; i < u.size(); ++i) v[i] = dot(r, u[i]);
    return v;
}

// Signed minors of one to three independent projected normals.
static Vec kernel(int d, const Vec &a, const Vec &b, const Vec &c) {
    Vec out{};
    for (int k = 0; k < d; ++k) {
        int idx[3]{}, n = 0;
        for (int j = 0; j < d; ++j) if (j != k) idx[n++] = j;
        int i = idx[0], j = idx[1], l = idx[2];
        Z det = a[i];
        if (d == 3) det = a[i]*b[j] - a[j]*b[i];
        if (d == 4) det = a[i]*(b[j]*c[l] - b[l]*c[j])
                         - a[j]*(b[i]*c[l] - b[l]*c[i])
                         + a[l]*(b[i]*c[j] - b[j]*c[i]);
        out[k] = k % 2 ? -det : det;
    }
    return out;
}

static set<Vec> lines(const Space &normals, const Space &u) {
    set<Vec> distinct;
    for (const Vec &r: normals) {
        auto v = project(r, u);
        if (normalize(v, true)) distinct.insert(v);
    }
    vector<Vec> ns(distinct.begin(), distinct.end());
    int d = int(u.size());
    set<Vec> result;
    auto save = [&](Vec v) {
        if (normalize(v, true)) result.insert(v);
    };
    for (size_t i = 0; i < ns.size(); ++i) {
        if (d == 2) save(kernel(d, ns[i], {}, {}));
        else for (size_t j = 0; j < i; ++j) {
            if (d == 3) save(kernel(d, ns[i], ns[j], {}));
            else for (size_t k = 0; k < j; ++k)
                save(kernel(d, ns[i], ns[j], ns[k]));
        }
    }
    return result;
}

struct Family {
    Block cells{};
    Vec minimum{};
    int dimension = 0;
};

using Options = vector<Family>;

struct Grid {
    int T, d, holes;
    Space normals;
    vector<int> cycles, free;
    vector<vector<uint16_t>> actions;
    vector<Space> spaces[4], first[4];
    map<Key, array<int, 3>> results;

    explicit Grid(int mask): T(mask) {
        int count, group;
        cin >> d >> count >> group;
        holes = 6 - d;
        check(2 <= d && d <= 6 && count <= 42 && group > 0);
        free.resize(d);
        for (auto &x: free) { cin >> x; check(0 <= x && x < 12); }
        for (int i = 0; i < count; ++i) {
            int m;
            cin >> m;
            cycles.push_back(m);
            normals.push_back(read_vector(1));
        }
        for (int t = 0; t < group; ++t) {
            Row perm{};
            for (auto &x: perm) { cin >> x; check(0 <= x && x < 12); }
            vector<uint16_t> action(4096);
            for (int m = 0; m < 4096; ++m)
                for (int j = 0; j < 12; ++j) if ((m >> j) & 1)
                    action[m] |= uint16_t(1 << perm[j]);
            check(action[T] == T);
            actions.push_back(action);
        }
        for (int a = 1; a <= 3; ++a) {
            int n, q;
            cin >> n >> q;
            for (int i = 0; i < n; ++i) {
                int take;
                cin >> take;
                Space u;
                for (int j = 0; j < a; ++j) u.push_back(read_vector(32));
                spaces[a].push_back(u);
                if (take) first[a].push_back(u);
            }
            check(int(first[a].size()) == q);
        }
        check(bool(cin));
    }

    Vec read_vector(Z bound) const {
        Vec v{};
        for (int j = 0; j < d; ++j) {
            cin >> v[j];
            check(v[j] >= -bound && v[j] <= bound);
        }
        return v;
    }

    // The row-contact graph is connected iff its three row vertices have
    // two distinct common-column ties. Try each common root and column pair.
    map<int, Vec> columns(const Vec &v) const {
        Z h[12]{};
        for (int j = 0; j < d; ++j) h[free[j]] = v[j];
        map<int, Vec> ans;
        for (int r = 0; r < 3; ++r) {
            int a = (r+1)%3, b = (r+2)%3;
            for (int j = 0; j < 4; ++j) for (int k = 0; k < 4; ++k) {
                int tied = (1 << (4*r+j)) | (1 << (4*r+k))
                         | (1 << (4*a+j)) | (1 << (4*b+k));
                if ((tied & T) != tied) continue;
                Z p[3]{};
                p[a] = h[4*a+j] - h[4*r+j];
                p[b] = h[4*b+k] - h[4*r+k];
                if ((T & (1 << (4*b+j))) && h[4*b+j]-p[b] < h[4*r+j]) continue;
                if ((T & (1 << (4*a+k))) && h[4*a+k]-p[a] < h[4*r+k]) continue;
                Z q[4]{};
                for (int c = 0; c < 4; ++c) {
                    bool present = false;
                    for (int i = 0; i < 3; ++i) if ((T >> (4*i+c)) & 1) {
                        Z val = h[4*i+c]-p[i];
                        if (!present || q[c] > val) q[c] = val;
                        present = true;
                    }
                    check(present);
                }
                Vec omitted{};
                int mask = 0, u = 0;
                for (int i = 0; i < 12; ++i) {
                    Z slack = h[i] - p[i/4] - q[i%4];
                    if ((T >> i) & 1) {
                        if (slack == 0) mask |= 1 << i;
                    } else omitted[u++] = slack;
                }
                check(u == holes && (tied & mask) == tied);
                ans[mask] = omitted;
            }
        }
        return ans;
    }

    // For a fixed anchor, all contact normals must vanish on its basis.
    // The third family is unrestricted, but its normals projected onto the
    // direct sum of the two anchors must have rank a+b-1.
    Options candidates(const Vec &v, const Space &u, int minimum_dimension) const {
        bool last = minimum_dimension > 0;
        int k = int(u.size());
        struct Contact { int mask; Vec omission; Bits active; };
        vector<Contact> contacts;
        Bits union_active = 0;
        int all = 0;
        for (auto &[mask, omission]: columns(v)) {
            Bits active = 0;
            bool eligible = true;
            for (size_t i = 0; i < cycles.size(); ++i) if ((cycles[i] & mask) == cycles[i]) {
                if (!last && project(normals[i], u) != Vec{}) {
                    eligible = false;
                    break;
                }
                active |= Bits(1) << i;
            }
            if (eligible) {
                contacts.push_back({mask, omission, active});
                all |= mask;
                union_active |= active;
            }
        }
        if (all != T || contacts.size() < 2) return {};
        check(contacts.size() <= 10);
        auto test = [&](Bits active) {
            Basis b, projected;
            for (size_t z = 0; z < normals.size(); ++z) if ((active >> z) & 1) {
                b.add(normals[z]);
                if (last) projected.add(project(normals[z], u));
            }
            if (last) return projected.n == k-1 ? d - b.n : -1;
            return b.n == d-k ? k : -1;
        };
        if (test(union_active) < 0) return {};
        Options result;
        for (size_t m = 3; m < (size_t(1) << contacts.size()); ++m) {
            Family opt;
            int q = 0, covered = 0;
            Bits active = 0;
            for (size_t i = 0; i < contacts.size(); ++i) if ((m >> i) & 1) {
                const auto &c = contacts[i];
                for (int j = 0; j < holes; ++j)
                    if (!q || c.omission[j] < opt.minimum[j]) opt.minimum[j] = c.omission[j];
                opt.cells[++q] = uint16_t(c.mask);
                covered |= c.mask;
                active |= c.active;
            }
            if (covered != T || q < 2) continue;
            opt.dimension = test(active);
            if (opt.dimension < minimum_dimension) continue;
            opt.cells[0] = uint16_t(q);
            result.push_back(opt);
        }
        return result;
    }

    void accept(const Family &x, const Family &y, const Family &z,
                Z a, Z b, Z c) {
        for (int i = 0; i < holes; ++i) {
            if (a*x.minimum[i] + b*y.minimum[i] + c*z.minimum[i] <= 0) return;
        }
        Key original{x.cells, y.cells, z.cells};
        Key canonical = original;
        for (const auto &g: actions) {
            Key key = original;
            for (Block &m: key) {
                for (int i = 1; i <= m[0]; ++i) m[i] = g[m[i]];
                sort(m.begin()+1, m.begin()+1+m[0]);
            }
            sort(key.begin(), key.end());
            if (key < canonical) canonical = key;
        }
        array<int, 3> dims{x.dimension, y.dimension, z.dimension};
        auto inserted = results.emplace(canonical, dims);
        check(inserted.first->second == dims);
    }

    void search(const Space &x, const Space &y) {
        int a = int(x.size()), b = int(y.size());
        Space u = x;
        u.insert(u.end(), y.begin(), y.end());
        Basis direct;
        for (const auto &r: u) direct.add(r);
        if (direct.n != a+b) return;
        map<Vec, Options> left, right;
        for (const auto &line: lines(normals, u)) {
            Vec p{}, q{}, r{};
            for (int i = 0; i < a+b; ++i) {
                auto &v = i < a ? p : q;
                for (int j = 0; j < d; ++j) v[j] += line[i]*u[i][j];
            }
            for (int j = 0; j < d; ++j) r[j] = -p[j]-q[j];
            Z gp = normalize(p, false), gq = normalize(q, false), gr = normalize(r, false);
            if (!gp || !gq || !gr) continue;
            for (int turn = 0; turn < 2; ++turn) {
                for (Vec *v: {&p, &q, &r}) for (Z &w: *v) w = -w;
                auto ii = left.try_emplace(p);
                if (ii.second) ii.first->second = candidates(p, x, 0);
                if (ii.first->second.empty()) continue;
                auto jj = right.try_emplace(q);
                if (jj.second) jj.first->second = candidates(q, y, 0);
                if (jj.first->second.empty()) continue;
                auto last = candidates(r, u, b);
                for (const auto &f: ii.first->second)
                    for (const auto &g: jj.first->second)
                        for (const auto &h: last) accept(f, g, h, gp, gq, gr);
            }
        }
    }

    void run() {
        for (int a = 1; a <= 2; ++a) {
            for (int b = a; a+2*b <= d+1; ++b) {
                for (const Space &x: first[a])
                    for (const Space &y: spaces[b]) search(x, y);
                cerr << "Mask " << T << " anchors " << a << b
                     << " cumulative " << results.size() << endl;
            }
        }
        for (auto &[key, dims]: results) {
            cout << T << ' ' << dims[0] << dims[1] << dims[2];
            for (const auto &m: key)
                for (int i = 0; i <= m[0]; ++i) cout << ' ' << m[i];
            cout << '\n';
        }
        check(bool(cout));
    }
};

#ifndef GRID_LIBRARY
int main() {
    ios::sync_with_stdio(false);
    int mask, count = 0;
    while (cin >> mask && mask) {
        check(0 < mask && mask < 4096);
        Grid grid(mask);
        grid.run();
        ++count;
    }
    check(bool(cin) && count == 19);
}

#endif
