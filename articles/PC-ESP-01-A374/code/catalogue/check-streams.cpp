// Exact binary-alphabet catalogue verifier. C++17, no external libraries.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <stdexcept>
// Sort-and-compare mode. Reference records are in unsigned-byte format.
// v is supplied by the index. Length = 2 + m + s + m*v for each record.
// All complete coefficients are determined by the normalized thresholds.
// Usage: check-streams INDEX REFERENCE.bin [NATIVE-DIRECTORY]
#include <utility>
#include <charconv>
#include <limits>
#include <climits>
static_assert(CHAR_BIT==8 && INT_MAX>=2147483647,"Eight-bit bytes and 32-bit int required.");
using namespace std;
using u8=unsigned char;
using u64=uint64_t;
using Key=array<u8,82>;
static long long processed=0;
#define CHECK(x) do{if(!(x))throw runtime_error(string("Failed ")+#x+" at record "+to_string(processed+1)+", line "+to_string(__LINE__));}while(0)
struct Model{
 int m,k,v,s;
 int q[8]{},a[8][9]{},z[8][8]{};
};
struct Counts{
 long long n=0,copies=0,gaps=0,words=0,tight=0,both=0;
 int maxk=0,maxt=0;
};
map<string,Counts> totals;
// Every rank test is integral. The entries are 0 or 1. The elimination
// entries are minors by Sylvester's identity (order at most eight).
int det(int x[8][8],int n){
 int d=1,sg=1;
 for(int j=0;j<n-1;j++){
  int p=j;
  while(p<n&&x[p][j]==0)++p;
  if(p==n)return 0;
  if(p!=j){for(int a=j;a<n;++a)swap(x[p][a],x[j][a]);sg=-sg;}
  int e=x[j][j];
  for(int i=j+1;i<n;i++){
   int f=x[i][j];
   for(int a=j+1;a<n;a++)x[i][a]=(x[i][a]*e-f*x[j][a])/d;
  }
  d=e;
 }
 return sg*x[n-1][n-1];
}
struct Certificate{
 int tight=0,gaps=0,words=0,sign=1,shared=0;
 bool copies=false;
 int b[8][9]{},gap[8]{};
};
Certificate inspect(const Model& X){
 Certificate C;
 int w=0,g=X.k,s=0;
 C.words=2*X.v;
 CHECK(X.v>=2&&X.v<=8&&X.m>=2&&X.m<=X.v);
 for(int j=0;j<X.m;j++){
  int q=X.q[j];CHECK(q>=2&&q<=8);s+=q-1;CHECK(s<=X.v);w+=X.a[j][q-1];C.words*=q;
  for(int t=1;t<q;++t){
   CHECK(X.a[j][t]>X.a[j][t-1]&&X.a[j][t]<=255);
   g=gcd(g,X.a[j][t]);
  }
 }
 CHECK(s==X.s&&s<=X.v&&g==1&&X.k>0&&X.k<w&&X.k<=255);
 int rank=0;
 for(int i=0;i<X.v;++i){
  int sum=0,up=1,down=1,at=0;
  C.b[i][at++]=1;
  for(int j=0;j<X.m;++j){
   int z=X.z[i][j],q=X.q[j];
   CHECK(z>=0&&z<=X.a[j][q-1]);
   sum+=z;
   int lower=0;
   for(int t=1;t<q;++t){
     C.b[i][at++]=(X.a[j][t]==z);
     lower+=X.a[j][t]<=z;
   }
   int miss=(X.a[j][lower]!=z);
   C.gap[i]+=miss;
   up*=q-lower-miss;down*=1+lower;
   if(lower&1)C.sign=-C.sign;
  }
  CHECK(sum==X.k&&C.gap[i]<=1);
  C.gaps+=C.gap[i];C.tight+=up+down;
  rank+=!C.gap[i];
  for(int r=0;r<i;r++)if(!memcmp(X.z[r],X.z[i],X.m*sizeof(int)))C.copies=true;
 }
 CHECK(rank>=s);
 if(s==X.v){
  int I[8][8];
  for(int r=0;r<s;++r)for(int t=0;t<s;++t)I[r][t]=C.b[r][t+1];
  C.shared=det(I,s);CHECK(C.shared);
 }else{
  // Gaussian row operations modulo 257. A nonzero minor certifies rank
  // over the rationals. The test only needs a sufficient certificate.
  int A[8][8]{};
  int k=0;
  for(int r=0;r<X.v;r++)if(!C.gap[r]){
   for(int j=0;j<s;j++)A[k][j]=C.b[r][j+1];k++;
  }
  for(int j=0;j<s;j++){
   int p=j;while(p<k&&!A[p][j])p++;
   CHECK(p<k);
   if(p!=j)swap(A[p],A[j]);
   for(int i=j+1;i<k;i++)if(A[i][j])
      for(int t=j+1;t<s;t++)A[i][t]=(A[i][t]*A[j][j]-A[j][t]*A[i][j])%257;
  }
 }
 return C;
}
// For each of the two global orientations, sort the level signatures.
// For tied signatures, a group of columns remains interchangeable until
// an earlier sorted row separates it. Minimize each candidate next row
// by sorting each remaining group, and branch over all tied minimizers.
struct Canon{
 const Model& x;
 int w=0,m,v,h=0;
 Key out{};
 array<u64,8> best{},trial{};
 u8 matrix[8][8]{};
 Canon(const Model& model):x(model),m(x.m),v(x.v){
  for(int j=0;j<m;j++)w+=x.a[j][x.q[j]-1];
  out.fill(255);
  for(int f=0;f<2;f++){
    int cost=f?w-x.k:x.k;
    if(cost>out[1])continue;
    Key curr{};curr[0]=(u8)m;curr[1]=(u8)cost;
    array<array<u8,9>,8> lev{};
    array<int,8> ord{};
    for(int j=0;j<m;j++){
     int q=x.q[j],a=x.a[j][q-1];
     lev[j][0]=(u8)q;
     for(int t=1;t<q;t++)lev[j][t]=(u8)(f?a-x.a[j][q-1-t]:x.a[j][t]);
     ord[j]=j;
    }
    sort(ord.begin(),ord.begin()+m,[&](int a,int b){return lev[a]<lev[b];});
    int tie=0;h=2+m;
    for(int j=0;j<m;++j){
     int d=ord[j];
     curr[2+j]=(u8)x.q[d];
     for(int t=1;t<x.q[d];t++)curr[h++]=lev[d][t];
     if(j&&lev[d]==lev[ord[j-1]])tie|=1<<j;
    }
    int cmp=memcmp(curr.data(),out.data(),h);
    if(cmp>0)continue;
    if(cmp<0){out=curr;best.fill(UINT64_MAX);}
    for(int j=0;j<m;j++)for(int i=0;i<v;i++)
      matrix[i][j]=(u8)(f?x.a[j][x.q[j]-1]-x.z[i][j]:x.z[i][j]);
    extend((1<<v)-1,0,ord,tie);
  }
  for(int i=0;i<v;i++)for(int j=0;j<m;j++)out[h++]=(u8)(best[i]>>(8*(m-1-j)));
 }
 void extend(int mask,int r,const array<int,8>& order,int tie){
  if(!tie||r==v){
   int n=r;
   for(int i=0;i<v;i++)if(mask&(1<<i)){
     u64 row=0;for(int j=0;j<m;j++)row=(row<<8)|matrix[i][order[j]];
     int t=n++;
     while(t>r&&trial[t-1]>row){trial[t]=trial[t-1];--t;}
     trial[t]=row;
   }
   if(trial<best)best=trial;
   return;
  }
  array<int,8> next[8];
  u64 minimum=UINT64_MAX;
  int possible=0;
  for(int i=0;i<v;i++)if(mask&(1<<i)){
    auto& a=next[i];a=order;
    const u8* row=matrix[i];
    for(int j=1;j<m;j++)if(tie&(1<<j)){
      int c=a[j],t=j;
      while((tie&(1<<t))&&row[c]<row[a[t-1]]){a[t]=a[t-1];--t;}
      a[t]=c;
    }
    u64 key=0;
    for(int j=0;j<m;j++)key=(key<<8)|row[a[j]];
    if(key<minimum){possible=0;minimum=key;}
    if(key==minimum)possible|=1<<i;
  }
  trial[r]=minimum;
  for(int j=0;j<=r;j++)if(trial[j]!=best[j]){
     if(trial[j]>best[j])return;
     break;
  }
  for(int i=0;i<v;i++)if(possible&(1<<i)){
    int eq=tie;auto& a=next[i];
    for(int j=1;j<m;j++)if(matrix[i][a[j]]!=matrix[i][a[j-1]])eq&=~(1<<j);
    for(int b=i+1;b<v;b++)if(!memcmp(matrix[b],matrix[i],m))possible&=~(1<<b);
    extend(mask^(1<<i),r+1,a,eq);
  }
 }
};

