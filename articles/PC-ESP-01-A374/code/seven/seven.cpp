// Full 7-setting search. Compile as C++17, with optimization, no special libraries.
// Usage: seven dictionary.txt [output.bin]. Each optional binary record comprises
// seven unsigned bytes. Byte 2*i denotes positive primitive ray i (zero-based
// dictionary row), byte 2*i+1 the negative. Heights and contact masks in
// dictionary.txt and the one-dimensional relation recover the whole facet.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

namespace {
using Z = int64_t;
constexpr int N=93, G=144;
using Row = array<Z,6>;
using Matrix = array<Row,N>;
struct Mask {
    uint64_t lo=0, hi=0;
    void add(int i) {
        if (i < 64) lo |= uint64_t(1) << (63-i);
        else hi |= uint64_t(1) << (127-i);
    }
};
struct Action {
    int dest[N], sign[N];
    Mask image[N];
};
Action action[G];
int arity[N], multiplicity[N][2][12], old_id[N], support[7];
int orbitmin[N];
int maps_to_first[N][G], count_maps[N];
Z unsigned_count=0, flips=0, classified=0, hist[8][8]={};
Z word_count=0, tight_count=0;
ofstream output;
bool writing=false;

void require(bool yes, const char *message) {
    if (!yes) throw runtime_error(message);
}
void load_dictionary(istream &in, Matrix &initial) {
    Matrix raw;
    int perm[G][N], size[N], mult[N][2][12]={};
    for (int i=0;i<N;i++) {
        for (Z &x:raw[i]) {
            require(bool(in>>x) && x>=-3 && x<=3, "Bad primitive coordinate");
        }
        for (int s=0;s<2;s++) {
            int k; require(bool(in>>k) && k>=2 && k<=4,"Bad arity");
            if (!s) size[i]=k;
            else require(k==size[i],"Antipodal arity mismatch");
            for (int t=0;t<k;t++) {
                int mask; require(bool(in>>mask) && mask>0 && mask<4096,"Bad mask");
                for (int x=0;x<12;x++) mult[i][s][x]+=(mask>>x)&1;
            }
        }
    }
    for (auto &p:perm) for (int &entry:p)
        require(bool(in>>entry) && entry!=0 && abs(entry)<=N,"Bad signed image");
    string trailing; require(!(in>>trailing),"Unexpected extra input");
    // Group projective rays in contiguous orbits, largest first.
    vector<vector<int>> orbits;
    bool seen[N]={};
    for (int i=0;i<N;i++) if (!seen[i]) {
        vector<int> part;
        for (auto &p:perm) {
            int v=abs(p[i])-1;
            if (!seen[v]) {seen[v]=true; part.push_back(v);}
        }
        sort(part.begin(),part.end());
        orbits.push_back(part);
    }
    sort(orbits.begin(),orbits.end(),[](const auto&a,const auto&b){
        return a.size()!=b.size()?a.size()>b.size():a.front()<b.front();
    });
    int index[N], n=0;
    for (const auto &part:orbits) {
        int m=n;
        for (int v:part) {
            orbitmin[n]=m; old_id[n]=v; index[v]=n;
            initial[n]=raw[v]; arity[n]=size[v];
            for (int s=0;s<2;s++) for (int x=0;x<12;x++)
                multiplicity[n][s][x]=mult[v][s][x];
            n++;
        }
    }
    require(n==N,"Missing projective rays");
    for (int g=0;g<G;g++) for (int i=0;i<N;i++) {
        int v=perm[g][old_id[i]];
        auto &a=action[g];
        a.dest[i]=index[abs(v)-1];
        a.sign[i]=(v>0 ? 1 : -1);
        a.image[i].add(a.dest[i]);
        require(orbitmin[i]==orbitmin[a.dest[i]],"Invalid orbit");
        if (a.dest[i]==orbitmin[i]) maps_to_first[i][count_maps[i]++]=g;
    }
}

// Every sorted prefix of an orbit-minimal support must be orbit-minimal.
// No image can start below the first ray, by contiguous orbit order.
// Only permutations sending a selected member to that first ray can tie or win.
template<int K> bool canonical(bool &flip, const Z *coef=nullptr) {
    Mask current;
    for (int i=0;i<K;i++) current.add(support[i]);
    for (int j=0;j<K && orbitmin[support[j]]==support[0];j++) {
        int b=support[j];
        for (int pos=0;pos<count_maps[b];pos++) {
            const auto &p=action[maps_to_first[b][pos]];
            uint64_t lo=0;
            for (int i=0;i<K;i++) lo|=p.image[support[i]].lo;
            if (lo>current.lo) return false;
            if (lo<current.lo) continue;
            uint64_t hi=0;
            for (int i=0;i<K;i++) hi|=p.image[support[i]].hi;
            if (hi>current.hi) return false;
            if constexpr (K==7) {
                if (hi==current.hi && ((coef[j]*p.sign[b]<0)!=(coef[0]<0)))
                    flip=true;
            }
        }
    }
    return true;
}

void accept(const Z *coef) {
    bool flip=false;
    if (!canonical<7>(flip,coef)) return;
    unsigned_count++; flips+=flip;
    int c2=0,c3=0;
    Z words=12;
    for (int i:support) {
        c2+=(arity[i]==2); c3+=(arity[i]==3); words*=arity[i];
    }
    for (int s=0;s<=(flip?0:1);s++) {
        classified++; hist[c2][c3]++; word_count+=words;
        int tight[12]={1,1,1,1,1,1,1,1,1,1,1,1};
        unsigned char record[7];
        for (int j=0;j<7;j++) {
            int i=support[j], neg=(coef[j]<0)^s;
            record[j]=static_cast<unsigned char>(2*old_id[i]+neg);
            const int *mult=multiplicity[i][neg];
            for (int x=0;x<12;x++) tight[x]*=mult[x];
        }
        for (int x:tight) tight_count+=x;
        if (writing) output.write(reinterpret_cast<const char*>(record),7);
    }
}

// At depth k the transformed first k columns are d times the first k unit
// vectors. The unprocessed entries are signed minors. Pivoting on a free row
// and applying fraction-free Gauss-Jordan elimination preserves this invariant.
template<int K> void extend(const Matrix &a, int start, Z d) {
    if constexpr (K==5) {
        for (int i=start;i<N-1;i++) {
            const Row &u=a[i];
            if (!u[5]) continue;
            support[5]=i;
            bool unused=false;
            if (!canonical<6>(unused)) continue;
            for (int j=i+1;j<N;j++) {
                const Row &v=a[j];
                if (!v[5]) continue;
                Z coef[7];
                int t=0;
                for (;t<5;t++) {
                    coef[t]=v[t]*u[5]-u[t]*v[5];
                    if (!coef[t]) break;
                }
                if (t!=5) continue;
                coef[5]=d*v[5]; coef[6]=-d*u[5];
                support[6]=j;
                accept(coef);
            }
        }
    } else {
        Matrix b;
        for (int i=start;i<=N-7+K;i++) {
            if constexpr (K==0) if (orbitmin[i]!=i) continue;
            int pivot=K;
            while (pivot<6 && !a[i][pivot]) pivot++;
            if (pivot==6) continue;
            support[K]=i;
            bool unused=false;
            if constexpr (K>0) if (!canonical<K+1>(unused)) continue;
            Z u=a[i][pivot];
            for (int j=i+1;j<N;j++) {
                for (int r=0;r<6;r++) {
                    if (r==K) b[j][r]=a[j][pivot];
                    else {
                        int w=(r==pivot ? K : r);
                        Z num=u*a[j][w]-a[i][w]*a[j][pivot];
                        require(num%d==0,"Nonexact pivot division");
                        b[j][r]=num/d;
                    }
                }
            }
            extend<K+1>(b,i+1,u);
        }
    }
}
} // namespace

int main(int argc,char **argv) {
    try {
        require(argc==2||argc==3,"Usage: seven dictionary.txt [output.bin]");
        ifstream in(argv[1]);
        Matrix a;
        load_dictionary(in,a);
        if (argc==3) {
            writing=true;
            output.open(argv[2],ios::binary);
            require(bool(output),"Cannot create output");
        }
        extend<0>(a,0,1);
        if (writing) {output.close();require(bool(output),"Output error");}
        cout<<"Projective orbits "<<unsigned_count<<" sign reversals "<<flips
            <<" physical classes "<<classified<<"\n";
        cout<<"Deterministic words "<<word_count<<" tight words "<<tight_count<<"\n";
        cout<<"n2 n3 n4 classes\n";
        for (int a2=0;a2<=7;a2++) for (int a3=0;a3<=7-a2;a3++)
            cout<<a2<<" "<<a3<<" "<<7-a2-a3<<" "<<hist[a2][a3]<<"\n";
        return 0;
    } catch(const exception &e) {
        cerr<<e.what()<<"\n";
        return 1;
    }
}
