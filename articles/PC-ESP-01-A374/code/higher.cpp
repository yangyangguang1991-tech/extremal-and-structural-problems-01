// Exact 1113, 1114, 1123 and 11113 profiles. C++17, one thread.
// Input: grids.txt. Standard output: representatives, or census with --counts.
#define GRID_LIBRARY
#include "three.cpp"
#include <string>
#include <tuple>

using Record = array<Block, 5>;
using Counts = map<tuple<int,int,vector<int>,bool>, Z>;

static bool distinct(const Record &key) {
    // An Alice transposition fixes every labelled contact iff the two
    // corresponding rows or columns agree as deterministic score functions.
    unsigned rows = 0, columns = 0;
    for (const auto &m: key) for (int j = 1; j <= m[0]; ++j) {
        unsigned w = m[j];
        for (int a = 0; a < 3; ++a) for (int b = 0; b < a; ++b)
            if (((w >> (4*a)) ^ (w >> (4*b))) & 15)
                rows |= 1u << (a*(a-1)/2+b);
        for (int a = 0; a < 4; ++a) for (int b = 0; b < a; ++b)
            if (((w >> a) ^ (w >> b)) & 0x111)
                columns |= 1u << (a*(a-1)/2+b);
        if (rows == 7 && columns == 63) return true;
    }
    return false;
}

struct Larger : Grid {
    bool counts;
    Counts &tally;
    vector<vector<int>> action[3];
    map<pair<int,Vec>, Options> saved[3];
    int rays = 0, plane = 0, n = 0, digits = 0;
    vector<int> ids, stabilizer;
    set<pair<int,Record>> found;
    Z anchors = 0, solutions = 0, rows = 0;

    Larger(int t, bool c, Counts &ledger): Grid(t), counts(c), tally(ledger) {}

    // A subspace defined by cycle equalities is determined by the set of
    // all simple cycles whose linear forms annihilate its basis.
    void permutations(int dim) {
        map<Bits,int> index;
        vector<Bits> signatures;
        for (auto &u: spaces[dim]) {
            Bits sig = 0;
            for (size_t i = 0; i < normals.size(); ++i)
                if (project(normals[i], u) == Vec{}) sig |= Bits(1) << i;
            check(index.emplace(sig, int(signatures.size())).second);
            signatures.push_back(sig);
        }
        for (const auto &g: actions) {
            vector<int> perm;
            vector<Bits> image;
            for (int c: cycles) {
                auto it = find(cycles.begin(), cycles.end(), g[c]);
                check(it != cycles.end());
                image.push_back(Bits(1) << (it-cycles.begin()));
            }
            for (auto sig: signatures) {
                Bits h = 0;
                for (size_t i = 0; i < image.size(); ++i)
                    if ((sig >> i) & 1) h |= image[i];
                perm.push_back(index.at(h));
            }
            action[dim].push_back(perm);
        }
    }

    bool canonical() {
        stabilizer.clear();
        for (int j = 0; j < int(actions.size()); ++j) {
            vector<int> v;
            for (int i = 0; i < rays; ++i) v.push_back(action[1][j][ids[i]]);
            sort(v.begin(), v.end());
            if (plane) v.push_back(action[2][j][ids.back()]);
            if (v < ids) return false;
            if (v == ids) stabilizer.push_back(j);
        }
        check(!stabilizer.empty());
        return true;
    }

    void accept(const array<const Family*,5> &chosen, const Vec &scale, int dim) {
        for (int i = 0; i < holes; ++i) {
            Z loss = 0;
            for (int j = 0; j < n; ++j) loss += scale[j]*chosen[j]->minimum[i];
            if (loss <= 0) return;
        }
        Record original{}, best;
        for (int i = 0; i < n; ++i) original[i] = chosen[i]->cells;
        best = original;
        sort(best.begin(), best.begin()+n);
        if (stabilizer.size() > 1) {
            for (int j: stabilizer) {
                auto &g = actions[j];
                Record key = original;
                for (auto &m: key) {
                    for (int i = 1; i <= m[0]; ++i) m[i] = g[m[i]];
                    sort(m.begin()+1, m.begin()+1+m[0]);
                }
                sort(key.begin(), key.begin()+n);
                if (key < best) best = key;
            }
            if (!found.emplace(dim, best).second) return;
        }
        int profile = digits + dim;
        if (counts) {
            vector<int> arities;
            for (int i = 0; i < n; ++i) arities.push_back(best[i][0]);
            ++tally[{holes, profile, arities, distinct(best)}];
        } else {
            cout << T << ' ' << profile;
            for (int j = 0; j < n; ++j)
                for (int i = 0; i <= best[j][0]; ++i) cout << ' ' << best[j][i];
            cout << '\n';
        }
        ++rows;
    }

