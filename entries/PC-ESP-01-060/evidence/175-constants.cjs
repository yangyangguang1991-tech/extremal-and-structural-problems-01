'use strict';
// Arithmetic at the endpoints of the inequalities in 175B and 175C.
// The analytic reductions to these constants are in the manuscripts.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
let checks = 0;
function verify(value, label) { assert.ok(value, label); checks++; }
const pow = n => 1n << BigInt(n);
const bits = x => x.toString(2).length;
// log(2)<7/10, e<11/4. At F>=512, E(ceil(F^3)) <= 4+40 log F.
// Here log F>=1 suffices for comparing the two affine functions.
verify(11*(10+4*7+120) < 40*(4+40), 'affine comparison at 1');
verify(11*12 < 4*40, 'slope');
verify(40+40*9*7 <= 2560, 'strict E/F<1/2 at F=512');
verify(100*(33+64+148) < 95*1024, 'coarse row for F>=512b');
verify(10*(4096+4*(512+80)) < 65536, 'wrapped contribution');
verify(11*(10+4*24*7) < 4*10*192, 'E(P) majorant');
verify(4n*192n*pow(16) <= 3n*pow(24), 'initial ordinary contribution');
verify(4*(192-3) < 3*256, 'number of batches at ell=1');
verify(4*192 === 3*256, 'number of batches, slope');
verify(10*3*4 < 2*64 && 10*5 < 64, 'two spacing constants');
verify(2*4**3>5**3 && 2*6**2<10**2, 'bounds for 2^(-1/3) and sqrt(2)');
verify(1024-(6+16+5*8+8)>600+14+6, 'uniform tail');
verify(1+2+2**15+512<=2**16 && 2*2**16-3>600+14+6, 'small levels and truncation');
verify(100>96 && 2*100+4>100+1 && 3<4, 'mixed prime case');
verify(1+1+9<=20, 'odd part of a cycle');
verify(4*16<=(16**2) && 2*8<=16, 'rational height comparison');
const coeff = 13+2*(1+1+65536)+3*(16+2)+1+512*33;
verify(2*coeff<300000, 'coefficient for all positive integer budgets');
const Qcoeff = 300000;
verify(2**25>=Qcoeff*(1+25), 'lower endpoint for the inverse bound');
const K=pow(16), h=K, R=pow(h), G=2n*R, D=(2n*h*K)**512n;
const C=K*(D+1n), M=20n*G*h*K*C, N=16n*G, m=16n*N*M;
const W=100n, J=2n*W+4n,L=3n*J+2n;
verify(m>=K && bits(m*m)<=Qcoeff,'unit budget threshold by exact exponent');
verify(3n**(W+1n)<pow(J) && 6n**J<=pow(L-2n),'terminal constraints');
const records = JSON.parse(fs.readFileSync(path.join(__dirname,'175-check.json'),'utf8'));
const count = records.stages.reduce((s,r)=>s+r.n,0);
const top = records.stages.reduce((s,r)=>BigInt(r.worst)>s?BigInt(r.worst):s,0n);
verify(count===11931 && 100n*top < 95n*BigInt(records.scale),'interval aggregate');
const small = JSON.parse(fs.readFileSync(path.join(__dirname,'175-small-check.json'),'utf8'));
verify(small.total===(4096-8)/2+1 && small.thirds===0, 'small moduli aggregate');
console.log(JSON.stringify({checks,boundCoefficient:Qcoeff,uniformUpperCoefficient:2*coeff,
  b1:{mBits:bits(m),mSquaredBits:bits(m*m),DExponent:bits(D)-1},
  intervals:count,maxTop:String(top),scale:records.scale,evenModuli:small.total},null,2));