int blockId;
static const int expected[]={0,63704,41744,275392,980324,794112,1427,325106,184236,618428,4930017,9565789,4553727};
vector<Key> seen;

int group(const Key& key,int v){
 if(v==7)return 1;
 int m=key[0],s=0;
 for(int i=0;i<m;i++)s+=key[2+i]-1;
 if(m<=4)return 2;
 if(s<8)return m-2;
 if(m==8)return 12;
 if(m==7)return 11;
 if(m==6)return key[m+1]==4?7:10;
 return key[m+1]==5?6:key[m+1]==4?8:9;
}
Key emit(const Model& X,const Certificate& C){
 Canon can(X);
 auto& key=can.out;
 if(blockId)CHECK(group(key,X.v)==blockId);
 CHECK(can.h<=82);
 string p;
 for(int i=0;i<X.m;i++)p+=char('0'+key[2+i]);
 Counts& cs=totals[p];
 cs.n++;cs.copies+=C.copies;cs.gaps+=C.gaps>0;cs.words+=C.words;cs.tight+=C.tight;cs.both+=C.copies&&(C.gaps>0);
 cs.maxk=max(cs.maxk,int(key[1]));
 cs.maxt=max(cs.maxt,int(*max_element(key.begin()+2+X.m,key.begin()+2+X.m+X.s)));
 seen.push_back(key);
 CHECK(processed < expected[blockId]);
 if((++processed%500000)==0)cout<<"Validated "<<processed<<endl;
 return key;
}
void finish(){

 cout<<"records "<<processed<<endl;
 if(blockId)CHECK(processed==expected[blockId]);
 sort(seen.begin(),seen.end(),[](const Key&a,const Key&b){return memcmp(a.data(),b.data(),82)<0;});
 CHECK(adjacent_find(seen.begin(),seen.end())==seen.end());
 cout<<"profile count copies gaps both words tight maximum_k maximum_level"<<endl;
 for(auto&item:totals){
    auto& c=item.second;
    cout<<item.first<<' '<<c.n<<' '<<c.copies<<' '<<c.gaps<<' '<<c.both<<' '<<c.words<<' '<<c.tight<<' '<<c.maxk<<' '<<c.maxt<<endl;
 }

}