    void combine(const array<const Options*,5> &options, const Vec &scale,
                 array<const Family*,5> &chosen, int pos) {
        if (pos == n) {
            accept(chosen, scale, chosen[n-1]->dimension);
            return;
        }
        for (auto &opt: *options[pos]) {
            chosen[pos] = &opt;
            combine(options, scale, chosen, pos+1);
        }
    }

    void solve() {
        if (!canonical()) return;
        Space u;
        for (int j = 0; j < n-1; ++j)
            for (auto &v: spaces[j<rays ? 1:2][ids[j]]) u.push_back(v);
        Basis direct;
        for (auto &v: u) direct.add(v);
        if (direct.n != int(u.size())) return;
        ++anchors;
        found.clear();
        for (const auto &line: lines(normals, u)) {
            bool valid = true;
            for (int i = 0; i < rays; ++i) if (!line[i]) valid = false;
            if (plane && !line[rays] && !line[rays+1]) valid = false;
            if (!valid) continue;
            array<Vec,5> h{};
            Vec scale{};
            for (int i = 0; i < int(u.size()); ++i) {
                for (int j = 0; j < d; ++j) {
                    h[min(i,rays)][j] += line[i]*u[i][j];
                    h[n-1][j] -= line[i]*u[i][j];
                }
            }
            for (int i = 0; i < n; ++i) {
                scale[i] = normalize(h[i], false);
                check(scale[i] > 0);
            }
            ++solutions;
            for (int turn = 0; turn < 2; ++turn) {
                for (auto &v: h) for (auto &x: v) x = -x;
                array<const Options*,5> options{};
                bool good = true;
                for (int i = 0; i < n-1; ++i) {
                    int dim = i < rays ? 1 : 2;
                    auto item = saved[dim].try_emplace(make_pair(ids[i], h[i]));
                    if (item.second) item.first->second = candidates(h[i], spaces[dim][ids[i]], 0);
                    options[i] = &item.first->second;
                    if (options[i]->empty()) { good = false; break; }
                }
                if (!good) continue;
                auto last = candidates(h[n-1], u, 3);
                if (last.empty()) continue;
                options[n-1] = &last;
                array<const Family*,5> chosen{};
                combine(options, scale, chosen, 0);
            }
        }
    }

    void enumerate(int start) {
        if (int(ids.size()) == rays) {
            if (!plane) solve();
            else for (int j = 0; j < int(spaces[2].size()); ++j) {
                ids.push_back(j);
                solve();
                ids.pop_back();
            }
            return;
        }
        for (int i = start; i < int(spaces[1].size()); ++i) {
            ids.push_back(i);
            enumerate(i+1);
            ids.pop_back();
        }
    }

    void run(int r, int p) {
        if (r+2*p+3 > d+1) return;
        rays = r;
        plane = p;
        n = r+p+1;
        digits = p ? 1120 : (r == 3 ? 1110 : 11110);
        anchors = solutions = rows = 0;
        enumerate(0);
        cerr << "Grid " << T << " profile " << digits << "+: " << anchors
             << " independent anchor orbits, " << solutions << " lines, "
             << rows << " facets" << endl;
    }
};

int main(int argc, char **argv) {
    ios::sync_with_stdio(false);
    bool counts = argc == 2 && string(argv[1]) == "--counts";
    check(argc == 1 || counts);
    Counts ledger;
    int mask, total = 0;
    while (cin >> mask && mask) {
        check(0 < mask && mask < 4096);
        Larger grid(mask, counts, ledger);
        if (grid.d >= 5) {
            grid.permutations(1);
            grid.permutations(2);
            grid.run(3,0);
            grid.run(2,1);
            grid.run(4,0);
        }
        ++total;
    }
    check(bool(cin) && total == 19);
    for (auto &[index,count]: ledger) {
        auto &[holes, digits, arities, primitive] = index;
        cout << arities.size() << ' ' << holes << ' ' << digits;
        for (int a: arities) cout << ' ' << a;
        cout << ' ' << primitive << ' ' << count << '\n';
    }
    check(bool(cout));
}
