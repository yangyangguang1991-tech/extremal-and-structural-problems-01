function testOD(p,q,N,limit=2e6){
 let mask=(1n<<BigInt(N+1))-2n,init=k=>[1n,...Array(k).fill(0n)],n=0
 function put(v,g){
   let s=BigInt(g.toString(2).length-1)
   for(let i=v.length-1;i>0;i--)v[i]|=v[i-1]<<s&mask
   return v
 }
 function dfs(A,B){
   if(++n>limit)throw Error('timeout')
   for(;;){
     if(A[p]&(A[1]|B[q])||B[q]&B[1])return false
     let free=mask&~(A[1]|B[1])
     if(!free)return A[1].toString(2).split('').reverse().join('')
     let f=(A[p]|B[q])&free,z=f||free,h=z&-z
     if(!f)return dfs(put(A.slice(),h),B.slice())||dfs(A,put(B,h))
     put(h&A[p]?B:A,h)
   }
 }
 return {p,q,N,res:dfs(init(p),init(q)),n}
}
function D(p,q,b){
  return q*p*(p+1)/2+q*(q-1)/2+(p-1)*b*(q-1-p/2-b)
}
function OFF(p,q){
  const best=(p,q)=>D(p,q,Math.max(0,Math.round((q-1-p/2)/2)))
  return Math.max(best(p,q),best(q,p))
}

function lower(u,v){
 let ans=[0]
 for(let [p,q] of [[u,v],[v,u]])for(let b=0;b<q;b++){
   let L=p*(p+1)/2+p*b,d=D(p,q,b)
   let t=p*(L-1)-p*(p-1)/2<d?(p-1)*(b+p/2):0
   if(d+t>ans[0])ans=[d+t,p,q,b,t]
 }
 return ans
}
const data=[[4,3,33,39,187],[5,3,48,49,371],[5,4,66,76,655],[6,3,66,66,601],[6,4,90,93,1273],[6,5,115,130,1745],[7,3,87,87,925],[7,4,118,118,1929],[7,5,150,156,3465],[7,6,186,204,6193],[8,3,111,111,1345],[8,4,150,150,2793],[8,5,190,190,5905],[8,6,231,241,11671],[8,7,280,303,23243],[9,3,138,138,1895],[9,4,186,186,4265],[9,5,235,235,9017],[9,6,285,285,20785],[9,7,340,351,43537],[9,8,400,430,88127],[10,3,168,168,2813],[10,4,226,226,6337],[10,5,285,285,14163],[10,6,345,345,33775],[10,7,406,409,77579],[10,8,477,496,163107],[10,9,549,587,337171],[11,3,201,201,4143],[11,4,270,270,9285],[11,5,340,340,22047],[11,6,411,411,54195],[11,7,483,483,129459],[11,8,561,563,294067],[11,9,645,670,625233],[12,3,237,237,5921],[12,4,318,318,13511],[12,5,400,400,33649],[12,6,483,483,85269],[12,7,567,567,210985],[12,8,652,652,502251],[13,3,276,276,8337],[13,4,370,370,19495],[13,5,465,465,50467],[13,6,561,561,131849],[13,7,658,658,337615],[14,3,318,318,11681],[14,4,426,426,27731],[14,5,535,535,74207],[14,6,645,645,200125],[14,7,756,756,529371]]
for(let [p,q,N,W,nodes] of data){
  if(OFF(p,q)!==N || lower(p,q)[0]!==W)throw Error("formula")
  const x=testOD(p,q,W,700000)
  if(x.res||x.n!==nodes)throw Error("verification")
}
console.log(data.length+" checks passed")
