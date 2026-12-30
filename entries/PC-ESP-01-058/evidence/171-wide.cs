using System;
using System.Collections.Generic;
using System.Numerics;
using System.Text;
using System.Threading.Tasks;

public sealed class Wide171 {
    const int Scale=10000000;
    const int Max=20;
    readonly int q,n,wc,goal;
    readonly int[] units,inv,cap,sum;
    readonly int[][] order,val;
    readonly int[] chosen=new int[Max],cost=new int[Max];
    readonly int[][] undo=new int[Max+1][];
    readonly bool[] ban;
    readonly ulong[][] DH,DV,IH,IV;
    readonly ulong endMask;
    readonly int endBits;
    readonly long[] visits=new long[Max+1], rows=new long[Max+1], dead=new long[Max+1];
    readonly List<string> hits=new List<string>();
    long nodes;
    static int Gcd(int a,int b){while(b!=0){int r=a%b;a=b;b=r;}return a;}
    int Mod(int x){int t=x%q;return t*2<q?t:q-t;}
    ulong[][] Bits(){
       ulong[][] f=new ulong[Max+1][];
       for(int i=0;i<=Max;i++)f[i]=new ulong[wc+1];
       return f;
    }
    void Finish(ulong[] x){
       ulong a=x[0];x[wc-1]&=endMask;
       if(endBits==0){x[wc]=x[0];return;}
       x[wc-1]|=a<<endBits;x[wc]=a>>(64-endBits);
    }
    public Wide171(int modulus,int min){
       q=modulus;goal=min;
       List<int> tmp=new List<int>();
       for(int j=1;2*j<q;j++)if(Gcd(j,q)==1)tmp.Add(j);
       units=tmp.ToArray();n=units.Length;
       if(n<goal)return;
       wc=(q+63)/64;endBits=q%64;
       endMask=endBits==0?ulong.MaxValue:(1UL<<endBits)-1;
       DH=Bits();DV=Bits();IH=Bits();IV=Bits();
       for(int j=0;j<wc;j++)DH[0][j]=IH[0][j]=ulong.MaxValue;
       DH[0][0]--;IH[0][0]--;DV[0][0]=IV[0][0]=1;
       Finish(DH[0]);Finish(IH[0]);Finish(DV[0]);Finish(IV[0]);
       int size=q/2+1;
       inv=new int[size];ban=new bool[size];
       order=new int[size][];val=new int[size][];
       score=new long[size];cap=new int[n];sum=new int[n+1];
       BigInteger Q=(BigInteger)q*q;
       for(int j=0;j<n;j++){
          int r=units[j],a=1;
          int h=q,z0=r,x0=0;
          while(z0!=0){int u0=h/z0;int rem0=h-u0*z0;h=z0;z0=rem0;int s0=x0-u0*a;x0=a;a=s0;}
          a=(x0+q)%q;
          if(a*r%q!=1) throw new Exception("inverse");
          inv[r]=Mod(a);
          BigInteger z=r*r;
          BigInteger den=r*(39*Q*Q-65*z*Q+30*z*z);
          int t=(int)((39*Q*Q*Scale+den-1)/den);
          cap[j]=j==0?t:Math.Min(t,cap[j-1]);
          sum[j+1]=sum[j]+cap[j];
          order[r]=new int[n];val[r]=new int[size];
       }
       for(int j=0;j<n;j++){
          int x=units[j];int[] O=order[x],V=val[x];
          for(int i=0;i<n;i++){int y=Mod(x*units[i]);O[i]=y;V[y]=cap[i];}
       }
       for(int j=0;j<=Max;j++)undo[j]=new int[n];
    }
    // H holds unattained residues, V those with one representation.
    // Each bit row is extended by its first 64 bits past the last residue.
    bool Step(ulong[][] hh,ulong[][] vv,int k,int x,int room){
       ulong[] a=hh[k-1],b=vv[k-1],h=hh[k],v=vv[k];
       int j=q-x;ulong any=0;int slots=0;
       for(int i=0;i<wc;i++){
          int s=j&63,t=j>>6;
          ulong y=a[t]>>s,z=b[t]>>s;
          if(s!=0){y|=a[t+1]<<(64-s);z|=b[t+1]<<(64-s);}
          ulong mask=i==wc-1?endMask:ulong.MaxValue;
          ulong u=(b[i]&y)|(a[i]&z);
          v[i]=u&mask;any|=v[i];
          h[i]=a[i]&y&mask;
          slots+=BitOperations.PopCount(h[i]);
          j+=64;if(j>=q)j-=q;
       }
       if(any==0||slots<room)return false;
       Finish(h);Finish(v);return true;
    }
    string Leaf(int k){
        string[] b=new string[k];for(int i=0;i<k;i++)b[i]=chosen[i].ToString();
        return "["+String.Join(",",b)+"]";
    }
    readonly long[] topS=new long[Max];
    readonly int[] topY=new int[Max],coef=new int[Max];
    long[] score;
    long passes,killed;
    // Nonnegative integral multipliers are heuristics only. The exclusion
    // is a strict integer upper-bound test for the best m remaining points.
    bool Fits(int k,int m){
        int rounds=q>=450?4:3;
        for(int i=0;i<k;i++)coef[i]=Math.Max(0,(Scale-cost[i])/10000);
        for(int t=0;t<rounds;t++){
           passes++;
           Array.Clear(score);
           long want=0;
           for(int i=0;i<k;i++){
              long c=coef[i];if(c<=0)continue;
              int d=Scale-cost[i];want+=c*d;
              int[] W=val[chosen[i]];
              if(d>=5001000){
                 for(int y=1;y<score.Length;y++)score[y]+=c*W[y];
              }else{
                 for(int y=1;y<score.Length;y++)score[y]+=c*Math.Min(d,W[y]);
              }
           }
           if(want<=0)return true;
           int v=0,b=0;long min=-1,got=0;
           for(int j=0;j<n;j++){
              int y=units[j];long u=score[y];if(u<=min||ban[y])continue;
              if(v<m){topS[v]=u;topY[v++]=y;got+=u;}
              else{got+=u-min;topS[b]=u;topY[b]=y;}
              if(v==m){
                 b=0;min=topS[0];
                 for(int z=1;z<v;z++)if(topS[z]<min){min=topS[z];b=z;}
              }
           }
           if(got<want){killed++;return false;}
           if(t+1==rounds)break;
           int step=t==0?80:t==1?50:35;
           for(int i=0;i<k;i++){
              int d=Scale-cost[i];if(d<=0)continue;
              long rem=d;int[] W=val[chosen[i]];
              for(int j=0;j<v;j++)rem-=Math.Min(d,W[topY[j]]);
              coef[i]=(int)Math.Clamp(coef[i]+rem*step/1000000L,0L,5000L);
           }
        }
        return true;
    }
    void Walk(int k,int mode){
       nodes++;visits[k]++;
       int m=Math.Min(Max,n)-k;
       int z=k-1,x=chosen[z],a=cost[z];
       for(int i=0;i<k-1;i++)if(cost[i]<a){z=i;a=cost[i];}
       int need=Scale-a;
       if(need>sum[m+1]-cap[0])return;
       if(need<=0 && k>=goal)hits.Add(Leaf(k));
       if(m==0)return;
       if((mode&1)!=0&&!Step(DH,DV,k,x,Math.Max(1,goal-k)))mode-=1;
       if((mode&2)!=0&&!Step(IH,IV,k,inv[x],Math.Max(0,goal-k-1)))mode-=2;
       if(mode==0){dead[k]++;return;}
       rows[k]++;
       for(int i=k-1;i>=0;i--){
          if(cost[i]>=Scale||i==z)continue;
          int[] L=order[chosen[i]];int t=0,b=cost[i];
          for(int j=1;j<n&&t<m&&b<Scale;j++)if(!ban[L[j]]){t++;b+=cap[j];}
          if(b<Scale)return;
       }
       if(need>0&&k>=(q>=340?4:6)&&q>=189&&!Fits(k,m))return;
       int[] P=order[chosen[z]],d=undo[k];
       int count=0,hi=0,e=1,best=0;
       for(int j=1;j<n;j++){
          int y=P[j];if(ban[y])continue;
          while(hi<m&&e<n){if(!ban[P[e]]){hi++;best+=cap[e];}e++;}
          if(best<need||k+hi<goal)break;
          hi--;best-=cap[j];
          d[count++]=y;ban[y]=true;chosen[k]=y;
          int[] V=val[y];int s=0;
          for(int i=0;i<k;i++){
             int u=chosen[i];s+=V[u];cost[i]+=val[u][y];
          }
          cost[k]=s;Walk(k+1,mode);
          for(int i=0;i<k;i++)cost[i]-=val[chosen[i]][y];
       }
       for(int j=0;j<count;j++)ban[d[j]]=false;
    }
    string Run(){
        if(n>=goal){
            ban[1]=ban[2]=ban[3]=true;chosen[0]=1;
            Walk(1,3);
        }
        return "{\"q\":"+q+",\"n\":"+n+",\"nodes\":"+nodes+",\"dual\":"+passes+",\"cuts\":"+killed+",\"visited\":["+String.Join(",",visits)+"],\"kept\":["+String.Join(",",rows)+"],\"dead\":["+String.Join(",",dead)+"],\"hits\":["+String.Join(",",hits)+"]}";
    }
    public static string[] Execute(int[] periods,int min,int jobs){
       var outp=new string[periods.Length];
       Parallel.For(0,periods.Length,new ParallelOptions{MaxDegreeOfParallelism=jobs},
           i=>{outp[i]=new Wide171(periods[i],min).Run();});
       return outp;
    }
}
