'use strict';
// Combinatorial lower bound for an indecomposable four-polytope
// with a triangle and all facets decomposable. Only small integer masks.
const assert=require('node:assert/strict');
const w=Array.from({length:4096},(_,i)=>i.toString(2).split('1').length-1);
const prism=[7,56,27,45,54];
function forced(P){
 let E=[];
 for(let x of P)for(let y of P)if(x<y&&w[x&y]===2)E.push(x&y);
 let L=P.map(x=>E.filter(e=>(x&e)==e));
 for(let F of L)if(F.length==3){
   let known=new Set(F),n=-1;
   while(n<known.size){
     n=known.size;
     for(let face of L){
       let a=face.filter(e=>!known.has(e));
       if(a.length==1||(a.length==2&&(a[0]&a[1])))for(let e of a)known.add(e)
     }
   }
   if(known.size===E.length)return true
 }
 return false
}

// Enumerate possible seven-vertex facets with at least three nontriangles.
// A permutation of unused labels preserving each earlier polygon allows permutations
// independently within each block of equal membership.
function templates(){
 const digits=[1,2,4,8,16,32,64];
 let R=[],known=new Set();
 function full(A){
   let E=[];
   for(let x of A)for(let y of A)if(x<y&&w[x&y]==2)E.push(x&y);
   if(new Set(E).size!==E.length||E.length!==A.length+5)return;
   if(digits.some(b=>E.filter(e=>b&e).length<3))return;
   for(let p of A)for(let b of digits)if(p&b&&E.filter(e=>(e&p)==e&&(e&b)).length!=2)return;
   if(known.has(A.slice().sort((a,b)=>a-b).join(',')))return;
   R.push(A.slice());
   function save(d,rest){
     if(!rest.length){
       known.add(A.map(x=>d.reduce((s,b,j)=>s+((x&b)?1<<j:0),0)).sort((a,b)=>a-b).join(','));
       return
     }
     for(let b of rest)save([...d,b],rest.filter(y=>b!==y))
   }
   save([],digits)
 }
 function grow(sizes,A,blocks){
   if(A.length===sizes.length){full(A);return}
   let k=sizes[A.length];
   loop:for(let x=1;x<128;x++){
     if(w[x]!==k||!blocks.every(b=>!(b&x)||!(b&~x)||((b&~x)&-(b&~x))>(b&x)))continue;
     for(let y of A){
       if(w[x&y]>2)continue loop;
       if(w[x&y]==2&&A.some(z=>z!=y&&w[x&y&z]==2))continue loop;
     }
     grow(sizes,[...A,x],blocks.flatMap(b=>[b&x,b&~x]).filter(Boolean))
   }
 }
 for(let p=6;p<=7;p++){
   for(let f=0;f<=7;f++){
     let t=2*p-10+f,q=p-f-t;
     if(q<0||q+f<3)continue;
     grow([...Array(t).fill(3),...Array(q).fill(4),...Array(f).fill(5)],[],[127]);
   }
 }
 return R
}

