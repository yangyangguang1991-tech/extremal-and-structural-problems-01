function powerFits(a,k,L){
  // Exact capped comparison, including powers much larger than the bound.
  let r=1
  for(let s=0;s<k;s++){
    if(r>Math.floor(L/a))return false
    r*=a
  }
  return r<=L
}
const more=[[4,17,[[[1,1,1,6],[0,8,9,9],6]],"all"],[5,31,[[[5,3,23,21,23],[7,7,9,25,27],3],[[2,23,27,0,6],[1,12,24,26,26],8]],"all"],[5,41,[[[6,31,3,38,38],[5,9,9,23,29],7]],"all"],[5,61,[[[31,20,46,30,16],[1,12,22,53,55],4]],"all"],[7,29,[[[14,25,13,9,28,18,27],[2,3,5,12,16,17,21],3],[[20,6,11,6,4,8,28],[3,5,17,18,21,24,24],4],[[19,10,4,16,10,15,21],[8,11,12,12,14,14,24],6],[[16,4,23,18,7,5,4],[0,11,11,12,24,24,24],8]],"all"],[7,43,[[[28,0,39,23,41,1,39],[17,18,18,18,30,30,40],3],[[12,12,7,32,2,35,37],[1,21,21,26,31,39,41],4],[[15,35,30,40,30,39,23],[4,5,10,11,11,20,22],9],[[8,8,16,3,35,1,13],[22,24,30,31,32,32,42],10]],"all"],[7,71,[[[3,17,40,32,58,33,45],[6,22,27,60,60,60,64],7]],"all"],[7,113,[[[27,40,29,2,43,82,61],[3,45,48,53,58,87,103],10]],"all"],[7,127,[[[13,101,48,99,78,69,28],[0,22,42,59,86,109,118],10]],"all"],[8,29,[[[10,27,7,18,18,14,2,22],[0,1,6,9,11,17,17,28],1],[[25,17,8,9,17,8,24,13],[4,7,10,10,20,21,21,28],2]],"all"],[7,13,[[[1,1,2,2,4,4,9],[0,0,5,10,10,12,12],9]],"all"],[7,17,[[[1,1,1,2,9,10,13],[0,3,4,11,12,12,12],6]],"all"]]
function prime(p){for(let j=2;j*j<=p;j++)if(!(p%j))return false;return true}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function pow(a,n,p){let r=1;for(let i=0;i<n;i++)r=r*a%p;return r}
function powers(n,p){
 let S=new Set(Array.from({length:p},(_,i)=>pow(i,n,p))),H=new Set([...S,...[...S].map(x=>(p-x)%p)]),A=new Set()
 if((p-1)%n===0) for(let a of S)for(let b of S)A.add((p+a-b)%p)
 return {S,H,A}
}

function pairs(p){
 let {A,H}=powers(8,p)
 if(A.size===p)return
 let Q=[...powers(4,p).S],U=Array.from({length:p},()=>[])
 for(let a of Q)for(let b of Q)if(b>=a){
  let s=(a+b)%p,v=a*b%p
  for(let w of U[s])if(!A.has((v-w+p)%p)){
   for(let c of H)A.add((((v-w)*c)%p+p)%p)
   if(A.size===p)return
  }
  U[s].push(v)
 }
 return Array.from({length:p-1},(_,j)=>j+1).filter(t=>!A.has(t))
}

function pol(X,p){
 let f=[1]
 for(let v of X){let a=[0,...f];for(let i=0;i<f.length;i++)a[i]=(a[i]+p*p-v*f[i])%p;f=a}
 return f
}
function check(n,p){
 let T=new Set([0]),{A,H}=powers(n,p)
 function add(d){
  if(!T.has(d))for(let u of H)T.add(d*u%p)
 }
 if(p<=17){
  let M=new Map()
  function visit(X){
   if(T.size===p)return
   if(X.length===n){
    let f=pol(X,p),k=f.slice(1,-1).join(','),L=M.get(k)||[]
    for(let c of L)add((f[0]-c+p)%p)
    L.push(f[0]);M.set(k,L);return
   }
   for(let x=X.at(-1)||0;x<p;x++)visit([...X,x])
  }
  visit([])
  if(T.size!==p)show([n,p,[...T].sort((a,b)=>a-b)])
  return
 }
 if(H.size===p||A.size===p)return
 if(n===8&&(p-1)%4===0&&!pairs(p))return
 for(let v of A)T.add(v)
 for(let [m,q,list] of more)if(m===n&&q===p)for(let [X,Y,d] of list){
  if(X.length!==n||Y.length!==n)throw 'degree'
  let f=pol(X,p),g=pol(Y,p)
  if(f.slice(1).join()!=g.slice(1).join()||(f[0]+p-g[0])%p!==d)throw 'pair'
  add(d)
 }
 if(T.size!==p)throw [n,p]
}
for(let n of [4,5,7,8]){
 const B=n===8?4096:(n*(n-1)+1)**2
 for(let p=n+1;p<=B;p++)if(prime(p))check(n,p)
}
function rows(n,C){
 let D=[]
 for(let d=1;d*d<=C;d++)if(C%d===0){D.push(d);if(d*d<C)D.push(C/d)}
 D.sort((x,y)=>x-y)
 let Y=[],ans=[],sieve=0,counts=Array(n+1).fill(0)
 function check(){
  sieve++
  let f=[1n]
  for(let a of Y)f=Array.from({length:f.length+1},(_,i)=>(f[i-1]||0n)-BigInt(a)*(f[i]||0n))
  f.shift()
  let X=[0]
  for(let d of D){
   let x=Y[0]+d
   if(Y.includes(x)||Y.filter(t=>t<x).length%2)continue
   while(f.length>1){
    if(f[0]%BigInt(x))break
    let g=f.slice()
    for(let i=g.length-2;i>=0;i--)g[i]+=BigInt(x)*g[i+1]
    if(g[0])break
    X.push(x);f=g.slice(1)
   }
   if(X.length===n){ans.push([X,[...Y]]);return}
  }
 }
 function rec(L,start,Z){
  let j=Y.length
  counts[j]++
  if(j===n){check();return}
  for(let i=start;i<D.length;i++){
   let a=D[i]
   if(n===j+1){if(a>L)break;if(a!==L)continue}
   if(!powerFits(a,n-j,L))break
   if(L%a)continue
   if(j!==0&&j%2===0&&a-Y[j-1]<2)continue
   let z=Z
   if(j===2){
    z=[]
    for(let d of D){
     let b=d+Y[0]
     if(b>=a)break
     if(b<=Y[1])continue
     let q=C/d
     if(q%(b-Y[1]))continue
     q/=b-Y[1]
     if(q%(a-b))continue
     q/=a-b
     if(powerFits(a-b,n-3,q))z.push([b,q])
    }
   }else if(j>2){
    z=[]
    for(let [b,q] of Z){
     if(q%(a-b))continue
     let u=q/(a-b)
     if(j===n-1?u===1:powerFits(a-b,n-j-1,u))z.push([b,u])
    }
   }
   if(!z.length)continue
   Y.push(a);rec(L/a,i,z);Y.pop()
  }
 }
 rec(C,0,[[]])
 return {C,ans,sieve,counts}
}
for(let [n,D,ms] of [[4,36,[1,4,5,6]],[5,5040,[1,2,5]],[7,3326400,[1]],[8,302702400,[2,4]]])
 for(let m of ms){
  let r=rows(n,D*m)
  show([n,m,r.sieve,r.ans])
 }

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
