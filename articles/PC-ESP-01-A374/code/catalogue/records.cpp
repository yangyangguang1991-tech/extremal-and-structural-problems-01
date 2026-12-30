// Verify sorted facet streams, or convert from/to explicit threshold keys.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using B=unsigned char;
using Key=array<B,82>;
using U=uint64_t;
void need(bool ok,const char* why){ if(!ok) throw runtime_error(why); }
struct Histogram { U n=0, copies=0, gap=0, both=0, tight=0, words=0; };
map<string,Histogram> counts;
int inv[257];
int rank_of(unsigned masks[8],int nr,int s) {
    // Drop the constant column, a linear combination at a positive level.
    int a[8][8]={};
    for(int i=0;i<nr;i++)for(int j=0;j<s;j++) a[i][j]=(masks[i]>>j)&1;
    for(int c=0;c<s;c++){
        int p=c;while(p<nr&&!a[p][c])p++;
        if(p==nr)return c;
        for(int j=c;j<s;j++)swap(a[c][j],a[p][j]);
        for(int i=c+1;i<nr;i++)if(a[i][c]){
            int t=257-(inv[a[c][c]]*a[i][c])%257;
            for(int j=c+1;j<s;j++) a[i][j]=(a[i][j]+t*a[c][j])%257;
        }
    }
    return s;
}
struct Plane {
    int m=0,k=0,s=0,off=0,v=0,words=0,arity[8]={};
    B th[8][9]={};
    int start[8]={};
    string profile;
    explicit Plane(const Key& key,int labels):m(key[0]),k(key[1]),v(labels){
        need(2<=m&&m<=v&&k>0&&k<=76,"invalid dimensions or level");
        off=2+m;
        int total=0,g=k;words=2*v;
        for(int j=0;j<m;j++){
            int b=arity[j]=key[2+j]; start[j]=s;
            need(b>=2&&b<=v&&(!j||b>=arity[j-1]),"arity order");
            s+=b-1;need(s<=v,"excess");words*=b;
            if(j)profile.push_back('-');
            profile+=to_string(b);
            for(int a=1;a<b;a++){
                int x=th[j][a]=key[off++];
                need(th[j][a-1]<x&&x<=76,"threshold order");
                g=gcd(g,x);
            }
            total+=th[j][b-1];
            if(j&&b==arity[j-1])need(memcmp(th[j-1],th[j],b)<=0,"setting order");
        }
        need(g==1&&k<total,"normalization");
    }
    int width()const{return s==v?v:m*v;}
    void expand(Key& q,const B* input) const {
        if(s<v){memcpy(&q[off],input,m*v);return;}
        for(int i=0;i<v;i++){
            int index=input[i];
            for(int j=m-1;j>=0;j--){
                q[off+i*m+j]=th[j][index%arity[j]];
                index/=arity[j];
            }
            need(index==0,"row outside threshold grid");
        }
    }
    void validate(const Key& q,B* packed,Histogram& stats) const {
        int complete=0, tight=0;
        bool copies=false;
        unsigned masks[8]={};
        for(int i=0;i<v;i++){
            auto z=&q[off+i*m];
            if(i){
                int cmp=memcmp(z-m,z,m);
                need(cmp<=0,"label order");copies|=(cmp==0);
            }
            int sum=0,gaps=0,lo=1,hi=1,index=0;
            unsigned mask=0;
            for(int j=0;j<m;j++){
                int x=z[j],b=arity[j],t=0;
                sum+=x;
                while(t<b&&th[j][t]<x)t++;
                need(t<b,"label out of range");
                int gap=(th[j][t]!=x);
                gaps+=gap;lo*=t+1-gap;hi*=b-t;
                if(t)mask|=1u<<(start[j]+t-1);
                index=index*b+t;
            }
            need(sum==k&&gaps<=1,"inadmissible label");
            if(!gaps)masks[complete++]=mask;
            tight+=lo+hi;
            if(s==v)packed[i]=B(index);
        }
        need(complete>=s&&rank_of(masks,complete,s)==s,"complete rows do not have full rank");
        if(s<v)memcpy(packed,&q[off],m*v);
        stats.n++;stats.copies+=copies;stats.gap+=complete<v;stats.both+=copies&&complete<v;
        stats.words+=words;stats.tight+=tight;
    }
};
void get_bytes(ifstream& f,B* p,size_t n){f.read(reinterpret_cast<char*>(p),n);need(bool(f),"truncated data");}
void put_bytes(ofstream& f,const B* p,size_t n){f.write(reinterpret_cast<const char*>(p),n);need(bool(f),"write failed");}
void header(ifstream& f,Key& k,int v){
    get_bytes(f,k.data(),2);
    int m=k[0],s=0;need(m>=2&&m<=v,"settings");
    get_bytes(f,k.data()+2,m);
    for(int i=0;i<m;i++){int b=k[2+i];need(b>=2&&b<=v,"arity");s+=b-1;}
    need(s<=v,"dimensions");get_bytes(f,k.data()+2+m,s);
}
void pack(ifstream& f,ofstream& out,int v,int expected) {
    vector<Key> all;all.reserve(expected);
    for(int i=0;i<expected;i++){
        Key key{};header(f,key,v);
        int m=key[0],offset=2;
        for(int t=0;t<m;t++)offset+=key[2+t];
        get_bytes(f,key.data()+offset,v*m);
        all.push_back(key);
    }
    need(f.peek()==EOF,"extra data");
    sort(all.begin(),all.end(),[](const Key& a,const Key& b){return memcmp(a.data(),b.data(),a.size())<0;});
    size_t pos=0;
    while(pos<all.size()){
        const auto& key=all[pos];
        Plane pl(key,v);auto& st=counts[pl.profile];
        size_t end=pos+1;
        while(end<all.size()&&!memcmp(key.data(),all[end].data(),pl.off))end++;
        put_bytes(out,key.data(),pl.off);
        B buf[64]={};
        for(int t=0;t<4;t++)buf[t]=B((end-pos)>>(8*t));
        put_bytes(out,buf,4);
        for(;pos<end;pos++){
            need(!pos||all[pos]!=all[pos-1],"duplicate key");
            pl.validate(all[pos],buf,st);
            Key decoded=key;pl.expand(decoded,buf);
            need(decoded==all[pos],"encoding mismatch");
            put_bytes(out,buf,pl.width());
        }
    }
}
void check(ifstream& f,ofstream* raw,int v,int expected){
    Key prev{};
    int n=0;
    while(n<expected){
        Key key{};header(f,key,v);
        Plane pl(key,v);auto& st=counts[pl.profile];
        B z[64]={},b[64]={};
        get_bytes(f,b,4);U num=0;for(int j=3;j>=0;j--)num=256*num+b[j];
        need(num>0&&num<=unsigned(expected-n),"block size");
        for(U j=0;j<num;j++,n++){
            get_bytes(f,z,pl.width());pl.expand(key,z);
            need(prev<key,"out of order or identical keys");
            pl.validate(key,b,st);
            need(!memcmp(z,b,pl.width()),"decoder mismatch");
            if(raw)put_bytes(*raw,key.data(),pl.off+v*pl.m);
            prev=key;
        }
    }
    need(f.peek()==EOF,"trailing data");
}
int main(int argc,char** argv) try {
    need(argc==5||argc==6,"usage: records pack|check|expand v count input [output]");
    for(int i=1;i<257;i++)for(int j=1;j<257;j++)if(i*j%257==1)inv[i]=j;
    string op=argv[1]; int v=stoi(argv[2]),n=stoi(argv[3]);
    need((v==7||v==8)&&n>0&&n<=10000000,"range");
    ifstream file(argv[4],ios::binary);need(file.good(),"open input");
    if(op=="check"){need(argc==5,"unexpected argument");check(file,nullptr,v,n);}
    else{
        need((op=="pack"||op=="expand")&&argc==6,"operation");
        ifstream old(argv[5],ios::binary);need(!old,"output already exists");
        ofstream out(argv[5],ios::binary);need(out.good(),"open output");
        if(op=="pack")pack(file,out,v,n);else check(file,&out,v,n);
        out.close();need(!out.fail(),"flush");
    }
    for(auto& it:counts){
        auto& h=it.second;
        cout<<v<<','<<it.first<<','<<h.n<<','<<h.copies<<','<<h.gap<<','<<h.both<<','<<h.words<<','<<h.tight<<'\n';
    }
    return 0;
} catch(const exception& e){cerr<<e.what()<<'\n';return 1;}
