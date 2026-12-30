using System;
using System.Collections.Generic;
using System.Text.Json;

// Simultaneous first- and second-frequency restrictions on positive representatives.
public sealed class Joint176 {
 const long M=100000000L;
 readonly int Q,N;
 readonly long price;
 readonly long[] U,J,W0,W1;
 readonly int[] inv,X,units;
 readonly List<Item>[] direct,joint;
 readonly List<int[]> hits=new List<int[]>();
 long nodes,choices,checks,terms,edges;
 int depth;
 struct Item {public int y;public long v; public Item(int a,long z){y=a;v=z;} }
 static long Up(long a,long b){return (a+b-1)/b;}
 public Joint176(int q){
   Q=q;N=(q-1)/2;price=Up(M,4*Q);
   inv=new int[N+1];U=new long[N+1];J=new long[Q];
   direct=new List<Item>[N+1];joint=new List<Item>[N+1];
   var loc=new List<int>();
   for(int r=1;r<=N;r++){
      int a=Q,b=r,c=0,d=1;
      while(b>0){int k=a/b;(a,b)=(b,a-k*b);(c,d)=(d,c-k*d);}
      if(a!=1)continue;
      inv[r]=(c%Q+Q)%Q;
      if((long)r*inv[r]%Q!=1)throw new Exception();
      U[r]=Up(M,r)+Up(5*M*r,2L*Q*Q);
      loc.Add(r);direct[r]=new List<Item>();joint[r]=new List<Item>();
   }
   units=loc.ToArray();
   int max=1;while((long)max*(max+1)<2L*Q)max++;
   X=new int[max+1];W0=new long[max+1];W1=new long[max+1];
   foreach(int r in units){
     if(r==1)continue;
     long a=U[r],b=2*U[Math.Min(r*2,Q-2*r)];
     long z=Math.Min(a,b);
     J[r]=Up(b+Up(z*z,2*b),3);J[Q-r]=Up(2*a+b,3);
     long lim=Math.Max(a,J[Q-r]);
     foreach(int y in units){
       long baseCost=price*y;if(baseCost>=lim)break;
       int j=(int)((long)y*inv[r]%Q),x=Math.Min(j,Q-j);
       long ds=a-baseCost,js=J[j==x?r:Q-r]-baseCost;
       if(ds>0)direct[x].Add(new Item(y,ds));
       if(js>0)joint[x].Add(new Item(y,js));edges++;
     }
   }
   foreach(int x in units){direct[x].Sort(Order);joint[x].Sort(Order);}
 }
 static int Order(Item a,Item b){return (b.v*a.y).CompareTo(a.v*b.y);}
 bool Can(List<Item> L,int hi,int room,long score){
   checks++;
   long d=M-score-price*room;
   if(d<=0)return true;
   if(hi<1||room==0)return false;
   foreach(Item t in L){
      terms++;
      if(t.y>hi)continue;
      if(t.y>=room)return t.v*room>=d*t.y;
      d-=t.v;if(d<=0)return true;
      room-=t.y;
   }
   return false;
 }
 bool Fit(int x,int hi,int room,long s,long t){
   return Can(direct[x],hi,room,s)&&Can(joint[x],hi,room,t);
 }
 void Step(int i,int x,int sign){
   int r=(int)((long)inv[X[i]]*x%Q);
   W0[i]+=sign*U[Math.Min(r,Q-r)];W1[i]+=sign*J[r];
 }
 void Walk(int k,int ix,int room){
   nodes++;depth=Math.Max(depth,k);
   bool full=k>=3;int low=1;
   for(int j=k-1;j>=0;j--)if(W0[j]<M||W1[j]<M){full=false;break;}
   if(full){int[] a=new int[k];Array.Copy(X,a,k);Array.Reverse(a);hits.Add(a);}
   while(ix>=0&&units[ix]>room)ix--;
   if(ix<0||ix+k<2)return;
   int hi=units[ix];
   for(int j=k-1;j>=0;j--){
     if(W0[j]>=M&&W1[j]>=M)continue;
     int x=X[j];
     if(!Fit(x,hi,room,W0[j],W1[j]))return;
     if(k<=2||hi-low>8){
       int l=low-1,h=hi;
       while(l+1<h){int v=(l+h)/2;if(Fit(x,v,room,W0[j],W1[j]))h=v;else l=v;}
       low=h;
     }
   }
   for(int i=ix;i>=0&&units[i]>=low&&i+k>=2;i--){
     int x=units[i],b=room-x;
     if(k<2&&b<units[0]+(k==0?units[1]:0))continue;
     choices++;long s=0,t=0;
     for(int j=0;j<k;j++){
       int r=(int)((long)inv[x]*X[j]%Q);s+=U[Math.Min(r,Q-r)];t+=J[r];
     }
     if(!Fit(x,x-1,b,s,t))continue;
     X[k]=x;W0[k]=s;W1[k]=t;
     for(int j=0;j<k;j++)Step(j,x,1);
     Walk(k+1,i-1,b);
     for(int j=0;j<k;j++)Step(j,x,-1);
   }
 }
 public static string Run(int q){
   if(q<7||q%2!=1||q>1000000)throw new Exception();
   var s=new Joint176(q);s.Walk(0,s.units.Length-1,q-1);
   return JsonSerializer.Serialize(new {q,count=s.units.Length,s.edges,s.nodes,s.choices,s.checks,s.terms,s.depth,s.hits});
 }
}
