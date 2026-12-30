using System;
using System.Collections.Generic;
using System.Text.Json;
// Weighted simultaneous conjugates. Only odd q with 3 not dividing q.
public sealed class Four180 {
 const long M=100000000L;
 readonly int Q,N;
 readonly long price;
 readonly long[] U,J,H,W0,W1,W2;
 readonly int[] inv,X,units,b0,b1,b2;
 readonly Item[][] direct,joint,four;
 readonly List<int[]> hits=new List<int[]>();
 long nodes,choices,checks,terms,edges;
 int depth;
 readonly struct Item {public readonly int y;public readonly long v; public Item(int a,long z){y=a;v=z;} }
 static long Up(long a,long b){return (a+b-1)/b;}
 void Bounds(int r) {
   // Sum t(5-t) cos(t theta) sin(pi/q)/sin(t r pi/q).
   Span<long> a=stackalloc long[5];
   long error=0;
   for(int t=1;t<=4;t++){
      int j=t*r%Q,d=Math.Min(j,Q-j),f=t*(5-t),sign=t*r<Q?1:-1;
      a[t]=sign*f*(M/d);
      error+=f*(1+Up(5*M*d,2L*Q*Q));
   }
   const long D=64,den=D*D*D*D;
   long curvature=4*Math.Abs(a[2])+24*Math.Abs(a[3])+80*Math.Abs(a[4]);
   error+=Up(curvature,8*D*D);
   long hi=0,lo=0;
   for(long i= -D;i<=D;i++){
      long u=2*i*i-D*D;
      long v=a[1]*(i*D*D*D)+a[2]*(u*D*D)+a[3]*(i*D*(2*u-D*D))+a[4]*(2*u*u-den);
      hi=Math.Max(hi,v);lo=Math.Min(lo,v);
   }
   H[r]=Up(Up(-lo,den)+error,10);H[Q-r]=Up(Up(hi,den)+error,10);
 }
 public Four180(int q){
   Q=q;N=(q-1)/2;price=Up(M,4*Q);
   inv=new int[N+1];U=new long[N+1];J=new long[Q];H=new long[Q];
   direct=new Item[N+1][];joint=new Item[N+1][];four=new Item[N+1][];
   var loc=new List<int>();
   for(int r=1;r<=N;r++){
      int a=Q,b=r,c=0,d=1;
      while(b>0){int k=a/b;(a,b)=(b,a-k*b);(c,d)=(d,c-k*d);}
      if(a!=1)continue;
      inv[r]=(c%Q+Q)%Q;
      if((long)r*inv[r]%Q!=1)throw new Exception();
      U[r]=Up(M,r)+Up(5*M*r,2L*Q*Q);
      loc.Add(r);
   }
   units=loc.ToArray();
   int max=1;while((long)max*(max+1)<2L*Q)max++;
   X=new int[max+1];W0=new long[max+1];W1=new long[max+1];W2=new long[max+1];
   var rows=new List<Item>[N+1];
   foreach(int x in units)rows[x]=new List<Item>();
   foreach(int r in units)if(r!=1){
     long a=U[r],b=2*U[Math.Min(r*2,Q-2*r)],z=Math.Min(a,b);
     J[r]=Up(b+Up(z*z,2*b),3);J[Q-r]=Up(2*a+b,3);
     Bounds(r);
   }
   b0=new int[N+1];b1=new int[N+1];b2=new int[N+1];
   for(int t=0;t<3;t++){
     foreach(int r in units)if(r!=1){
       long f=t==0?U[r]:t==1?J[r]:H[r],g=t==0?U[r]:t==1?J[Q-r]:H[Q-r];
       long lim=Math.Max(f,g);
       foreach(int y in units){
         long cost=price*y;if(cost>=lim)break;
         int j=(int)((long)y*inv[r]%Q),x=Math.Min(j,Q-j);
         long s=(x==j?f:g)-cost;
         if(y<x&&s>0){rows[x].Add(new Item(y,s));edges++;}
       }
     }
     var matrix=t==0?direct:t==1?joint:four;
     foreach(int x in units){rows[x].Sort(Order);matrix[x]=rows[x].ToArray();rows[x].Clear();}
   }
   foreach(int x in units){
     b0[x]=Gate(x,M/100);b1[x]=Gate(x,M/16);b2[x]=Gate(x,M/4);
   }
 }
 int Need(Item[] row,long score){
    long d=M-score;int used=0;
    foreach(var t in row){
      long v=t.v+price*t.y;
      if(v>=d)return used+(int)Up(t.y*d,v);
      d-=v;used+=t.y;
      if(used>Q)return Q+1;
    }
    return used+(int)Up(d,price);
 }
 int Gate(int x,long extra){
    return Math.Max(Need(four[x],extra),Math.Max(Need(direct[x],extra),Need(joint[x],extra)));
 }
 static int Order(Item a,Item b){return (b.v*a.y).CompareTo(a.v*b.y);}
 bool Can(Item[] L,int hi,int room,long score){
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
 bool Fit(int x,int hi,int room,long s,long t,long v){
   return Can(four[x],hi,room,v)&&Can(direct[x],hi,room,s)&&Can(joint[x],hi,room,t);
 }
 void Step(int i,int x,int sign){
   int r=(int)((long)inv[X[i]]*x%Q);
   W0[i]+=sign*U[Math.Min(r,Q-r)];W1[i]+=sign*J[r];W2[i]+=sign*H[r];
 }
 void Walk(int k,int ix,int room){
   nodes++;depth=Math.Max(depth,k);
   bool full=k>=3;int low=1;
   for(int j=k-1;j>=0;j--)if(W0[j]<M||W1[j]<M||W2[j]<M){full=false;break;}
   if(full){int[] a=new int[k];Array.Copy(X,a,k);Array.Reverse(a);hits.Add(a);}
   while(ix>=0&&units[ix]>room)ix--;
   if(ix<0||ix+k<2)return;
   int hi=units[ix];
   for(int j=k-1;j>=0;j--){
     if(W0[j]>=M&&W1[j]>=M&&W2[j]>=M)continue;
     int x=X[j];
     if(!Fit(x,hi,room,W0[j],W1[j],W2[j]))return;
     if(k<=2||hi-low>8){
       int l=low-1,h=hi;
       while(l+1<h){int v=(l+h)/2;if(Fit(x,v,room,W0[j],W1[j],W2[j]))h=v;else l=v;}
       low=h;
     }
   }
   for(int i=ix;i>=0&&units[i]>=low&&i+k>=2;i--){
     int x=units[i],b=room-x;
     if(k<2&&b<units[0]+(k==0?units[1]:0))continue;
     choices++;long s=0,t=0,v=0;
     for(int j=0;j<k;j++){
       int r=(int)((long)inv[x]*X[j]%Q);s+=U[Math.Min(r,Q-r)];t+=J[r];v+=H[r];
     }
     long top=Math.Max(s,Math.Max(t,v));
     if((top<=M/100&&b<b0[x])||(top<=M/16&&b<b1[x])||(top<=M/4&&b<b2[x]))continue;
     if(!Fit(x,x-1,b,s,t,v))continue;
     X[k]=x;W0[k]=s;W1[k]=t;W2[k]=v;
     for(int j=0;j<k;j++)Step(j,x,1);
     Walk(k+1,i-1,b);
     for(int j=0;j<k;j++)Step(j,x,-1);
   }
 }
 public static string[] Range(int start,int end,int workers){
    var ans=new string[end-start+1];
    System.Threading.Tasks.Parallel.For(start,end+1,new System.Threading.Tasks.ParallelOptions{MaxDegreeOfParallelism=workers},q=>{
       if(q%2!=0&&q%3!=0)ans[q-start]=Run(q);
    });
    return Array.FindAll(ans,v=>v!=null);
 }
 public static string Run(int q){
   if(q<7||q%2!=1||q%3==0||q>200000)throw new Exception();
   var s=new Four180(q);s.Walk(0,s.units.Length-1,q-1);
   return JsonSerializer.Serialize(new {q,count=s.units.Length,s.edges,s.nodes,s.choices,s.checks,s.terms,s.depth,s.hits});
 }
}
