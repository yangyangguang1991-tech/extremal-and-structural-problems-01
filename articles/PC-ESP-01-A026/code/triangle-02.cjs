const configs=[[0,'4553','311250'],[8,'4553','311250'],[3,'2342','045012042342'],[11,'0412','155442152445']];
function check(ok){if(!ok)throw Error('check failed')}
for(const [r,p,t] of configs){
 let a=[...(p+t.repeat(80))].map(Number)
 const rows=[a]
 for(let i=1;i<380;i++){a=a.slice(1).map((v,j)=>(v+a[j])%6);rows.push(a)}
 check(rows[16].every((v,j)=>v===rows[4][j]))
 const hist=[0,0,0,0,0,0]
 for(let i=4;i<16;i++)for(let j=4;j<16;j++)hist[rows[i][j]]++
 check(hist.every(v=>v===24))
 const H=[]
 for(let n=r||12;n<=360;n+=12){
  const h=Array(6).fill(0)
  for(let i=0;i<n;i++)for(let j=0;i+j<n;j++)h[rows[i][j]]++
  check(h.every(v=>12*v===n*(n+1)))
  if(n<43)H.push([n,h[0]])
 }
 console.log(r, rows[4].slice(0,16).join(''),hist,H)
}
