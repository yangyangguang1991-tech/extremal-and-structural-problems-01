// Reconstruct profiles 1122, 11122 and 1222 with two or three local planes.
// Input from three.py. C++17, one thread. Optional output contains one
// representative per class in the contact-mask format used by decode.py.
#include <fstream>
#include <string>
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

static void check(bool ok) {
    if (!ok) throw runtime_error("Failed exact search invariant");
}

static Z dot(const Vec &a, const Vec &b) {
    return inner_product(a.begin(), a.end(), b.begin(), Z(0));
}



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


struct Family {
    Block cells{};
    Vec minimum{};
    int dimension = 0, copies = 511;
};

using Options = vector<Family>;

struct Grid {
    int T, d, holes;
    Space normals;
    vector<int> cycles, free;
    vector<vector<uint16_t>> actions;
    vector<Space> spaces[4], first[4];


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
                for (int j = 0; j < a; ++j) u.push_back(read_vector(a<3 ? 6 : 32));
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

    // Local contact-column reconstruction as in three.cpp. Every selected
    // cycle annihilates the specified space, and all cycles together
    // must have rank exactly d-k. The 6-by-6 cycle minors are <=6!.
    Options candidates(const Vec &v, const Space &u) const {
        int k = int(u.size());
        struct Contact { int mask; Vec omission; Bits active; };
        vector<Contact> contacts;
        Bits union_active = 0;
        int all = 0;
        for (auto &[mask, omission]: columns(v)) {
            Bits active = 0;
            bool eligible = true;
            for (size_t i = 0; i < cycles.size(); ++i) if ((cycles[i] & mask) == cycles[i]) {
                if (project(normals[i], u) != Vec{}) {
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
            Basis b;
            for (size_t z = 0; z < normals.size(); ++z) if ((active >> z) & 1) {
                b.add(normals[z]);
            }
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
                opt.copies &= copyflag[c.mask];
                active |= c.active;
            }
            if (covered != T || q < 2) continue;
            opt.dimension = test(active);
            if (opt.dimension != k) continue;
            opt.cells[0] = uint16_t(q);
            result.push_back(opt);
        }
        return result;
    }


    using Pair = pair<Z,Z>;
    using Matrix = array<Vec,93>;
    using Key = array<Block,5>;
    using Labels = array<int,3>;
    struct Perm { vector<int> line, plane; };
    vector<Perm> perm;
    vector<map<Pair,Options>> cache;
    vector<array<Options,2>> rigid;
    int copyflag[4096]{};
    int na, nr, profile, n, m;
    Labels aa{}, rr{};
    const Options *choices[5]{};
    Z factors[5]{};
    Key key{};
    vector<int> gs, stab;
    array<Z,7> coeff;
    map<array<int,6>,Z> histogram;
    Z count;
    ofstream *save;

    void initialize() {
        n=int(spaces[1].size());
        check(n>0 && n<=93 && holes>=0 && holes<=1);
        for (int u=0;u<4096;u++) {
            int bit=1;
            for (int axis: {3,4}) for (int i=0;i<axis;i++)
            for (int j=i+1;j<axis;j++) {
                bool equal=true;
                for (int k=0;k<7-axis;k++) {
                    int a=axis==3?4*i+k:4*k+i;
                    int b=axis==3?4*j+k:4*k+j;
                    if (((u>>a)^(u>>b))&1) equal=false;
                }
                if (equal) copyflag[u]|=bit;
                bit*=2;
            }
        }
        perm.resize(actions.size());
        // The set of simple cycles annihilating a space determines it.
        for (int a: {1,2}) {
            map<vector<int>,int> ids;
            for (int i=0;i<int(spaces[a].size());i++) {
                auto &u=spaces[a][i];
                vector<int> zero;
                Basis b;
                for (int j=0;j<int(normals.size());j++)
                    if (project(normals[j],u)==Vec{}) {
                        zero.push_back(cycles[j]); b.add(normals[j]);
                    }
                sort(zero.begin(),zero.end());
                check(b.n==d-a && ids.emplace(zero,i).second);
            }
            for (int g=0;g<int(actions.size());g++) {
                auto &v=a==1?perm[g].line:perm[g].plane;
                v.resize(ids.size());
                for (const auto &id:ids) {
                    auto x=id.first;
                    for (auto &c:x) c=actions[g][c];
                    sort(x.begin(),x.end());
                    v[id.second]=ids.at(x);
                    check(g || v[id.second]==id.second);
                }
                check(set<int>(v.begin(),v.end()).size()==v.size());
            }
        }
        cache.resize(spaces[2].size());
        rigid.resize(n);
        for (int i=0;i<n;i++) {
            auto &u=spaces[1][i];
            Vec v=u[0];
            for (int s=0;s<=1;s++) {
                rigid[i][s]=candidates(v,u);
                for (Z &x:v) x=-x;
            }
        }
    }

    // Minimize the unordered plane set first, then the unordered line set.
    bool minimal(const Labels &x,int length,bool planes) {
        auto &dest=planes?gs:stab;
        dest.clear();
        int size=planes?int(perm.size()):int(gs.size());
        for (int t=0;t<size;t++) {
            int g=planes?t:gs[t];
            const auto &a=planes?perm[g].plane:perm[g].line;
            Labels y{};
            int first=10000;
            for (int i=0;i<length;i++) first=min(first,y[i]=a[x[i]]);
            if (first<x[0]) return false;
            if (first>x[0]) continue;
            sort(y.begin(),y.begin()+length);
            int i=1;
            while (i<length && y[i]==x[i]) ++i;
            if (i==length) dest.push_back(g);
            else if (y[i]<x[i]) return false;
        }
        return true;
    }

    void combine(int depth,Z omitted,int copies) {
        if (depth<m) {
            for (const auto &f:*choices[depth]) {
                key[depth]=f.cells;
                combine(depth+1,omitted+factors[depth]*f.minimum[0],copies&f.copies);
            }
            return;
        }
        if (holes && omitted<=0) return;
        // Tie-break equal supports by sorted families (masks include arity).
        if (!stab.empty() || save) {
            Key best=key;
            sort(best.begin(),best.begin()+m);
            for (int g:stab) {
                Key test=key;
                for (int i=0;i<m;i++) {
                    Block &b=test[i];
                    for (int l=1;l<=b[0];l++) b[l]=actions[g][b[l]];
                    sort(b.begin()+1,b.begin()+1+b[0]);
                }
                sort(test.begin(),test.begin()+m);
                if (test<best) return;
            }
            if (save) {
                *save <<T<<' '<<profile;
                for (int i=0;i<m;i++) for (int j=0;j<=best[i][0];j++)
                    *save<<' '<<best[i][j];
                *save<<'\n';
            }
        }
        array<int,6> sizes{};
        for (int i=0;i<m;i++) sizes[i]=key[i][0];
        sort(sizes.begin(),sizes.begin()+m);
        sizes[5]=!copies;
        ++histogram[sizes];
        ++count;
    }

    void accept() {
        int shift=2*na;
        for (int i=0;i<nr;i++) if (!coeff[shift+i]) return;
        for (int i=0;i<na;i++) if (!coeff[2*i] && !coeff[2*i+1]) return;
        if (!minimal(rr,nr,false)) return;
        for (int turn: {1,-1}) {
            bool ok=true;
            for (int i=0;i<na;i++) {
                Z a=coeff[2*i]*turn,b=coeff[2*i+1]*turn;
                Z f=gcd(a,b);
                factors[i]=f;
                a/=f; b/=f;
                auto pair=cache[aa[i]].try_emplace(Pair(a,b));
                if (pair.second) {
                    Vec v{};
                    const auto &u=spaces[2][aa[i]];
                    for (int j=0;j<d;j++) v[j]=a*u[0][j]+b*u[1][j];
                    pair.first->second=candidates(v,u);
                }
                choices[i]=&pair.first->second;
                if (choices[i]->empty()) { ok=false; break; }
            }
            if (!ok) continue;
            for (int i=0;i<nr;i++) {
                Z x=turn*coeff[shift+i];
                choices[na+i]=&rigid[rr[i]][x<0];
                factors[na+i]=abs(x);
            }
            combine(0,0,511);
        }
    }

    // Fraction-free Gauss-Jordan elimination. An independent prefix
    // after t pivots consists of D e_1,...,D e_t. Entries of the other
    // columns are signed bordered minors (including the replaced-column
    // minors on pivot rows). Only nonpivotal rows may be exchanged.
    void pivot(Vec &b,const Vec &a,const Vec &v,int pos,int p,Z D) const {
        for (int r=0;r<d;r++) {
            if (r==pos) b[r]=a[p];
            else {
                int w=(r==p?pos:r);
                Z t=v[p]*a[w]-v[w]*a[p];
                check(t%D==0);
                b[r]=t/D;
            }
        }
    }

    void linesearch(const Matrix &a,int depth,int start,Z D) {
        int pos=2*na+depth;
        if (depth==nr-1) {
            for (int i=start;i<n;i++) {
                const Vec &v=a[i];
                int p=pos;
                while (p<d && !v[p]) p++;
                if (p!=d) continue;
                rr[depth]=i;
                for (int j=0;j<pos;j++) coeff[j]=-v[j];
                coeff[pos]=D;
                accept();
            }
            return;
        }
        Matrix b{};
        for (int i=start;i<=n-nr+depth;i++) {
            const Vec &u=a[i];
            int p=pos;
            while (p<d && !u[p]) p++;
            if (p==d) continue;
            rr[depth]=i;
            if (!minimal(rr,depth+1,false)) continue;
            for (int j=i+1;j<n;j++) pivot(b[j],a[j],u,pos,p,D);
            linesearch(b,depth+1,i+1,u[p]);
        }
    }

    void anchors(int depth,int start) {
        if (depth<na) {
            for (int i=start;i<=int(spaces[2].size())-na+depth;i++) {
                aa[depth]=i;
                if (minimal(aa,depth+1,true)) anchors(depth+1,i+1);
            }
            return;
        }
        // All proper subcollections must be independent, in particular the
        // chosen planes and all but the final rigid line.
        array<Vec,6> x{};
        for (int i=0;i<na;i++) for (int j=0;j<2;j++) x[2*i+j]=spaces[2][aa[i]][j];
        Matrix a{},b{};
        for (int i=0;i<n;i++) a[i]=spaces[1][i][0];
        Z D=1;
        for (int pos=0;pos<2*na;pos++) {
            const Vec &u=x[pos];
            int p=pos;
            while (p<d && !u[p]) p++;
            if (p==d) return;
            for (int j=pos+1;j<2*na;j++) {
                Vec old=x[j];
                pivot(x[j],old,u,pos,p,D);
            }
            for (int i=0;i<n;i++) pivot(b[i],a[i],u,pos,p,D);
            for (int i=0;i<n;i++) a[i]=b[i];
            D=u[p];
        }
        linesearch(a,0,0,D);
    }

    void run(ofstream *records,int wanted) {
        initialize();
        save=records;
        for (int number:{1122,1222,11122}) {
            if (wanted && wanted!=number) continue;
            profile=number;
            na=number==1222?3:2;
            m=number==11122?5:4;
            nr=m-na;
            if (2*na+nr>d+1) continue;
            count=0;
            histogram.clear();
            key={};
            anchors(0,0);
            cerr<<"Grid "<<T<<" profile "<<number<<" classes "<<count<<endl;
            for (const auto &entry:histogram) {
                const auto &a=entry.first;
                cout<<m<<','<<holes<<','<<number<<',';
                for (int i=0;i<m;i++) cout<<(i?" ":"")<<a[i];
                cout<<','<<a[5]<<','<<entry.second<<'\n';
            }
        }
    }
};

int main(int argc,char **argv) {
    try {
        ios::sync_with_stdio(false);
        cin.tie(nullptr);
        if (argc>3) throw runtime_error("Usage: four [0|1122|1222|11122 [stream.txt]] < grids.txt");
        int wanted=argc>=2?stoi(argv[1]):0;
        check(!wanted || wanted==1122 || wanted==1222 || wanted==11122);
        ofstream records;
        if (argc==3) {
            if (ifstream(argv[2]).good()) throw runtime_error("Choose a new stream path");
            records.open(argv[2],ios::binary);
            check(records.good());
        }
        cout<<"active_settings,holes,local_dimension_multiset,sorted_Bob_arities,Alice_distinct,classes\n";
        for (int T:{4095,4094}) {
            int mask;
            check(bool(cin>>mask) && mask==T);
            Grid g(T);
            g.run(argc==3?&records:nullptr,wanted);
        }
        if (argc==3) { records.close(); check(records.good()); }
        check(bool(cout));
        return 0;
    } catch (const exception &e) {
        cerr<<e.what()<<'\n';
        return 1;
    }
}