function equivalent(m,r){
 if(r.length!==m.length)return false;
 
 let perm=[];
 const visit=(j,a,b)=>{
   if(j===m.length)return true;
   for(let i=0;i<r.length;i++){
     if(perm.includes(i))continue;
     if(a.some((v,k)=>w[v&m[j]]!==w[b[k]&r[i]]))continue;
     perm.push(i)
     if(visit(j+1,a.flatMap(x=>[x&m[j],x&~m[j]]).filter(Boolean),b.flatMap(x=>[x&r[i],x&~r[i]]).filter(Boolean)))return true;
     perm.pop()
   }
   return false
 }
 return visit(0,[4095],[4095])
}
const ref=[[63,455,504,219,365,1590,2950,3730,3876,3504],[63,455,504,219,1581,1590,2885,2950,3657,3730,3432,3504]];
function boundary(A){
 const P=A.flatMap(x=>A.filter(y=>x<y&&w[x&y]>=3).map(y=>x&y));
 const E=new Set(P.flatMap(x=>P.filter(y=>x<y&&w[x&y]==2).map(y=>x&y)));
 return {P,E}
}
function cut(A){
 const {P,E}=boundary(A);
 for(let t=1;t<4096;t++)if(w[t]==4&&P.filter(p=>w[p]==3&&(p&t)==p).length==4){
    const rem=4095^t;
    let y=rem&-rem;
    for(let last=0;last!==y;){
       last=y;
       for(let e of E)if((rem&e)==e&&(e&y))y|=e;
    }
    if(y==rem)return true;
 }
 return false
}
// Verify the grid in both reference tables. Rows are 0129,345a,678b.
for(const [k,r] of ref.entries()){
 const {P,E}=boundary(r);
 const at=(i,j)=>1<<(j==3?9+i:3*i+j);
 for(let i=0;i<3;i++){
    for(let j=0;j<3;j++)if(i<j){
       const B=Array.from({length:4},(_,a)=>at(i,a)|at(j,a));
       assert(B.every(b=>E.has(b)));
       for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
          if(a==0&&b==3&&k==0)continue;
          assert(P.includes(B[a]|B[b]));
       }
       for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(a!=b)assert(!E.has(at(i,a)|at(j,b)));
    }
 }
 for(let a of [0,1])assert(P.includes(at(0,a)|at(1,a)|at(2,a)));
}
function enumerate(V,h,faces){
const H=(1<<h)-1,O=(1<<(V-h))-1,U=(1<<V)-1,single=Array.from({length:V},(_,i)=>1<<i);

const edges=Array.from({length:H+1},(_,i)=>i).filter(v=>w[v]==2&&faces.some(x=>faces.some(y=>x!=y&&(x&y)==v)));
assert.equal(edges.length,faces.length+h-2);
// For any boundary face, trace each remaining facet on H.
const opts=x=>Array.from({length:O+1},(_,i)=>x|(i<<h)).filter(m=>w[m]>=h&&w[m]<=V-2);
const candidates=faces.map(opts);
const more=edges.concat(single.slice(0,h),[0]).flatMap(opts);
const chosen=[H];
const counters=Array(faces.length+1).fill(0);
let tested=0,missing=0,dependent=0,separated=0,g0=0,g1=0;
let survivors=0;
// Impose that facets meet in vertices, edges or polygons. The intersection
// of any three contains at most two vertices. A prism has two disjoint
// triangles and three quadrilaterals.

function possible(x){
 const n=w[x];let t=0,q=0,tri=0;
 for(let i=0;i<chosen.length;i++){
   const a=chosen[i],p=x&a;
   if(w[p]>Math.min(w[a],n)-2)return false;
   if(n==6&&w[p]==3){if(p&tri||++t>2)return false;tri|=p}
   if(n==6&&w[p]==4&&++q>3)return false;
   let nt=+(w[p]==3),nq=+(w[p]==4);
   for(let j=0;j<chosen.length;j++)if(j!==i){
     const b=a&chosen[j];
     if(j<i&&w[b&x]>2)return false;
     if(w[a]==6){
       if(w[b]==3){if(w[p]==3&&(p&b))return false; nt++}
       if(w[b]==4)nq++;
     }
   }
   if(w[a]==6&&(nt>2||nq>3))return false;
 }
 return true
}
function check(){
 if(chosen.length<7)return;
 tested++;
 const inc=chosen.reduce((k,t)=>k+w[t],0);
 if(inc<4*V+chosen.length-5)return;
 for(const b of single){
    const F=chosen.filter(x=>x&b);
    if(F.length<4||F.reduce((x,y)=>x&y)!=b)return;
 }
 for(const a of chosen){
   const P=chosen.map(b=>b&a).filter(x=>x!=a&&w[x]>=3);
   if(P.reduce((x,y)=>x+w[y],0)!=2*(P.length+w[a]-2))return;
   if(w[a]==6&&(P.length!=5||P.filter(x=>w[x]==3).length!=2))return;
   let E=[];
   for(let i=0;i<P.length;i++)for(let j=0;j<i;j++)if(w[P[i]&P[j]]==2)E.push(P[i]&P[j]);
   if(new Set(E).size!==E.length||E.length!=P.length+w[a]-2)return;
   for(const p of P)for(let b of single)if(p&b){
      if(E.filter(e=>(e&p)==e&&(e&b)).length!=2)return;
   }
   if(chosen.some(x=>w[x&a]==2&&!E.includes(x&a)))return;
   if(forced(P))return;
 }
 survivors++;

 // A vertex on five facets with four common facets has a unique
 // support constraint on those four. Minimize no ranks numerically.
 const lm=single.map(b=>chosen.reduce((v,f,j)=>v+((b&f)?1<<j:0),0));
 const cnt=x=>x.toString(2).split('1').length-1;
 const used=new Set();let cap=0,join=0;
 for(let b of lm)if(cnt(b)>4){
    let p=lm.find(g=>g!=b&&cnt(g&b)==4);
    if(cnt(b)==5&&p){
       used.add(b&p);
       join|=b&p
    }else{
       join|=b;
       cap+=cnt(b)-4;
    }
 }
 if(join!=(1<<chosen.length)-1){missing++;return}
 if(cap+used.size<chosen.length-5){dependent++;return}
 assert.equal(V,12);
 if(cut(chosen)){separated++;return}
 if(equivalent(chosen,ref[0]))g0++;
 else if(equivalent(chosen,ref[1]))g1++;
 else throw Error('unclassified '+chosen.join(','));
}
function extra(list){
 if(chosen.length>29)throw Error("overflow");
 if(!list.length&&chosen.length<7)return;
 check();
 for(let i=0;i<list.length;i++){
   chosen.push(list[i]);
   extra(list.slice(i+1).filter(possible));
   chosen.pop();
 }
}
function visit(k,blocks){
 counters[k]++;
 if(k===faces.length){extra(more.filter(possible));return}
 for(const x of candidates[k]){
   const y=x>>h;
   // In each as-yet indistinguishable block choose an initial segment.
   if(!blocks.every(b=>!(b&y)||!(b&~y)||((b&~y)&-(b&~y))>(b&y)))continue;
   if(!possible(x))continue;
   chosen.push(x);
   visit(k+1,blocks.flatMap(b=>[b&y,b&~y]).filter(Boolean));
   chosen.pop();
 }
}
visit(0,[O]);

return [tested,survivors,missing,dependent,separated,g0,g1]
}
const all=templates(),types=all.filter(x=>!forced(x));
assert.equal(all.length,7);
assert.equal(types.length,3);
console.log("Seven vertices: templates",all.length,"retained",types.length);
for(let v=9;v<=12;v++){
 let sums=Array(7).fill(0);
 for(let h=6;h<=7&&2*h<=v+3;h++){
   for(const T of h===6?[prism]:types){
      const r=enumerate(v,h,T);
      sums=sums.map((x,i)=>x+r[i]);
      console.log(v,T.join('.'),r.join(' '));
   }
 }
 console.log("Total",v,sums.join(' '));
 assert.deepEqual(sums,[[0,0,0,0,0,0,0],[0,0,0,0,0,0,0],[126,21,21,0,0,0,0],[38531,348,165,3,144,18,18]][v-9]);
 assert.equal(sums[1],sums.slice(2).reduce((x,y)=>x+y));
}
