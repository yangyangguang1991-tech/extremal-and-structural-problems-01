// Exact rational arithmetic for the finite estimates in Section 4.
function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b)}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return [a/g,b/g]}
function add([a,b],[c,d]){return Q(a*d+b*c,b*d)}
function mul(...args){return args.reduce(([a,b],[c,d])=>Q(a*c,b*d),Q(1))}
function pow([a,b],n){return Q(a**BigInt(n),b**BigInt(n))}
function less([a,b],[c,d]){return a*d<c*b}
function ck(v){if(!v)throw Error("rational inequality failed")}
const a=Q(2,3),T=[Q(2),Q(3,2),Q(5,4),Q(1),Q(1),Q(1),Q(1,2)]
for(let m=2;m<=8;m++){
 let n=m+1,t=T[m-2]
 ck(less(pow(mul(a,add(mul(Q(m-1),t),Q(n)),Q(1,m)),m),Q(n)))
 let r=pow(mul(a,add(Q(n),mul(Q(-1),t)),Q(1,m)),m)
 let D=pow(a,m+1),K=Q(-1,3)
 for(let j=2;j<=m;j++){
  D=add(D,mul(Q(j,m),pow(a,j)))
  if(j>2)K=add(K,mul(add(Q(-1,3),Q(j,m)),pow(a,j-2)))
 }
 if(less(D,pow(a,2)))D=pow(a,2)
 let E=add(D,mul(add(Q(1),a),r))
 if(m===3||m===4){
  ck(!less(K,Q(0)))
  E=add(mul(pow(a,2),add(add(Q(1),K),Q(1,m-1))),add(r,mul(Q(m-1,4),pow(r,2))))
 }
 let [p,q]=E,c=(1000n*p+q-1n)/q
 ck(c===BigInt([926,903,870,953,831,732,691][m-2])&&c<1000n)
 console.log([m,p.toString()+"/"+q.toString(),Number(c)])
}