struct Reader{
 vector<u8> bytes;
 size_t pos=0;
 Reader(const string&name){
   ifstream f(name,ios::binary|ios::ate);CHECK(f);
   bytes.resize((size_t)f.tellg());f.seekg(0);
   f.read((char*)bytes.data(),bytes.size());CHECK(f);
 }
 bool more(){return pos<bytes.size();}
 u64 get(int n){
   CHECK(pos+n<=bytes.size());
   u64 a=0;for(int j=0;j<n;j++)a|=u64(bytes[pos++])<<(8*j);return a;
 }
 void header(const string&s){for(char v:s)CHECK(get(1)==unsigned(v));}
};
void sixth(const string&base){
 {
  Reader F(base+"six-binary.bin");F.header("CUBEMASK1");
  while(F.more()){
    Model x{};x.v=x.s=8;x.m=7;
    for(int j=0;j<6;j++){x.q[j]=2;x.a[j][1]=(int)F.get(1);}
    x.k=(int)F.get(2);x.q[6]=3;x.a[6][1]=(int)F.get(2);x.a[6][2]=(int)F.get(2);
    u64 n=F.get(8);
    for(u64 i=0;i<n;i++){
      auto mask=F.get(8);
      int r=0;
      for(int t=0;mask;t++,mask>>=1)if(mask&1){
        CHECK(r<8);
        int l=x.k;
        for(int j=0;j<6;j++)l-=x.z[r][j]=x.a[j][1]*((t>>(5-j))&1);
        x.z[r++][6]=l;
      }
      CHECK(r==8);
      auto c=inspect(x);

      emit(x,c);
    }
  }

 }
}
void oct(const string&base){
 {
  ifstream f(base+"eight-basis.keys");CHECK(f);
  string row;int plane=-1,n=0;
  Model x{};x.m=x.s=x.v=8;
  while(getline(f,row)){
    if(!row.empty()&&row.back()=='\r')row.pop_back();CHECK(row.size()>=2);
    if(row[0]=='P'){
      CHECK(plane==-1);
      istringstream in(row.substr(1));CHECK(in>>plane>>x.k);CHECK(plane>=0&&x.k>=1&&x.k<=255);
      for(int i=0;i<8;i++){x.q[i]=2;CHECK(in>>x.a[i][1]);CHECK(x.a[i][1]>=1&&x.a[i][1]<=255);}
      n=0;
    }else if(row[0]=='C'){
      istringstream in(row.substr(1));int old,count;CHECK(in>>old>>count);CHECK(plane==old&&plane!=-1&&n==count);plane=-1;
    }else{
      CHECK(plane!=-1&&row.size()==16);
      auto digit=[](char c){CHECK(('0'<=c&&c<='9')||('a'<=c&&c<='f'));return c<='9'?c-'0':c-'a'+10;};
      for(int i=0;i<8;i++){
        int b=digit(row[2*i])*16+digit(row[2*i+1]);
        for(int j=0;j<8;j++)x.z[i][j]=x.a[j][1]*((b>>(7-j))&1);
      }
      auto c=inspect(x);emit(x,c);n++;
    }
  }
  CHECK(f.eof()&&plane==-1);

 }
}

