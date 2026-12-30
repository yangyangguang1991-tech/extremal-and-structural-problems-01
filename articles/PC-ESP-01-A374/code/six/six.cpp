// One two-dimensional local space, all other local spaces rigid.
// C++17. Run: six planes.txt [records.bin]
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
namespace {
using Z=int64_t;
using Row=array<Z,6>;
using Matrix=array<Row,93>;
using Masks=array<int,8>;
using Ids=array<int,5>;
using Holes=array<Z,2>;
struct Family {
    int q, copied;
    Masks masks{};
    Holes mins{};
};
struct Action {
    int lines[93], family[256], masks[4096];
};
int T, dim, s, nc, group_size, n, nf, plane_count;
int freecell[6], cycle[42];
Row normal[42];
Matrix lines;
Family rigid[256];
vector<int> options[93][2];
Action action[144];
int group[144], ng, stab[144], ns;
Row anchors[2];
int plane_id=-1;
int k;
Ids support{}, chosen{};
Z coeff[7];
Z total[3][7][2]={};
Z profiles[3][7][7][7][7][2]={};
map<pair<Z,Z>,vector<Family>> cache;
ofstream out;

void check(bool condition, const char *msg) {
    if (!condition) throw runtime_error(msg);
}

void load(istream &in) {
    check(bool(in>>T>>dim>>nc>>group_size>>n>>nf>>plane_count),"Bad grid");
    check(T>0 && T<4096 && dim>=4 && dim<=6 && nc>=1 && nc<=42 &&
          group_size>0 && group_size<=144 && n>0 && n<=93 && nf>0 && nf<=255,
          "Grid out of range");
    s=6-dim;
    auto read_row=[&](Row &v,int bound) {
        v.fill(0);
        for (int j=0;j<dim;j++) check(bool(in>>v[j]) && v[j]>=-bound && v[j]<=bound,"Bad input row");
    };
    for (int j=0;j<dim;j++) check(bool(in>>freecell[j]) && freecell[j]>=0 && freecell[j]<12,"Bad free coordinate");
    for (int i=0;i<nc;i++) {
        in>>cycle[i]; read_row(normal[i],1);
    }
    for (int i=0;i<n;i++) {
        read_row(lines[i],3);
        options[i][0].clear(); options[i][1].clear();
    }
    for (int i=0;i<nf;i++) {
        auto &r=rigid[i];
        int l,neg;
        check(bool(in>>l>>neg>>r.q>>r.copied) && l>=0 && l<n && neg>=0 && neg<=1 && r.q>=2 && r.q<=4,"Bad rigid family");
        options[l][neg].push_back(i);
        for (int j=0;j<r.q;j++) in>>r.masks[j];
        for (int j=0;j<s;j++) check(bool(in>>r.mins[j]) && abs(r.mins[j])<=64,"Bad minimum");
    }
    for (int g=0;g<group_size;g++) {
        auto &p=action[g];
        int perm[12];
        for (int &i:perm) check(bool(in>>i) && i>=0 && i<12,"Bad permutation");
        for (int mask=0;mask<4096;mask++) {
            int v=0;
            for (int i=0;i<12;i++) if ((mask>>i)&1) v|=1<<perm[i];
            p.masks[mask]=v;
        }
        for (int i=0;i<n;i++) check(bool(in>>p.lines[i]) && p.lines[i]>=0 && p.lines[i]<n,"Bad line image");
        for (int i=0;i<nf;i++) check(bool(in>>p.family[i]) && p.family[i]>=0 && p.family[i]<nf,"Bad family image");
    }
}

int copies(int mask) {
    int flags=0, bit=1;
    for (int d:{3,4}) for (int a=0;a<d;a++) for (int b=a+1;b<d;b++) {
        bool same=true;
        for (int i=0;i<7-d;i++) {
            int x=d==3 ? 4*a+i : 4*i+a;
            int y=d==3 ? 4*b+i : 4*i+b;
            same &= (((mask>>x)^(mask>>y))&1)==0;
        }
        if (same) flags|=bit;
        bit*=2;
    }
    return flags;
}

int cycle_rank(uint64_t active) {
    Row basis[6]{};
    int result=0;
    for (int j=0;j<nc;j++) if ((active>>j)&1) {
        Row v=normal[j];
        for (int t=0;t<dim;t++) if (v[t]) {
            auto &p=basis[t];
            if (!p[t]) { p=v; result++; break; }
            for (int i=t+1;i<dim;i++) v[i]=(p[t]*v[i]-v[t]*p[i])%1009;
        }
    }
    return result;
}

vector<Family> enumerate(Z a,Z b) {
    Z h[12]={};
    for (int i=0;i<dim;i++) h[freecell[i]]=a*anchors[0][i]+b*anchors[1][i];
    map<int,Holes> local;
    for (int r=0;r<3;r++) for (int j=0;j<4;j++) for (int t=0;t<4;t++) {
        int u=(r+1)%3,v=(r+2)%3;
        auto edge=[](int i,int c){return (T>>(4*i+c))&1;};
        if (!edge(u,j)||!edge(v,t)||!edge(r,j)||!edge(r,t)) continue;
        Z p[3]={};
        p[u]=h[4*u+j]-h[4*r+j]; p[v]=h[4*v+t]-h[4*r+t];
        int mask=0;
        Z q[4];
        for (int c=0;c<4;c++) {
            q[c]=INT64_MAX;
            for (int i=0;i<3;i++) if (edge(i,c)) q[c]=min(q[c],h[4*i+c]-p[i]);
            for (int i=0;i<3;i++) if (edge(i,c)&&h[4*i+c]-p[i]==q[c]) mask|=1<<(4*i+c);
        }
        if (!((mask>>(4*r+j))&1)||!((mask>>(4*r+t))&1)) continue;
        Holes values{}; int pos=0;
        for (int x=0;x<12;x++) if (!(T>>x&1)) values[pos++]=-p[x/4]-q[x%4];
        local[mask]=values;
    }
    check(local.size()<=10,"Volume violation");
    int cell[10], cp[10], len=0;
    uint64_t spans[10];
    Holes values[10];
    for (const auto &entry:local) {
        int mask=entry.first;
        uint64_t covered=0;
        bool good=true;
        for (int j=0;j<nc;j++) if ((mask&cycle[j])==cycle[j]) {
            covered|=uint64_t(1)<<j;
            for (const auto &z:anchors)
                if (inner_product(z.begin(),z.end(),normal[j].begin(),Z(0))!=0) good=false;
        }
        if (!good) continue;
        cell[len]=mask; cp[len]=copies(mask); spans[len]=covered;
        values[len++]=entry.second;
    }
    vector<Family> results;
    for (int bits=1;bits<(1<<len);bits++) {
        Family f{};
        f.copied=511; f.mins.fill(INT64_MAX);
        int union_mask=0; uint64_t full=0;
        for (int j=0;j<len;j++) if ((bits>>j)&1) {
            union_mask|=cell[j]; full|=spans[j];
            if (f.q<8) f.masks[f.q]=cell[j];
            f.q++;
            f.copied &= cp[j];
            for (int x=0;x<s;x++) f.mins[x]=min(f.mins[x],values[j][x]);
        }
        if (union_mask==T && f.q>=2 && cycle_rank(full)==dim-2) {
            check(f.q<=6,"Invalid plane arity");
            results.push_back(f);
        }
    }
    sort(results.begin(),results.end(),[](const auto &x,const auto &y){
        return x.q!=y.q ? x.q<y.q : x.masks<y.masks;
    });
    check(results.size()<256,"Unencodable subfamilies");
    return results;
}

bool canonical(int length) {
    ns=0;
    for (int t=1;t<ng;t++) {
        const auto &perm=action[group[t]];
        int a[5], low=n;
        for (int j=0;j<length;j++) {
            a[j]=perm.lines[support[j]];
            low=min(low,a[j]);
        }
        if (low>support[0]) continue;
        if (low<support[0]) return false;
        sort(a,a+length);
        int j=1;
        while (j<length && a[j]==support[j]) j++;
        if (j==length) stab[ns++]=group[t];
        else if (a[j]<support[j]) return false;
    }
    return true;
}

void combine(int depth,int orient,const vector<Family> &choices,Z scale) {
    if (depth<k) {
        int neg=(coeff[depth+2]<0)^orient;
        for (int f:options[support[depth]][neg]) {
            chosen[depth]=f;
            combine(depth+1,orient,choices,scale);
        }
        return;
    }
    int survivors[144], nlocal=0;
    for (int t=0;t<ns;t++) {
        const auto &perm=action[stab[t]];
        int a[5];
        for (int i=0;i<k;i++) a[i]=perm.family[chosen[i]];
        sort(a,a+k);
        int i=0;
        while (i<k && a[i]==chosen[i]) i++;
        if (i==k) survivors[nlocal++]=stab[t];
        else if (a[i]<chosen[i]) return;
    }
    Holes minima{};
    int ct[5]={}, fixed=511;
    for (int i=0;i<k;i++) {
        const auto &q=rigid[chosen[i]];
        ct[q.q]++; fixed &= q.copied;
        for (int j=0;j<s;j++) minima[j]+=abs(coeff[2+i])*q.mins[j];
    }
    for (int t=0;t<int(choices.size());t++) {
        const auto &f=choices[t];
        bool ok=true;
        for (int x=0;x<s;x++) if (minima[x]+scale*f.mins[x]<=0) ok=false;
        for (int j=0;j<nlocal&&ok;j++) {
            const auto &perm=action[survivors[j]];
            Masks a{};
            for (int i=0;i<f.q;i++) a[i]=perm.masks[f.masks[i]];
            sort(a.begin(),a.begin()+f.q);
            if (a<f.masks) ok=false;
        }
        if (!ok) continue;
        bool copied=(fixed&f.copied)!=0;
        total[s][k+1][copied]++;
        profiles[s][k+1][ct[2]][ct[3]][f.q][copied]++;
        if (out.is_open()) {
            unsigned char rec[8]={static_cast<unsigned char>(plane_id),
                static_cast<unsigned char>(k+1),255,255,255,255,255,
                static_cast<unsigned char>(t)};
            for (int i=0;i<k;i++) rec[i+2]=static_cast<unsigned char>(chosen[i]);
            out.write(reinterpret_cast<const char*>(rec),8);
        }
    }
}

void accept() {
    if (!canonical(k)) return;
    Z f=gcd(coeff[0],coeff[1]);
    if (!f) return;
    Z a=coeff[0]/f, b=coeff[1]/f;
    for (int sign=0;sign<=1;sign++) {
        auto key=make_pair(a,b);
        auto it=cache.find(key);
        if (it==cache.end()) it=cache.emplace(key,enumerate(a,b)).first;
        if (!it->second.empty()) combine(0,sign,it->second,f);
        a=-a; b=-b;
    }
}

void pivot(Matrix &b,const Matrix &a,const Row &v,int pos,int p,int start,Z d) {
    for (int j=start;j<n;j++) for (int r=0;r<dim;r++) {
        if (r==pos) b[j][r]=a[j][p];
        else {
            int w=(r==p ? pos : r);
            Z u=v[p]*a[j][w]-v[w]*a[j][p];
            check(u%d==0,"Nonexact pivot division");
            b[j][r]=u/d;
        }
    }
}

void search(const Matrix &a,int depth,int start,Z d) {
    int pos=depth+2;
    if (depth==k-2) {
        for (int i=start;i<n-1;i++) {
            const Row &u=a[i];
            int p=pos;
            while (p<dim && !u[p]) p++;
            if (p==dim) continue;
            support[depth]=i;
            if (!canonical(depth+1)) continue;
            for (int j=i+1;j<n;j++) {
                const Row &v=a[j];
                if (!v[p]) continue;
                int r=pos;
                while (r<dim && u[r]*v[p]==v[r]*u[p]) r++;
                if (r!=dim) continue;
                for (r=2;r<pos;r++) {
                    coeff[r]=v[r]*u[p]-u[r]*v[p];
                    if (!coeff[r]) break;
                }
                if (r<pos) continue;
                coeff[0]=v[0]*u[p]-u[0]*v[p];
                coeff[1]=v[1]*u[p]-u[1]*v[p];
                if (!coeff[0] && !coeff[1]) continue;
                coeff[pos]=d*v[p]; coeff[pos+1]=-d*u[p];
                support[depth+1]=j;
                accept();
            }
        }
        return;
    }
    Matrix b;
    for (int i=start;i<=n-k+depth;i++) {
        int p=pos;
        while (p<dim && !a[i][p]) p++;
        if (p==dim) continue;
        support[depth]=i;
        if (!canonical(depth+1)) continue;
        pivot(b,a,a[i],pos,p,i+1,d);
        search(b,depth+1,i+1,a[i][p]);
    }
}

void solve(istream &in) {
    cache.clear();
    ++plane_id;
    check(plane_id<256,"Plane ID too large");
    for (auto &v:anchors) {
        v.fill(0);
        for (int j=0;j<dim;j++)
            check(bool(in>>v[j]) && abs(v[j])<=3,"Bad plane coordinates");
    }
    check(bool(in>>ng)&&ng>0&&ng<=group_size,"Bad plane stabilizer");
    for (int j=0;j<ng;j++)
        check(bool(in>>group[j])&&group[j]>=0&&group[j]<group_size,"Bad group element");
    check(group[0]==0,"First permutation must be the identity");
    Matrix a,b;
    int p=0;
    while (p<dim&&!anchors[0][p]) p++;
    check(p<dim,"Zero anchor");
    pivot(b,lines,anchors[0],0,p,0,1);
    Row u{};
    u[0]=anchors[1][p];
    for (int i=1;i<dim;i++) {
        int w=i==p?0:i;
        u[i]=anchors[0][p]*anchors[1][w]-anchors[0][w]*anchors[1][p];
    }
    int q=1;
    while (q<dim&&!u[q]) q++;
    check(q<dim,"Dependent anchor columns");
    pivot(a,b,u,1,q,0,anchors[0][p]);
    for (k=3;k<=5-s;k++) search(a,0,0,u[q]);
}
} // namespace

