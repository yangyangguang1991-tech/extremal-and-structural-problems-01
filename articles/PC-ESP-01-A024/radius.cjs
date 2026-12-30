'use strict'
// All comparisons use integers, including the exponential and circle constants.
function check(condition){
 if(!condition)throw Error('directed bound failed')
}
function arc(x,n){
 let a=0n,b=1n
 for(let i=0n;i<BigInt(n);i++){
  let d=(2n*i+1n)*x**(2n*i+1n)
  a=d*a+(i%2n?-b:b);b*=d
 }
 return [a,b]
}
let [a,b]=arc(5n,10), [c,d]=arc(239n,3)
check((16n*a*d-4n*c*b)*100000n>314159n*b*d)
;[a,b]=arc(5n,11)
;[c,d]=arc(239n,4)
check((16n*a*d-4n*c*b)*100000n<314160n*b*d)
function lower(x,y,n,parity){
 let a=0n,b=1n
 for(let j=1n;j<=BigInt(n);j++){
   a=a*j*y+(Number(j%2n)===parity||parity===2?x**j:0n)
   b=b*j*y
 }
 return [a,b]
}
;[a,b]=lower(157n,100n,16,2)
check((a+b)*21n>100n*b)
;[a,b]=lower(314n,100n,16,2)
check(a>20n*b)
// e < 11/4 from the exponential series.
check(314n*20n*4n>11n*22n*100n)
// To bound the hyperbolic sine ratio use exp(pi)>21 above.
check(21n*9n*2n*100n>2n*10n*5n*315n)
check(22n*108n**2n<2n*(35n-22n)*100n**2n)
let num=4n*7n**6n*105n-4n**3n*7n**4n*35n+4n**5n*7n**2n*21n-4n**7n*15n
check(1000n*num>515n*7n**7n*105n)
check(2n*79n*515n*7n*125n>100n*1000n*32n*22n)
check(2n*(126n**2n-125n**2n)*32n>126n**2n)
check(40000n**2n*6n>9600n**2n*100n)
for(let [n,d,f,m]of [[9n,1600n,100n,3n],[8n,13000n,20n,1n],[37n,1300000n,10n,1n]]){
 check(n**f*10n**(80n*m)>d**f*40000n**m)
}
check(114n**11n>4n*100n**11n)
check(575n**2n*30n*800n*7n**2n>1000000n*22n**2n*801n)
check(1820n**2n*3n*800n*7n**2n>1000000n*22n**2n*801n)
// 4^(1/11) < 1.14, pi*1.14/160 < 0.0224, 2*pi/1300 < 0.00484.
check(22n*114n*10000n<224n*7n*160n*100n)
check(44n*100000n<484n*7n*1300n)
check(33n*10n**8n+80000n*(11500n+224n)*224n < 28n*80000n*10n**5n)
check(33n*10n**10n+8000n*(364000n+484n)*484n < 28n*8000n*10n**7n)
console.log('Curvature and radius inequalities passed.')

// Rational majorants for the envelope argument. Each row lists h, C, B, beta and k.
const trials=[
 [60,65,32474,465,3186,39],
 [65,70,31200,483,3064,37],
 [70,80,30065,516,2860,35],
 [80,100,28123,577,2537,32],
 [100,125,25154,645,2240,27],
 [125,150,22499,706,2017,23],
 [150,200,20538,815,1691,21],
 [200,250,17787,912,1459,17],
 [250,300,15909,999,1282,15],
 [300,400,14523,1153,1024,14],
 [400,500,12577,1289,837,12],
 [500,600,11250,1412,692,11],
 [600,700,10269,1525,573,10],
 [700,800,9508,1630,473,10],
 [800,900,8894,1729,387,9],
 [900,950,8385,1777,347,9],
 [950,963,8161,1789,337,9]
]
let prev=60n
for(let data of trials){
 let [l,u,C,B,J,k]=data.map(BigInt)
 check(l===prev&&u>l&&u<=963n&&k>=9n&&k<=39n&&C>0n&&C<10n**k)
 prev=u
 check(C*C*l*49n>=(12n*160n*29n)**2n*1000n)
 check(B*B*10n*160n>=33n*u*161n*1000n)
 // 3.3 (u/1000) /160 + 2 (B/1000) (J/10^5) + (J/10^5)^2 < .032.
 check(33n*u*6250n+200n*B*J+J*J<320000000n)
 // (22/7+u/1000)(C/10^k)^(l/1000) < (J/10^5)(1-u/1000)
 check(((22000n+7n*u)*100000n)**1000n*C**l < (7n*J*(1000n-u))**1000n*10n**(k*l))
 console.log("h",String(l),String(u),"power",String(k))
}
check(prev===963n)
check(512n*1000n*1000n<37n*10n**9n)
check(22n*2n*8000n*1000n<37n*10n**18n)
console.log("All envelope intervals passed.")