// Two ternary settings. Reconstruct the eight threshold coordinates
// by fraction-free elimination on the seven row differences.
using Partition=array<int,8>;
vector<Partition> labels[4];
void buildParts(int d,Partition &a,int r,int levels){
 if(r==8){if(levels==d)labels[d].push_back(a);return;}
 for(int t=0;t<d&&t<=levels;t++){
   a[r]=t;buildParts(d,a,r+1,max(levels,t+1));
 }
}
using Pair=array<int,2>;
vector<Pair> pairs;
// A pair of ternary partitions of eight elements is an incidence matrix
// up to independent permutations of its three rows and three columns,
// and transposition. Compute its lexicographically least partition pair
// by scanning restricted growth words in order, caching all equivalent
// encodings. This avoids materializing 40320 permutations for each pair.
void readPairs(){
 Partition w{};
 for(int n:{2,3})buildParts(n,w,1,1);
 CHECK(labels[2].size()==127 && labels[3].size()==966);
 // Collision-free base-nine index in a set, not a binary fingerprint.
 map<u64,int> all;
 auto pack=[](const int (&x)[3][3],const array<int,3>&r,const array<int,3>&c,bool flip){
   u64 val=0;
   for(int i:r)for(int j:c)val=val*9+unsigned(flip?x[j][i]:x[i][j]);
   return val;
 };
 const array<int,3> fixed{0,1,2};
 for(int a=0;a<966;a++)for(int b=a+1;b<966;b++){
   int m[3][3]{};
   for(int l=0;l<8;l++)++m[labels[3][a][l]][labels[3][b][l]];
   if(all.count(pack(m,fixed,fixed,false)))continue;
   pairs.push_back({a,b});
   auto r=fixed;
   do{
     auto c=fixed;
     do{for(bool f:{false,true}){
       auto &slot=all[pack(m,r,c,f)];
       CHECK(!slot||slot==int(pairs.size()));slot=int(pairs.size());
     }}while(next_permutation(c.begin(),c.end()));
   }while(next_permutation(r.begin(),r.end()));
 }
 CHECK(pairs.size()==123);
}

