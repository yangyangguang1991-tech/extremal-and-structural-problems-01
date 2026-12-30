using System;
using System.Collections.Generic;
using System.Text.Json;
public sealed class InverseRows173 {
    const long M=100000000L;
    readonly int q;
    readonly int[] inv, X, unit;
    readonly long[] weight, maxleft, slack;
    long nodes,pass,retained,anchors,full;
    readonly List<int[]> hits=new List<int[]>();
    int min;
    long U(int x,int b){
       int r=(x*inv[b])%q;
       return weight[Math.Min(r,q-r)];
    }
    public InverseRows173(int q){
       this.q=q;
       int N=(q+1)/2;
       inv=new int[N];X=new int[N];unit=new int[N];
       maxleft=new long[N+1];slack=new long[N];weight=new long[N];
       for(int b=1;b<N;b++){
          int a=q,v=b,l=0,h=1;
          while(v!=0){int k=a/v;a-=k*v;l-=k*h;(a,v)=(v,a);(l,h)=(h,l);}
          if(a!=1)continue;
          inv[b]=(l%q+q)%q;
          if((inv[b]*b)%q!=1)throw new Exception();
          long Q=3L*q*q,d=b*(Q-5L*b*b);
          weight[b]=(Q*M+d-1)/d;
       }
    }
    void Extend(int n,int count,int room,long need){
       nodes++;
       if(need<=0 && n>=3){
         full++;
         bool ok=true;
         for(int i=1;i<n&&ok;i++){
            long s=0;for(int j=0;j<n;j++)if(i!=j)s+=U(X[i],X[j]);
            if(s<M)ok=false;
         }
         if(ok){
           int[] a=new int[n];Array.Copy(X,a,n);Array.Sort(a);hits.Add(a);
         }
       }
       if(count==0||room<=min)return;
       if(need>0){
         if((q-min)*need>M*room+maxleft[count])return;
         long total=0;
         for(int i=0;i<count;i++)if(unit[i]<=room)total+=U(min,unit[i]);
         if(total<need)return;
       }
       pass++;
       for(int i=count-1;i>=0;i--){
          int y=unit[i];
          if(y>room)continue;
          if((q-min)*need>M*room+maxleft[i]+slack[y])continue;
          X[n]=y;Extend(n+1,i,room-y,need-U(min,y));
       }
    }
    string Process(){
       for(int s=1;3*s<q;s++){
          if(inv[s]==0)continue;
          anchors++;
          long surplus=0;
          for(int b=s+1;2*b<q;b++)if(inv[b]!=0){
             long v=U(s,b)*(q-s)-M*b;
             slack[b]=v;if(v>0)surplus+=v;
          }
          int k=0;
          for(int b=s+1;2*b<q;b++)if(inv[b]!=0&&slack[b]>=-surplus){
             unit[k++]=b;
             maxleft[k]=maxleft[k-1]+Math.Max(slack[b],0L);
          }
          if(k<2)continue;
          retained++;X[0]=s;min=s;
          Extend(1,k,q-s,M);
       }
       return JsonSerializer.Serialize(new {q,anchors,retained,nodes,pass,full,hits});
    }
    public static string Check(int q){return new InverseRows173(q).Process();}
}
