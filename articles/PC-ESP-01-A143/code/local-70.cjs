const k=[0,0,0,2,2,4]
for(let n=6;n<=1000;n++){let j=Math.ceil(n/2);k[n]=j+k[j]}
const dp=[0,0,0]
for(let n=3;n<=1000;n++){
 let v=n===5?4:Infinity
 for(let j=1;j<n;j++)v=Math.min(v,Math.max(j+dp[j],n-j+dp[n-j]))
 if(v!==k[n])throw 'tree'
 dp[n]=v
}
for(let n=2;n<=1000;n++){
 let x=n,s=0,defect=false
 while(x>2){if(x===5)defect=true;x=Math.ceil(x/2);s+=x}
 if(s-Number(defect)!==k[n])throw 'closed form'
}
function roots(S,P){
 let a=P?[1,1,1,0]:[1,0,0,0]
 a[0]+=(S-a.reduce((s,v)=>s+v)+4)%4
 return a
}
function poly(A){
 let w=[1]
 for(let a of A)w=Array.from({length:w.length+1},(_,i)=>(w[i-1]||0)-a*(w[i]||0))
 return w
}
let pass=0
for(let w0 of [1,5])for(let w1 of [2,6])for(let w2 of [0,4]){
 let W=[w0,w1,w2,0],hit=false
 for(let b of [1,3])for(let P of [0,1])for(let Q of [0,1]){
  let x=roots((b+2)%4,P).map(a=>2*a),y=roots(b,Q).map(a=>1+2*a)
  let f=poly(x),g=poly(y)
  if(!W.every((v,i)=>(f[i]-g[i]-v)%8===0))continue
  for(let j=0;j<16;j++){
   let X=x.slice(),Y=y.slice()
   for(let [a,z] of [[X,j%4],[Y,j>>2]]){
    let c=a.findIndex(v=>(v-a[0])%4!==0)
    if(c<0)throw 'parity'
    a[0]+=8*(z&1)+4*(z>>1)
    a[c]-=4*(z>>1)
   }
   let A=poly(X),B=poly(Y)
   if(!W.every((v,i)=>(A[i]-B[i]-v)%8===0))throw 'lost precision'
   if(j&&W.every((v,i)=>(A[i]-B[i]-f[i]+g[i])%16===0))throw 'singular'
  }
  hit=true
 }
 if(!hit) throw 'base'
 pass++
}
show({pass,first:k.slice(1,26)})

function show(...a){
 process.stdout.write(JSON.stringify(a.length===1?a[0]:a,(k,v)=>typeof v==="bigint"?v.toString():v)+"\n")
}
