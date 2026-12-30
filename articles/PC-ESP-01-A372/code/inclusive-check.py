"""Repeat the one-frequency enumeration with inclusive budget q. Requires PowerShell 7."""
import hashlib, json, os, pathlib, shutil, subprocess, tempfile
from math import gcd

source = r"""
using System;
using System.Collections.Generic;
using System.Text.Json;

// Single-frequency cross-check. Each row is built by marching through rx (mod q).
public sealed class One180 {
 const long M=100000000;
 readonly int q,n;
 readonly long unitPrice;
 readonly long[] weight;
 readonly int[] order,path,gate,gate2;
 readonly long[] score;
 readonly ushort[][] label;
 readonly Pair[][] bySize,byRatio;
 readonly List<int[]> hits=new List<int[]>();
 long nodes,choices,terms;
 int depth;
 readonly struct Pair {
   public readonly int y;
   public readonly long w;
   public Pair(int y,long w){this.y=y;this.w=w;}
 }
 static long Ceil(long a,long b){return (a+b-1)/b;}
 static int Gcd(int a,int b){while(b!=0){int d=a%b;a=b;b=d;}return a;}
 static int ByRatio(Pair a,Pair b){return (b.w*a.y).CompareTo(a.w*b.y);}
 public One180(int period) {
   q=period;n=q/2;unitPrice=Ceil(M,3*q);
   int[] a=new int[n];int k=0;
   for(int x=1;x<=n;x++)if(Gcd(x,q)==1)a[k++]=x;
   Array.Resize(ref a,k);order=a;
   path=new int[n+1];score=new long[n+1];weight=new long[n+1];
   gate=new int[n+1];gate2=new int[n+1];
   label=new ushort[n+1][];bySize=new Pair[n+1][];byRatio=new Pair[n+1][];
   long baseQ=3L*q*q;
   foreach(int r in order)weight[r]=Ceil(baseQ*M,r*(baseQ-5L*r*r));
   var tmp=new List<Pair>();
   foreach(int x in order){
      var table=new ushort[n+1];label[x]=table;
      tmp.Clear();
      foreach(int r in order){
         if(r==1)continue;
         int y=x*r%q;if(y>n)y=q-y;
         table[y]=(ushort)r;
         long gain=weight[r]-unitPrice*y;
         if(y<x&&gain>0)tmp.Add(new Pair(y,weight[r]));
      }
      tmp.Sort((u,v)=>u.y-v.y);
      bySize[x]=tmp.ToArray();
      tmp.Sort(ByRatio);byRatio[x]=tmp.ToArray();
      gate[x]=Minimum(x,M/100);gate2[x]=Minimum(x,M/6);
   }
 }
 // Cost needed from all still-available values below x, with no separate cutoff.
 int Minimum(int x,long supplied){
   if(supplied>=M)return 0;
   long rest=M-supplied;int used=0;
   foreach(var p in byRatio[x]){
     if(rest<=p.w)return used+(int)Ceil(rest*p.y,p.w);
     used+=p.y;rest-=p.w;
     if(used>=q)return q;
   }
   return used+(int)Ceil(rest,unitPrice);
 }
 // If an old row is deficient, find the least possible next maximum by a dual price.
 int Lower(int x,long deficit,int available,int top) {
   if(deficit<=unitPrice*available)return 1;
   if(available<=0)return n+1;
   long a=Math.Max(unitPrice,deficit*3/(5L*available));
   long b=Math.Max(unitPrice,deficit/(4L*available));
   long u=deficit-a*available,v=deficit-b*available;
   foreach(var p in bySize[x]){
      terms++;
      if(p.y>top)return n+1;
      u-=Math.Max(0L,p.w-p.y*a);
      v-=Math.Max(0L,p.w-p.y*b);
      if(u<=0&&v<=0)return p.y;
   }
   return n+1;
 }
 void Visit(int size,int stop,int left) {
   nodes++;depth=Math.Max(depth,size);
   int top=stop<0?0:Math.Min(left,order[stop]),low=1;
   bool done=true;
   for(int j=0;j<size;j++)if(score[j]<M){
      done=false;
      low=Math.Max(low,Lower(path[j],M-score[j],left,top));
      if(low>top)return;
   }
   if(done&&size>=3){var h=new int[size];for(int j=0;j<size;j++)h[j]=path[size-j-1];hits.Add(h);}
   for(int i=stop;i>=0;i--){
      int x=order[i];if(x>top)continue;
      if(x<low)return;
      int room=left-x;
      choices++;
      var t=label[x];long extra=0;
      for(int j=0;j<size;j++)extra+=weight[t[path[j]]];
      if(extra<=M/100&&gate[x]>room)continue;
      if(extra<=M/6&&gate2[x]>room)continue;
      if(Minimum(x,extra)>room)continue;
      for(int j=0;j<size;j++)score[j]+=weight[label[path[j]][x]];
      path[size]=x;score[size]=extra;
      Visit(size+1,i-1,room);
      for(int j=0;j<size;j++)score[j]-=weight[label[path[j]][x]];
   }
 }
 public static string Run(int q){
   if(q<7||q>8192)throw new Exception();
   var t=new One180(q);t.Visit(0,t.order.Length-1,q);
   return JsonSerializer.Serialize(new {q,count=t.order.Length,t.nodes,t.choices,t.terms,t.depth,t.hits});
 }
 public static string[] Range(int start,int end,int workers){
    return Batch(start,end,workers,false);
 }
 public static string[] Complement(int start,int end,int workers){
    return Batch(start,end,workers,true);
 }
 static string[] Batch(int start,int end,int workers,bool complement){
    var ans=new string[end-start+1];
    System.Threading.Tasks.Parallel.For(start,end+1,new System.Threading.Tasks.ParallelOptions{MaxDegreeOfParallelism=workers},q=>{
       ans[q-start]=Run(q);
    });
    return Array.FindAll(ans,v=>v!=null);
 }
}


"""
driver = """$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition @'
""" + source + """'@ -CompilerOptions '/optimize+ /checked+'
for($start=7;$start -le 8192;$start+=128) {
    [One180]::Range($start,[Math]::Min(8192,$start+127),2)
}
"""
ps = shutil.which("pwsh")
if not ps:
    raise RuntimeError("PowerShell 7 (pwsh) must be on PATH.")
