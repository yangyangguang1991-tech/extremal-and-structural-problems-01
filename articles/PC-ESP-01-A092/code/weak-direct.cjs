function prove(k,N){
  const bits=(1n<<BigInt(N+1))-2n
  const init=()=>[1n,...Array(k).fill(0n)]
  let nodes=0
  function dfs(A,B){
    nodes++
    for(;;){
      if((A[k]&A[1])||(B[k]&B[1])||(A[k]&B[k]))return
      const free=bits&~(A[1]|B[1])
      if(!free)throw Error("counterexample")
      const force=free&(A[k]|B[k])
      const z=force||free,x=z&(-z)
      const y=BigInt(x.toString(2).length-1)
      const add=C=>{
        for(let j=k;j>0;j--) C[j]|=(C[j-1]<<y)&bits
        return C
      }
      if(!force){
        dfs(add(A.slice()),B.slice())
        dfs(A,add(B))
        return
      }
      add(x&A[k]?B:A)
    }
  }
  // Verify the matching colouring of [1,N-1] as well.
  const red=init(),blue=init(),t=k*(k+1)/2,L=t+k
  for(let n=1;n<N;n++){
     let C=((n>=2&&n<L)||n>=N-t+1)?red:blue
     let x=BigInt(n)
     for(let j=k;j>0;j--) C[j]|=(C[j-1]<<x)&bits
  }
  if((red[k]&red[1])||(blue[k]&blue[1]))throw Error('invalid lower bound')
  const A=init()
  A[1]=2n
  dfs(A,init())
  console.log([k,N,nodes])
}
for(let [k,n] of [[8,365],[9,505],[10,676],[11,881],[12,1123]])prove(k,n)