int main(int argc,char **argv) {
    try {
        check(argc==2||argc==3,"Usage: six planes.txt [records.bin]");
        ifstream input(argv[1]);
        if (argc==3) {
            check(!ifstream(argv[2]).good(),"Choose a new record path");
            out.open(argv[2],ios::binary);
            check(out.good(),"Cannot create stream");
        }
        for (int grid=0;grid<5;grid++) {
            load(input);
            for (int j=0;j<plane_count;j++) solve(input);
        }
        if (out.is_open()) {out.close();check(out.good(),"Write failed");}
        cout<<"holes m classes distinct copies\n";
        for (int h=0;h<=2;h++) for (int m=4;m<=6-h;m++) {
            auto &v=total[h][m];
            cout<<h<<" "<<m<<" "<<v[0]+v[1]<<" "<<v[0]<<" "<<v[1]<<"\n";
        }
        cout<<"holes m rigid2 rigid3 rigid4 plane copied classes\n";
        for (int h=0;h<=2;h++) for (int m=4;m<=6-h;m++)
        for (int i=0;i<m;i++) for (int j=0;j<m-i;j++)
        for (int q=2;q<=6;q++) for (int cp=0;cp<2;cp++) {
            Z count=profiles[h][m][i][j][q][cp];
            if (count) cout<<h<<" "<<m<<" "<<i<<" "<<j<<" "<<m-i-j-1<<" "
                           <<q<<" "<<cp<<" "<<count<<"\n";
        }
        return 0;
    } catch(const exception &e) {
        cerr<<e.what()<<"\n";return 1;
    }
}
