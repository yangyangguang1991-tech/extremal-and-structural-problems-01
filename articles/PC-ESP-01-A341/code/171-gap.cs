using System;
using System.Collections.Generic;
public sealed class Gap171{
   const int M=10000000,N=20;
   readonly int D,K,C;
   readonly int[] R=new int[N],V=new int[N],Cap=new int[N],weight=new int[N],coeff=new int[N];
   readonly int[,] back=new int[N,N];
   readonly bool[] used;
   readonly int[] recip,keys,best=new int[N];
   readonly long[] score,high=new long[N];
   readonly int[][] history = new int[N+1][];
   readonly long[] byDepth=new long[N+1];
   long nodes,pruned;int largest=1;
   static int Up(long a,long b){return checked((int)((a+b-1)/b));}
   static int G(int a,int b){while(b>0){int r=a%b;a=b;b=r;}return a;}
   public Gap171(int d,int h){
      D=d;K=h;C=Up(3*M,2*D);used=new bool[D];keys=new int[D];score=new long[D];
      recip=new int[D];for(int i=1;i<D;i++)recip[i]=Up(M,i)+C;
      for(int i=1;i<=h;i++)used[i]=true;
      for(int i=0;i<=N;i++)history[i]=new int[D];
      Add(0,1);
   }
   int W(int x,int y,int g){
      if(x==g)return recip[y/x]-C+Up(3L*M*(y/x),(long)D*D);
      return Math.Min(Up(M,2)+Up(6L*M,(long)D*D),Up((long)M*x,(long)g*D-y)+C);
   }
   void Add(int k,int y){
      largest=Math.Max(largest,y);R[k]=y;Cap[k]=Up(2L*M*y,D)+C;V[k]=M;
      for(int i=0;i<k;i++){
         int x=R[i],g=G(x,y);back[k,i]=W(x,y,g);V[i]-=back[k,i];V[k]-=W(y,x,g);
      }
   }
   bool Fits(int k,int l){
      int H=64;
      for(int i=0;i<k;i++){
         weight[i]=Math.Max(Cap[i],recip[H+1]);
         coeff[i]=Math.Max(0,(V[i]-l*weight[i])/10000);
      }
      for(int t=0;t<3;t++){
         long want=0;int count=0;
         for(int i=0;i<k;i++){
            long a=coeff[i];if(a==0)continue;
            int x=R[i],w=weight[i];want+=a*(V[i]-l*w);
            for(int j=2;j<=H&&recip[j]>w;j++){
               int y=x*j;if(2*y>=D)break;
               if(used[y])continue;
               if(score[y]==0)keys[count++]=y;
               score[y]+=a*(recip[j]-w);
            }
         }
         if(want<=0){for(int j=0;j<count;j++)score[keys[j]]=0;return true;}
         long got=0,floor=0;int m=0,z=0;
         for(int j=0;j<count;j++){
            int y=keys[j];long v=score[y];score[y]=0;
            if(v<=floor)continue;
            if(m<l){got+=v;high[m]=v;best[m++]=y;}
            else{got+=v-floor;high[z]=v;best[z]=y;}
            if(m==l){floor=high[0];z=0;for(int i=1;i<l;i++)if(high[i]<floor){floor=high[i];z=i;}}
         }
         if(got<want)return false;
         if(t==2)break;
         for(int i=0;i<k;i++){
            int x=R[i],w=weight[i];long b=V[i]-l*w;
            for(int j=0;j<m;j++){int y=best[j];if(y%x==0&&y>x)b-=Math.Max(0,recip[y/x]-w);}
            coeff[i]=(int)Math.Clamp(coeff[i]+b/(t==0?12500:20000),0L,5000L);
         }
      }
      return true;
   }
   void Explore(int k){
      nodes++;byDepth[k]++;if(nodes%5000000==0)Console.Error.WriteLine(nodes+" "+pruned);
      int l=N-k,z=-1,a=0;
      for(int i=0;i<k;i++){
         int s=V[i],x=R[i];if(s<=l*Cap[i])continue;
         if(l==0)return;
         int ub=0,j=2;
         for(int v=0;v<l;v++){
            while(j*x<D&&used[j*x])j++;
            ub+=Math.Max(Cap[i],recip[j++]);if(ub>=s)break;
         }
         if(ub<s)return;
         if(z<0||s-l*Cap[i]>a-l*Cap[z]){a=s;z=i;}
      }
      if(z<0)throw new Exception("Unresolved "+String.Join(",",R));
      if(k>=4&&!Fits(k,l)){pruned++;return;}
      int root=R[z];
      int[] marked=history[k];
      int cnt=0;
      for(int j=2;(long)(a-l*C)*j<=l*M;j++){
         int y=j*root;
         if(2*y>=D)throw new Exception("Range");
         if(used[y])continue;
         int u=0;for(int b=j;b<j+l;b++)u+=Math.Max(Cap[z],recip[b]);
         if(u<a)break;
         if(cnt==marked.Length)throw new Exception("Capacity");
         used[y]=true;marked[cnt++]=y;Add(k,y);Explore(k+1);
         for(int b=0;b<k;b++)V[b]+=back[k,b];
      }
      for(int j=0;j<cnt;j++)used[marked[j]]=false;
   }
   public string Run(){
      Explore(1);
      return "{\"n\":"+N+",\"D\":"+D+",\"h\":"+K+",\"nodes\":"+nodes+",\"dual\":"+pruned+",\"largest\":"+largest+",\"depth\":["+String.Join(",",byDepth)+"]}";
   }
}