with tempfile.TemporaryDirectory() as work:
    script = pathlib.Path(work).resolve()/"inclusive.ps1"
    script.write_text(driver, encoding="utf8")
    env = dict(os.environ, TEMP=work, TMP=work, TMPDIR=work, POWERSHELL_TELEMETRY_OPTOUT="1")
    out = subprocess.check_output([ps, "-NoProfile", "-NonInteractive", "-NoLogo", "-File", str(script)],
        cwd=work, env=env, stdin=subprocess.DEVNULL)
rows = [json.loads(x) for x in out.decode("utf-8-sig").splitlines() if x.strip()]
assert [x["q"] for x in rows] == list(range(7,8193))
phi = list(range(8193))
for p in range(2,8193):
    if phi[p] == p:
        for m in range(p,8193,p):
            phi[m] -= phi[m]//p
for row in rows:
    q = row["q"]
    assert row["count"]*2 == phi[q] and row["nodes"] > 0
    for a in row["hits"]:
        assert sorted(set(a)) == a and len(a)>=3 and sum(a)<=q
        assert all(0<x<q/2 and gcd(x,q)==1 for x in a)
summary = dict(moduli=len(rows), nodes=sum(x["nodes"] for x in rows),
    choices=sum(x["choices"] for x in rows),
    digest=hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
    hits=[[x["q"],a] for x in rows for a in x["hits"]])
print(json.dumps(summary,separators=(",",":")))
