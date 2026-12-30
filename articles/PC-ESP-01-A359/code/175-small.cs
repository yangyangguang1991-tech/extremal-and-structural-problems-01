using System;
using System.Collections.Generic;
using System.Text.Json;
public sealed class Even175 {
 const long M=100000000L;
 const long goal=97000000L;
 readonly int Q,N,B;
 readonly long price;
 readonly long[] wt,score,initial;
 readonly int[] inv,X,units;
 readonly List<Item>[] list;
 readonly List<int[]> hits=new List<int[]>();
 long nodes,choices,checks,terms,edges;
 int depth;
 struct Item {public int y;public long value; public Item(int a,long v){y=a;value=v;} }
 public Even175(int q){
   Q=q;N=(q-1)/2;B=q;price=(M+4*Q-1)/(4*Q);
   inv=new int[N+1];wt=new long[N+1];initial=new long[N+1];
   list=new List<Item>[N+1];X=new int[N+1];score=new long[N+1];
   var loc=new List<int>();
   for(int r=1;r<=N;r++){
      int a=Q,b=r,c=0,d=1;
      while(b>0){int k=a/b;(a,b)=(b,a-k*b);(c,d)=(d,c-k*d);}
      if(a!=1)continue;
      inv[r]=(c%Q+Q)%Q;if(r*inv[r]%Q!=1)throw new Exception();
      long h=3L*Q*Q,v=r*(h-5L*r*r);
      wt[r]=(h*M+v-1)/v;
      loc.Add(r);list[r]=new List<Item>();
   }
   units=loc.ToArray();
   foreach(int r in units){
     if(r==1)continue;
     foreach(int y in units){
       long v=wt[r]-price*y;if(v<=0)break;
       int j=(y*inv[r])%Q,x=Math.Min(j,Q-j);
       list[x].Add(new Item(y,v));edges++;
       if(y<x)initial[x]+=v;
     }
   }
   foreach(int x in units)list[x].Sort((a,b)=>(b.value*a.y).CompareTo(a.value*b.y));
 }
 long val(int x,int y){int r=y*inv[x]%Q;return wt[Math.Min(r,Q-r)];}
 bool can(int x,int hi,int room,long deficit){
   checks++;
   long d=deficit-price*room;
   if(d<=0)return true;
   if(hi<1||room==0)return false;
   if(hi<x&&initial[x]<d)return false;
   foreach(Item t in list[x]){
      terms++;
      if(t.y>hi)continue;
      if(t.y>=room)return t.value*room>=d*t.y;
      d-=t.value;if(d<=0)return true;
      room-=t.y;
   }
   return false;
 }
 void walk(int k,int ix,int room){
   nodes++;depth=Math.Max(depth,k);
   bool full=k>=3;int low=1;
   for(int j=k-1;j>=0;j--)if(score[j]<goal){full=false;break;}
   if(full){int[] a=new int[k];Array.Copy(X,a,k);Array.Reverse(a);hits.Add(a);}
   while(ix>=0&&units[ix]>room)ix--;
   if(ix<0||ix+k<2)return;
   int hi=units[ix];
   for(int j=k-1;j>=0;j--){
     if(score[j]>=goal)continue;
     int a=X[j];long d=goal-score[j];
     if(!can(a,hi,room,d))return;
     if(k<=2||hi-low>8){
       int l=low-1,h=hi;
       while(l+1<h){int v=(l+h)/2;if(can(a,v,room,d))h=v;else l=v;}
       low=h;
     }
   }
   for(int i=ix;i>=0&&units[i]>=low&&i+k>=2;i--){
     int x=units[i],b=room-x;
     if(k<2&&b<units[0]+(k==0?units[1]:0))continue;
     choices++;long s=0;
     for(int j=0;j<k;j++)s+=val(x,X[j]);
     if(!can(x,x-1,b,goal-s))continue;
     X[k]=x;score[k]=s;
     for(int j=0;j<k;j++)score[j]+=val(X[j],x);
     walk(k+1,i-1,b);
     for(int j=0;j<k;j++)score[j]-=val(X[j],x);
   }
 }
 public static string Run(int q){
   if(q<8||q>4096||q%2!=0)throw new Exception();
   var s=new Even175(q);s.walk(0,s.units.Length-1,s.B);
   return JsonSerializer.Serialize(new {q,count=s.units.Length,s.edges,s.nodes,s.choices,s.checks,s.terms,s.depth,s.hits});
 }
}
