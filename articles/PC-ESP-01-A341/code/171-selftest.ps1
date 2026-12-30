$ErrorActionPreference='Stop'
# Compile a test-only public method inside each actual search class.
$method=@'
public static string Verify() {
 int[] qs={41,43,53,59,61,63,65,71,81,89,97,101,121,127,128,129,191,192,193,255,256,257,359,389,509,512,521,797,997,1024,1213,1571,1879,1949,2053,3001,3499};
 var rnd=new Random(171);
 long states=0,entries=0,reject=0,allow=0;
 foreach(int period in qs){
    if(Max==18&&period>=1950)continue;
    var p=new CLASS(period,Max-1);
    if(p.n<Max-1)continue;
    int n=p.n;
    for(int run=0;run<24;run++){
       int[] u=(int[])p.units.Clone();
       for(int j=1;j<n;j++){int h=rnd.Next(j+1);int x=u[j];u[j]=u[h];u[h]=x;}
       int[] direct=new int[period],next=new int[period];direct[0]=1;
       Array.Clear(p.ban);
       for(int j=0;j<n;j++)if(j>=Max&&rnd.Next(5)==0)p.ban[u[j]]=true;
       for(int k=1;k<=Math.Min(Max,n);k++){
          int x=u[k-1],v=run%2==0?x:p.inv[x];p.chosen[k-1]=x;p.ban[x]=true;
          int room=Math.Max(0,Max-k-(run%3));
          bool ok=p.Step(p.DH,p.DV,k,v,room);
          int slots=0,unique=0;
          for(int j=0;j<period;j++){
             int val=direct[j]+direct[(j+period-v)%period];
             next[j]=val;
             bool empty=(p.DH[k][j/64]&(1UL<<(j%64)))!=0;
             bool one=(p.DV[k][j/64]&(1UL<<(j%64)))!=0;
             if(empty!=(val==0)||one!=(val==1))throw new Exception("residue count");
             if(empty)slots++;if(one)unique++;entries++;
          }
          if(ok!=(slots>=room&&unique>0))throw new Exception("room");
          if(!ok){p.Finish(p.DH[k]);p.Finish(p.DV[k]);}
          int[] tmp=direct;direct=next;next=tmp;states++;
          if(k<3||k==Max||k==n)continue;
          int m=Math.Min(Max,n)-k;
          for(int j=0;j<k;j++){
             int sum0=0;
             for(int i=0;i<k;i++)if(j!=i)sum0+=p.val[u[j]][u[i]];
             p.cost[j]=sum0;
          }
          if(p.Fits(k,m)){allow++;continue;}
          reject++;
          long need=0,got=0;var allScores=new List<long>();
          for(int j=0;j<k;j++)need+=(long)p.coef[j]*Math.Max(0,Scale-p.cost[j]);
          for(int j=0;j<n;j++){
             int y=u[j];if(p.ban[y])continue;
             long a=0;
             for(int i=0;i<k;i++){
                int d=Math.Max(0,Scale-p.cost[i]);
                int r=p.Mod(y*p.inv[u[i]]);
                int w=p.cap[Array.BinarySearch(p.units,r)];
                a+=(long)Math.Min(d,w)*p.coef[i];
             }
             allScores.Add(a);
          }
          allScores.Sort();
          for(int j=1;j<=Math.Min(m,allScores.Count);j++)got+=allScores[allScores.Count-j];
          if(got>=need)throw new Exception("invalid dual exclusion");
       }
    }
 }
 return "{\"max\":"+Max+",\"states\":"+states+",\"entries\":"+entries+",\"reject\":"+reject+",\"allow\":"+allow+"}";
}
'@
foreach($spec in @(@('171-dual.cs','Dual171'),@('171-wide.cs','Wide171'))){
 $src=Get-Content -LiteralPath (Join-Path $PSScriptRoot $spec[0]) -Raw -Encoding UTF8
 $src=$src.Substring(0,$src.LastIndexOf('}'))+$method.Replace('CLASS',$spec[1])+"}"
 Add-Type -TypeDefinition $src -CompilerOptions '/optimize+'
 $type=$spec[1] -as [type]
 $type::Verify()
}
