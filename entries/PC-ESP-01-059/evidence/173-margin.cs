using System;
using System.Collections.Generic;
using System.Text.Json;
public sealed class Margin173 {
   const long M=10000000000L;
   readonly int q,B,N;
   readonly long target;
   readonly long[][] joint,pair;
   readonly int[][] heavy;
   readonly int[] anchor;
   readonly long[] surplus;
   readonly int[] U,inv,P;
   readonly long[] weights,sum;
   readonly long[][] table,tail,half,all;
   readonly List<int[]> hits=new List<int[]>();
   long nodes,tests,steps,calc;
   int maxSize;
   public Margin173(int modulus,int loss){
      q=modulus;B=101*q/100;
      target=M-(M/1000)*loss;
      var units=new List<int>();var inverses=new List<int>();
      weights=new long[(q+1)/2];
      for(int b=1;2*b<q;b++){
         int a=q,v=b,r=0,s=1;
         while(v>0){int k=a/v;(a,v)=(v,a-k*v);(r,s)=(s,r-k*s);}
         if(a!=1)continue;
         r=(r%q+q)%q;
         if((r*b)%q!=1)throw new Exception();
         units.Add(b);inverses.Add(r);
         long Q=3L*q*q,d=b*(Q-5L*b*b);
         weights[b]=(Q*M+d-1)/d;
      }
      U=units.ToArray();inv=inverses.ToArray();N=U.Length;
      P=new int[N];sum=new long[N];table=new long[N][];
      tail=new long[N][];half=new long[N][];all=new long[N][];
      joint=new long[N][];pair=new long[N][];
      heavy=new int[N][];anchor=new int[N];surplus=new long[N];
   }
   void prepare(int i){
      if(table[i]!=null)return;
      calc++;
      long[] W=table[i]=new long[N],A=tail[i]=new long[N+1],C=half[i]=new long[N+1],D=all[i]=new long[N+1];
      int x=U[i];
      var shortList=new List<int>();
      if(i>0&&target<M){joint[i]=new long[N+1];pair[i]=new long[N+1];}
      for(int j=N-1;j>=0;j--){
         if(j==i)continue;
         int r=(x*inv[j])%q;
         long w=W[j]=weights[Math.Min(r,q-r)];
         if(j>i){
           long v=w*(q-x),b=U[j]*M;
           if(4*v>3*b)shortList.Add(j);
           A[j]=A[j+1]+Math.Max(0L,v-b);
           C[j]=C[j+1]+Math.Max(0L,2*v-b);
           D[j]=D[j+1]+w;
           if(i>0&&target<M){
             joint[i][j]=joint[i][j+1]+Math.Max(0L,2*(v+(q-1)*table[0][j])-3*b);
             pair[i][j]=pair[i][j+1]+Math.Max(0L,v+2*((q-1)*table[0][j]-b));
           }
         }
      }
      heavy[i]=shortList.ToArray();
   }
   long price(int s,int i){
      if(anchor[i]==s+1)return surplus[i];
      long total=0;
      // A positive term needs at least one of the two weighted rows > 3b/4.
      // Retain even the unavailable suffix elements. This is an upper bound.
      foreach(int j in heavy[s]){
         if(j<=i)break;
         total+=Math.Max(0L,2*((q-U[s])*table[s][j]+(q-U[i])*table[i][j])-3*M*U[j]);
      }
      foreach(int j in heavy[i]){
         long a=(q-U[s])*table[s][j],b=M*U[j];
         if(4*a<=3*b)total+=Math.Max(0L,2*(a+(q-U[i])*table[i][j])-3*b);
      }
      anchor[i]=s+1;
      return surplus[i]=total;
   }
   bool possible(int k,int start,int room){
      tests++;
      for(int j=k-1;j>=0;j--){
         if(sum[j]>=target)continue;
         int i=P[j];long d=target-sum[j],v=d*(q-U[i]);
         if(all[i][start]<d||tail[i][start]+room*M<v||half[i][start]+room*M<2*v)return false;
         if(target<M&&P[0]==0&&j>0&&joint[i][start]+3*room*M<2*(v+(q-1)*(target-sum[0])))return false;
         if(target<M&&P[0]==0&&j>0&&pair[i][start]+2*room*M<v+2*(q-1)*(target-sum[0]))return false;
         if(target<M&&P[0]>0&&j>0&&price(P[0],i)+3*room*M<2*(v+(q-U[P[0]])*(target-sum[0])))return false;
      }
      return true;
   }
   void walk(int k,int start,int room){
      nodes++;maxSize=Math.Max(maxSize,k);
      bool full=k>=3;
      for(int j=0;j<k&&full;j++)if(sum[j]<target)full=false;
      if(full){
         int[] a=new int[k];for(int j=0;j<k;j++)a[j]=U[P[j]];
         hits.Add(a);
      }
      for(int i=start;i<N&&U[i]<=room;i++){
         if(k<2&&(i+2-k>=N||U[i]+U[i+1]+(k==0?U[i+2]:0)>room))break;
         if(!possible(k,i,room))break;
         steps++;
         prepare(i);long m=0;
         for(int j=0;j<k;j++){sum[j]+=table[P[j]][i];m+=table[i][P[j]];}
         P[k]=i;sum[k]=m;walk(k+1,i+1,room-U[i]);
         for(int j=0;j<k;j++)sum[j]-=table[P[j]][i];
      }
   }
   public static string Run(int q,int loss){
      if((loss!=0&&loss!=1&&loss!=33)||q<7||q>(loss==33?2047:1023))throw new Exception();
      var t=new Margin173(q,loss);t.walk(0,0,t.B);
      return JsonSerializer.Serialize(new {q,t.B,t.N,t.nodes,t.steps,t.tests,t.calc,t.maxSize,t.hits});
   }
}
