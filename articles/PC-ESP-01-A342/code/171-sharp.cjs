'use strict';
const assert=require('node:assert/strict');
const norm=(x,q)=>{let a=(x%q+q)%q;return a*2n>q?q-a:a};
function inv(x,q){let a=x,b=q,u=1n,v=0n;while(b){let t=a/b;[a,b]=[b,a-b*t];[u,v]=[v,u-v*t]}assert.equal(a,1n);return u}
const M=1n<<192n;
let H=0n;
for(let j=1n;j<=126n;j++){
 H+=(M+j-1n)/j;
 if(j===19n||j===25n)assert.ok(H<4n*M);
}
assert.ok(2n*H<11n*M);
assert.ok(5**3<4**2*2**3);  // 5/2 < rho^2
assert.ok(3**3<4*2**3);     // 3/2 < rho
assert.ok(8**3>4*5**3);     // rho < 8/5

assert.ok(37*127+80*9<44*127);
assert.ok((37*127+80*10)*21<(44*127)*24); // rho^7 = 16*rho > 24
assert.ok(11*23*2<10*21*3);
assert.ok(31*4096<165000);
assert.ok(31n**3n*4n**24n*4n**78n<7n**78n);
let tests=0,rows=0,entries=0;
for(let l=3;l<=50;l++){
  let q=(1n<<BigInt(2*l))+1n,U=[],B=[];
  for(let j=0;j<l;j++)U.push(1n<<BigInt(2*j));
  for(let j=0;j<2*l;j++)B.push(norm(3n<<BigInt(j),q));
  for(let h=0;h<3;h++){
    let A=U.concat(B);
    for(let j=0;j<h;j++)A.push(2n<<BigInt(2*j));
    assert.equal(A.length,new Set(A).size);
    assert.ok(A.some(x=>!A.includes(norm(2n*x,q))));
    tests++;
    for(let x of A){
       let z=inv(x,q),sum=0n;
       for(let y of A)if(y!==x){
          let r=norm(z*y,q);assert.ok(r>=2n);
          sum+=3n*r>q?3n*M/q:M/r;entries++;
       }
       assert.ok(sum>=M);rows++;
    }
  }
}
console.log(JSON.stringify({firstN:9,lastN:152,tests,rows,entries,precisionBits:192},null,2));
