function candidates(m){
 const out=[];
 for(let n=1;n<6*m;n++)if(n%3===0&&(n+1)%m===0)out.push(n);
 return out;
}
const rem=(a,m)=>((a%m)+m)%m;
function build(m,n,L,R,A,C,U,V){
 let initial=[],word=[],counts=Array(m).fill(0);
 for(let j=0;j<n;j++){
   const k=n-1-j,h=rem(k-j,3),f=[j-k,k,-j];
   word.push(rem(L*f[h]+R*f[(h+1)%3]+[-2*C,C+A,C-A][h]+(j===0?U:0)+(k===0?V:0),m));
 }
 initial=word.slice();
 while(word.length){
  for(let j=0;j<word.length;j++)counts[word[j]]++;
  for(let j=1;j<word.length;j++)word[j-1]=(word[j-1]+word[j])%m;
  word.pop();
 }
 return {initial,counts};
}
function ok(...arg){
 const {counts}=build(...arg);
 return counts.every(x=>x===counts[0]);
}
const residues={5:[],7:[]};
for(const p of [5,7])for(const n of candidates(p)){
 for(let l=0;l<p+2;l++){
   const L=l<p?l:(l===p?1:0),R=l<p?1:0;
   for(let a=0;a<p;a++)for(let c=0;c<p;c++)for(let u=0;u<p;u++)for(let v=0;v<p;v++){
     const t=[L,R,a,c,u,v];
     if(ok(p,n,...t)){
       if(!ok(p,n+6*p,...t)||!ok(p,n+12*p,...t))throw Error("one-off");
       residues[p].push([n,...t]);
       console.log(p,n,t.join(' '),build(p,n,...t).initial.join(''));
     }
   }
 }
}
function lift(p){
 const M=p*p,ans=[];
 let count=0;
 for(const [n0,L,R,A,C,U,V] of residues[p]){
  const n=candidates(M).find(n=>n%(6*p)===n0);
  for(let i=0;i<p;i++)for(let a=0;a<p;a++)for(let c=0;c<p;c++)for(let u=0;u<p;u++){
   const l=L+(p===5?p*i:0),r=R+(p===7?p*i:0);
   const b=A+p*a,d=C+p*c,x=U+p*u;
   const y=rem(-(1+2*(n%2))*r-4*(n%2)*d-x,M);
   if(y%p!==V)throw Error("wrong sum");
   count++;
   if(ok(M,n,l,r,b,d,x,y))ans.push([n,l,r,b,d,x,y]);
  }
 }
 return [M,count,ans];
}
function crt(){
 let count=0,ans=[];
 for(const [n5,...a]of residues[5])for(const [n7,...b]of residues[7]){
   if((n5+n7)%2)continue;
   const n=candidates(35).find(t=>t%30===n5&&t%42===n7);
   let v=a.map((x,i)=>(21*x+15*b[i])%35);
   count++;
   if(ok(35,n,...v))ans.push([n,...v]);
 }
 return [35,count,ans];
}
for(const [m,count,solutions] of [lift(5),lift(7),crt()]){
 if(solutions.length)throw Error("unexpected lift");
 console.log("modulus",m,"checked",count,"solutions",solutions.length);
}
if(residues[5].length!==4||residues[7].length!==3)throw Error("base count");