Model decodeB(u64 value){
 const int id=int(value>>28);
 CHECK(id>=0&&id<123);
 int indexes[6];
 for(int i=0;i<4;i++){
  indexes[i]=(value>>(7*(3-i)))&127;
  CHECK(indexes[i]<127&&(!i||indexes[i-1]<indexes[i]));
 }
 indexes[4]=pairs[id][0];indexes[5]=pairs[id][1];
 int mat[7][8]{};
 for(int i=0;i<7;i++){
  int m=0;
  for(int j=0;j<6;j++){
    auto& u=labels[j<4?2:3][indexes[j]];
    mat[i][m++]=u[i+1]==1;
    if(j>=4)mat[i][m++]=u[i+1]==2;
    CHECK(u[0]==0);
  }
 }
 int old=1;
 for(int j=0;j<7;j++){
   int t=j;while(t<7&&!mat[t][j])t++;
   CHECK(t<7);if(t!=j)swap(mat[t],mat[j]);
   int e=mat[j][j];
   for(int i=j+1;i<7;i++)
     for(int k=j+1;k<8;k++)
       mat[i][k]=(mat[i][k]*e-mat[i][j]*mat[j][k])/old;
   old=e;
 }
 int co[8];co[7]=old;
 for(int i=6;i>=0;--i){
  int z=0;
  for(int j=i+1;j<=7;j++)z-=co[j]*mat[i][j];
  CHECK(z%mat[i][i]==0);co[i]=z/mat[i][i];CHECK(co[i]&&abs(co[i])<=32);
 }
 int g=0;for(int c:co)g=gcd(g,abs(c));
 Model x{};x.v=8;x.m=6;x.s=8;int at=0;
 for(int j=0;j<6;j++){
   int q=x.q[j]=(j<4?2:3),coeff[3]={};
   for(int t=1;t<q;t++)coeff[t]=co[at++]/g;
   int mi=*min_element(coeff,coeff+q);x.k-=mi;
   for(int t=0;t<q;t++)x.a[j][t]=coeff[t]-mi;
   sort(x.a[j],x.a[j]+q);
   for(int r=0;r<8;r++)x.z[r][j]=coeff[labels[q][indexes[j]][r]]-mi;
 }
 return x;
}
Model decodeCanonical(const Key&k,int v){
 Model x{};x.m=k[0];x.k=k[1];x.v=v;CHECK(x.m>=2&&x.m<=v&&v<=8);
 int at=x.m+2;
 for(int i=0;i<x.m;i++){
    x.q[i]=k[2+i];CHECK(x.q[i]>=2&&x.q[i]<=8);
    x.s+=x.q[i]-1;CHECK(x.s<=v);
    for(int j=1;j<x.q[i];j++)x.a[i][j]=k[at++];
 }
 for(int r=0;r<v;r++)for(int j=0;j<x.m;j++)x.z[r][j]=k[at++];
 return x;
}

