// Rigid local profiles on 3-by-4 tight grids, with 3 to 6 active Bob settings.
// Usage: rigid rigid.txt [records.txt]. Requires C++17.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
namespace {
using Z = int64_t;
using Row = array<Z,6>;
using Matrix = array<Row,93>;
using Ids = array<int,6>;
struct Family {
    int q, copied;
    array<Z,4> hole;
};
struct Action {
    int line[93], family[256];
};
int mask, s, dim, n, m, blocks, group_size;
Action action[144];
Family family[256];
vector<int> options[93][2];
Ids support;
Z coefficient[6];
int stabilizer[144], nstab;
Z total[5][7][2]={};
map<array<int,5>,Z> profiles;
ofstream records;

void check(bool cond,const char *reason) {
    if (!cond) throw runtime_error(reason);
}

void load(istream &input, Matrix &data) {
    check(bool(input>>mask>>s>>n>>blocks>>group_size),"Bad grid header");
    check(s>=0 && s<=4 && n>=1 && n<=93 && blocks>=1 && blocks<=256 &&
          group_size>=1 && group_size<=144,"Grid out of range");
    dim=6-s;
    for (int i=0;i<n;i++) {
        for (int j=0;j<dim;j++)
            check(bool(input>>data[i][j]) && abs(data[i][j])<=3,"Bad height");
        options[i][0].clear(); options[i][1].clear();
    }
    for (int k=0;k<blocks;k++) {
        int i,neg;
        auto &b=family[k];
        check(bool(input>>i>>neg>>b.q>>b.copied) && i>=0 && i<n &&
              neg>=0 && neg<2 && b.q>=2 && b.q<=4,"Bad family");
        options[i][neg].push_back(k);
        int cell;
        for (int j=0;j<b.q;j++)
            check(bool(input>>cell) && cell>0 && cell<4096,"Bad mask");
        for (int j=0;j<s;j++)
            check(bool(input>>b.hole[j]) && abs(b.hole[j])<=64,"Bad minimum");
    }
    for (int g=0;g<group_size;g++) {
        auto &a=action[g];
        for (int i=0;i<n;i++)
            check(bool(input>>a.line[i]) && a.line[i]>=0 && a.line[i]<n,"Bad line map");
        for (int i=0;i<blocks;i++)
            check(bool(input>>a.family[i]) && a.family[i]>=0 && a.family[i]<blocks,"Bad family map");
    }
}

bool canonical(int size) {
    nstab=0;
    for (int g=0;g<group_size;g++) {
        int q[6], least=n;
        for (int i=0;i<size;i++) {
            q[i]=action[g].line[support[i]];
            least=min(least,q[i]);
        }
        if (least<support[0]) return false;
        if (least>support[0]) continue;
        sort(q,q+size);
        int j=1;
        while (j<size && q[j]==support[j]) j++;
        if (j==size) stabilizer[nstab++]=g;
        else if (q[j]<support[j]) return false;
    }
    return true;
}

void combine(int depth, int orientation, Ids &chosen) {
    if (depth<m) {
        int neg=(coefficient[depth]<0)^orientation;
        for (int f:options[support[depth]][neg]) {
            chosen[depth]=f;
            combine(depth+1,orientation,chosen);
        }
        return;
    }
    for (int j=0;j<s;j++) {
        Z value=0;
        for (int i=0;i<m;i++)
            value+=abs(coefficient[i])*family[chosen[i]].hole[j];
        if (value<=0) return;
    }
    // Family identifiers are ordered by their projective line first.
    for (int a=0;a<nstab;a++) {
        const auto &g=action[stabilizer[a]];
        int image[6];
        for (int i=0;i<m;i++) image[i]=g.family[chosen[i]];
        sort(image,image+m);
        if (lexicographical_compare(image,image+m,chosen.begin(),chosen.begin()+m)) return;
    }
    int copied=511, n2=0, n3=0;
    for (int i=0;i<m;i++) {
        const auto &b=family[chosen[i]];
        copied &= b.copied;
        n2+=(b.q==2); n3+=(b.q==3);
    }
    total[s][m][copied!=0]++;
    profiles[{s,m,n2,n3,copied!=0}]++;
    if (records.is_open()) {
        records<<mask<<" "<<m;
        for (int i=0;i<m;i++) records<<" "<<chosen[i];
        records<<"\n";
    }
}

void extend(const Matrix &a,int depth,int start,Z d) {
    if (depth==m-2) {
        for (int i=start;i<n-1;i++) {
            const Row &u=a[i];
            int t=depth;
            while (t<dim && !u[t]) t++;
            if (t==dim) continue;
            support[depth]=i;
            for (int j=i+1;j<n;j++) {
                const Row &v=a[j];
                if (!v[t]) continue;
                int r=depth;
                while (r<dim && u[r]*v[t]==v[r]*u[t]) r++;
                if (r<dim) continue;
                for (r=0;r<depth;r++) {
                    coefficient[r]=v[r]*u[t]-u[r]*v[t];
                    if (!coefficient[r]) break;
                }
                if (r!=depth) continue;
                support[depth+1]=j;
                coefficient[depth]=d*v[t];
                coefficient[depth+1]=-d*u[t];
                if (!canonical(m)) continue;
                Ids chosen{};
                combine(0,0,chosen);
                combine(0,1,chosen);
            }
        }
        return;
    }
    Matrix b;
    for (int i=start;i<=n-m+depth;i++) {
        int pivot=depth;
        while (pivot<dim && !a[i][pivot]) pivot++;
        if (pivot==dim) continue;
        support[depth]=i;
        if (!canonical(depth+1)) continue;
        Z u=a[i][pivot];
        for (int j=i+1;j<n;j++) for (int r=0;r<dim;r++) {
            if (r==depth) b[j][r]=a[j][pivot];
            else {
                int w=(r==pivot ? depth : r);
                Z num=u*a[j][w]-a[i][w]*a[j][pivot];
                check(num%d==0,"Nonexact pivot division");
                b[j][r]=num/d;
            }
        }
        extend(b,depth+1,i+1,u);
    }
}
} // namespace

int main(int argc,char **argv) {
    try {
        check(argc==2||argc==3,"Usage: rigid rigid.txt [records.txt]");
        ifstream in(argv[1]);
        int grids; check(bool(in>>grids) && grids==19,"Bad grid count");
        if (argc==3) {
            check(!ifstream(argv[2]).good(),"Choose a new record file");
            records.open(argv[2],ios::binary);
            check(records.good(),"Cannot create file");
        }
        for (int g=0;g<grids;g++) {
            Matrix a;
            load(in,a);
            for (m=3;m<=min(6,7-s);m++) extend(a,0,0,1);
        }
        if (records.is_open()) {
            records.close();
            check(records.good(),"Record write failed");
        }
        cout<<"holes m classes distinct copies\n";
        for (int h=0;h<=4;h++) for (int k=3;k<=min(6,7-h);k++) {
            auto &r=total[h][k];
            cout<<h<<" "<<k<<" "<<r[0]+r[1]<<" "<<r[0]<<" "<<r[1]<<"\n";
        }
        cout<<"holes m binary ternary quaternary copied classes\n";
        for (const auto &entry:profiles) {
            const auto &k=entry.first;
            cout<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<k[3]<<" "
                <<k[1]-k[2]-k[3]<<" "<<k[4]<<" "<<entry.second<<"\n";
        }
        return 0;
    } catch(const exception &e) {
        cerr<<e.what()<<"\n"; return 1;
    }
}
