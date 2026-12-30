using System;
using System.Collections.Generic;
using System.Numerics;
using System.Threading.Tasks;
using System.Text.Json;
using System.IO;

public sealed class Sparse171 {
 const int M=10000000;
 readonly int q,lo,hi,max,range,L,T;
 readonly int[] inv,units,weight,head;
 readonly bool[] excluded;
 readonly bool useBits;
 readonly BigInteger all;
 readonly int[] X=new int[20],Y=new int[20],coeff=new int[20],top=new int[20],diff=new int[20];
 readonly int[][] selected=new int[21][];
 readonly int[] keys;
 readonly long[] scores;
 readonly List<int[]> hits=new List<int[]>();
 long nodes,stopped,dual,leaf,vis;
 int roots;
 static int Ceil(long a,long b){return checked((int)((a+b-1)/b));}
 int Norm(long a){int t=(int)(a%q);return Math.Min(t,q-t);}
 int Val(int x,int y){return weight[Norm((long)inv[x]*y)];}
 public Sparse171(int d,int low,int upper){
   q=d;lo=low;hi=upper;range=(q+1)/2;
   var u=new List<int>();
   inv=new int[range];weight=new int[range];
   long Q=(long)q*q;
   for(int j=1;j<range;j++){
      int a=q,b=j,r=0,t=1;
      while(b>0){int k=a/b;int c=a-b*k;a=b;b=c;c=r-k*t;r=t;t=c;}
      if(a!=1)continue;
      inv[j]=(r+q)%q;
      if((long)inv[j]*j%q!=1)throw new Exception("inverse");
      // 3 q^2 / (r (3q^2-5r^2)), with outward rounding.
      int v=Ceil(3L*Q*M,(long)j*(3L*Q-5L*j*j));
      if(u.Count!=0)v=Math.Min(v,weight[u[u.Count-1]]);
      weight[j]=v;u.Add(j);
   }
   units=u.ToArray();max=Math.Min(units.Length,upper);
   if(max<lo)return;
   excluded=new bool[range];head=new int[21];
   for(int j=1;j<max;j++)head[j]=head[j-1]+weight[units[j]];
   for(int j=0;j<=max;j++)selected[j]=new int[units.Length];
   useBits=q<=3500;
   if(useBits)all=(BigInteger.One<<q)-BigInteger.One;
   L=Math.Min(64,units.Length-1);T=L+1<units.Length?weight[units[L+1]]:0;
   keys=new int[20*L+1];scores=new long[range];
 }
 BigInteger Move(BigInteger b,int j){return ((b<<j)&all)|(b>>(q-j));}
 bool Advance(ref BigInteger B,ref BigInteger C,int j){
   if(B.IsZero)return false;
   BigInteger g=Move(B,j);
   C|=Move(C,j)|(g&B);B|=g;
   if(B==C){B=BigInteger.Zero;return false;}
   return true;
 }
 // Only the first L distances in each row exceed the common tail bound T.
 bool Bound(int k,int m){
   int f=0;
   for(int i=0;i<k;i++){
     diff[i]=M-Y[i]-m*T;
     coeff[i]=Math.Max(0,diff[i]/12500);f+=coeff[i];
   }
   if(f==0)return true;
   int rounds=q<400?3:4;
   for(int step=0;step<rounds;step++){
     vis++;
     long need=0;int cnt=0;
     for(int i=0;i<k;i++){
       int h=coeff[i];if(h<=0)continue;
       int x=X[i];need+=(long)h*diff[i];
       for(int j=1;j<=L;j++){
         int r=units[j],y=Norm((long)x*r);
         if(excluded[y])continue;
         int add=Math.Min(diff[i],weight[r]-T);
         if(add<=0)continue;
         if(scores[y]==0)keys[cnt++]=y;
         scores[y]+=(long)h*add;
       }
     }
     int n=0,z=0;long picked=0,cur=0;
     for(int i=0;i<cnt;i++){
       int y=keys[i];long a=scores[y];if(a<=cur)continue;
       picked+=a;
       if(n<m)top[n++]=y;
       else{picked-=cur;top[z]=y;}
       if(n==m){
         z=0;cur=scores[top[0]];
         for(int j=1;j<m;j++)if(scores[top[j]]<cur){cur=scores[top[j]];z=j;}
       }
     }
     for(int i=0;i<cnt;i++)scores[keys[i]]=0;
     if(picked<need)return false;
     if(need<=0||step+1==rounds)break;
     for(int i=0;i<k;i++)if(diff[i]>0){
        int v=diff[i];
        for(int a=0;a<n;a++)v-=Math.Clamp(Val(X[i],top[a])-T,0,diff[i]);
        coeff[i]=Math.Clamp(coeff[i]+v/(12500+step*7500),0,4000);
     }
   }
   return true;
 }
 void Place(int k,int v){
   int s=0;
   for(int j=0;j<k;j++){Y[j]+=Val(X[j],v);s+=Val(v,X[j]);}
   Y[k]=s;X[k]=v;excluded[v]=true;
 }
 void Remove(int k){for(int j=0;j<k;j++)Y[j]-=Val(X[j],X[k]);}
 void Explore(int k,int old,BigInteger B,BigInteger C,BigInteger D,BigInteger E){
    nodes++;int m=max-k,p=0;
    for(int i=1;i<k;i++)if(Y[i]<Y[p])p=i;
    int gap=M-Y[p];
    if(gap>head[m])return;
    if(k>=lo&&gap<=0){
       leaf++;
       int[] row=new int[k];Array.Copy(X,row,k);
       hits.Add(row);
    }
    if(m==0)return;
    if(useBits){
       for(int i=old;i<k;i++){
          bool a=Advance(ref B,ref C,X[i]),b=Advance(ref D,ref E,inv[X[i]]);
          if(!a&&!b){stopped++;return;}
       }
    }
    if(gap>0&&k>=4&&q>=166&&!Bound(k,m)){dual++;return;}
    int v=X[p],used=0,pos=1,ahead=0,pot=0;
    int[] tmp=selected[k];
    for(int j=1;j<units.Length;j++){
       int y=Norm((long)v*units[j]);if(excluded[y])continue;
       while(ahead<m&&pos<units.Length){
          int r=units[pos++];
          if(!excluded[Norm((long)v*r)]){ahead++;pot+=weight[r];}
       }
       if(k+ahead<lo||pot<gap)break;
       pot-=weight[units[j]];ahead--;
       tmp[used++]=y;Place(k,y);
       Explore(k+1,k,B,C,D,E);
       Remove(k);
    }
    for(int j=0;j<used;j++)excluded[tmp[j]]=false;
 }
 public string Test(int[][] seeds){
    if(max>=lo){
       bool single=seeds==null;
       if(single){excluded[2]=excluded[3]=true;seeds=new int[][]{new int[]{1}};}
       foreach(int[] root in seeds){
          int k=root.Length;if(k>max)continue;
          for(int i=0;i<k;i++){
             if(excluded[root[i]]||inv[root[i]]==0)throw new Exception("bad seed");
             Place(i,root[i]);
          }
          roots++;Explore(k,0,1,0,1,0);
          foreach(int y in root)excluded[y]=false;
       }
    }
    return JsonSerializer.Serialize(new {q,lo,hi,roots,nodes,stopped,dual,vis,leaf,hits});
 }
 public sealed class Data {public int q {get;set;} public int[][] roots {get;set;}}
 public static string[] Execute(string[] batch,int lo,int hi,int jobs){
    var ans=new string[batch.Length];
    Parallel.For(0,batch.Length,new ParallelOptions {MaxDegreeOfParallelism=jobs},i=>{
      var e=JsonSerializer.Deserialize<Data>(batch[i]);
      ans[i]=new Sparse171(e.q,lo,hi).Test(e.roots);
    });
    return ans;
 }
}