bool refRecord(istream& in, Key& k){
 int m=in.get();
 if(m==EOF){CHECK(in.eof()&&!in.bad());return false;}
 CHECK(2<=m&&m<=8);
 k.fill(0);k[0]=(u8)m;
 in.read((char*)&k[1],1+m);CHECK(in);
 int s=0;
 for(int j=0;j<m;j++){
   CHECK(k[2+j]>=2&&k[2+j]<=8);s+=k[2+j]-1;
 }
 int v=blockId==1?7:8;
 CHECK(s<=v);
 in.read((char*)&k[2+m],s+m*v);CHECK(in);
 return true;
}
void readText(const string& file,int v){
 ifstream in(file);CHECK(in);
 string line;
 while(getline(in,line)){
   int a[90],n=0;
   const char* ptr=line.data();const char*last=ptr+line.size();
   while(ptr!=last){
     if(*ptr==' '||*ptr=='\t'||*ptr=='\r'){++ptr;continue;}
     CHECK(n<90);
     auto val=from_chars(ptr,last,a[n]);
     CHECK(val.ec==errc{}&&a[n]>=0&&a[n]<=255);ptr=val.ptr;n++;
   }
   if(!n)continue;
   CHECK(n>=3);
   Model x{};x.m=a[0];x.k=a[1];x.v=v;
   CHECK(x.m>=2&&x.m<=v);
   int p=2;
   for(int j=0;j<x.m;j++){
     CHECK(p<n);
     x.q[j]=1+a[p++];CHECK(x.q[j]>=2&&x.q[j]<=8&&p+x.q[j]-1<n);
     x.s+=x.q[j]-1;
     for(int d=1;d<x.q[j];d++)x.a[j][d]=a[p++];
   }
   CHECK(p<n&&a[p++]==v&&p+x.m*v==n);
   for(int r=0;r<v;r++)for(int j=0;j<x.m;j++)x.z[r][j]=a[p++];
   emit(x,inspect(x));
 }
 CHECK(in.eof()&&!in.bad());
}
void generated(const string& base){
 if(blockId==1){
    for(string file:{"lower.retained.keys","mixed.keys","binary.keys"})readText(base+file,7);
 }else if(blockId<9){
   const char* name[]={"","","low-retained-v8.txt","extend-five.keys","extend-six.keys","extend-seven.keys","four-five.keys","five-four.keys","ternary-four.keys"};
   readText(base+name[blockId],8);
 }else if(blockId==9){
    Reader f(base+"three-ternary.bin");
    while(f.more()){
      Model x{};x.v=8;x.m=5;x.s=8;
      CHECK(f.get(1)==5);x.k=(int)f.get(1);
      for(int j=0;j<5;j++){
        x.q[j]=(int)f.get(1)+1;
        CHECK(x.q[j]==(j<2?2:3));
        for(int d=1;d<x.q[j];d++)x.a[j][d]=(int)f.get(1);
      }
      CHECK(f.get(1)==8);
      for(int r=0;r<8;r++)for(int j=0;j<5;j++)x.z[r][j]=(int)f.get(1);
      emit(x,inspect(x));
    }
 }else if(blockId==10){
   readPairs();Reader f(base+"two-ternary.bin");
   while(f.more()){
    Model x=decodeB(f.get(6));emit(x,inspect(x));
   }
 }else if(blockId==11)sixth(base);
 else oct(base);
}
int main(int argc,char**argv){
 try{
   if(argc!=3&&argc!=4)throw runtime_error("Usage: check-streams INDEX REFERENCE.bin [NATIVE-DIRECTORY]");
   blockId=stoi(argv[1]);CHECK(blockId>=1&&blockId<=12);
   seen.reserve(expected[blockId]);
   ifstream input(argv[2],ios::binary);CHECK(input);Key k;
   while(refRecord(input,k)){
      auto x=decodeCanonical(k,blockId==1?7:8);
      auto c=inspect(x);
      CHECK(k==emit(x,c));
   }
   finish();
   if(argc==4){
     auto reference=move(seen);seen.clear();totals.clear();processed=0;
     seen.reserve(expected[blockId]);
     generated(string(argv[3])+"/");
     finish();
     CHECK(reference==seen);
     cout<<"Identical sets of canonical records"<<endl;
   }
   cout<<"PASS"<<endl;
 }catch(const exception&e){cerr<<e.what()<<endl;return 1;}
}
