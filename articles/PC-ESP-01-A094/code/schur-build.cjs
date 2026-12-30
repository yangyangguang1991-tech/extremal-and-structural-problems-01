"use strict";
// Each row encodes a polynomial in descending order of degree.
// Keep vertices that lie in the target interval for every integer k >= 3.
// Keep an edge only when its addends differ at every such integer.
function graph() {
    const V=[], E=[], value=([a,b,c,d],x)=>((a*x+b)*x+c)*x+d;
    for(let a=0;a<=1;a++) for(let b=-3;b<=3;b++) for(let c=-3;c<=3;c++) for(let d=-3;d<=3;d++){
        const P=[a,b,c,d];
        if([3,4,5,6,7].every(k=>1<=value(P,k)&&value(P,k)<=k*k*k+3*k*k+2*k-2))
            V.push(P);
    }
    const inv=new Map(V.map((p,i)=>[p.join(),i]));
    for(let i=0;i<V.length;i++) if(V[i][0]===0) for(let j=0;j<V.length;j++) if(i!==j) {
        let P=V[i], Q=V[j], R=Q.map((v,a)=>v-P[a]+(P[a+1]||0));
        let id=inv.get(R.join());
        if(id!==undefined && [3,4,5,6].every(k=>value(P,k)!==value(Q,k)))E.push([i,j,id]);
    }
    return [V,E];
}
function solve(v,e,record) {
    const n=v.length, adj=Array.from({length:n},()=>[]),score=new Int32Array(n);
    for(let [a,b,c] of e) {
        adj[a].push(b,c);adj[b].push(a,c);adj[c].push(a,b);
    }
    let assigned=new Int32Array(n),nodes=0;

    const bits=[0,0,0,1,0,1,1,1];
    function search(d,choice,col,mask,depth) {
        nodes++;
        let front=0,tail=0;
        if(choice>=0) {
            d[choice]=col;
            assigned[tail++]=choice;
        }
        while(front<tail){
            let a=assigned[front++],c=d[a],u=adj[a];
            for(let l=0;l<u.length;l+=2) {
                let i=u[l], j=u[l+1];
                if(!(d[i]&d[j]&c))continue;
                if(d[i]===c && d[j]===c){record.push(-1);return false;}
                let h=d[i]===c?j:d[j]===c?i:-1;
                if(h>=0){
                    d[h]^=c;
                    if(!bits[d[h]])assigned[tail++]=h;
                }
            }
        }
        score.fill(0);
        for(let h=0;h<n;h++)if(!bits[d[h]]) {
            let y=d[h],u=adj[h];
            for(let j=0;j<u.length;j+=2){
                let a=u[j],b=u[j+1];
                if(d[a]&d[b]&y) {
                    score[a]+=d[b]===7?1:2;
                    score[b]+=d[a]===7?1:2;
                }
            }
        }
        let x=-1,best=-1;
        for(let h=0;h<n;h++)if(bits[d[h]]){
            const s=score[h]*(d[h]===7?2:8)*512+adj[h].length;
            if(s>best){x=h; best=s;}
        }
        if(x<0) {return true;}
        record.push(x);
        for(let c=1;c<=mask;c*=2) if(d[x]&c) {
            if(search(d.slice(),x,c,Math.min(4,Math.max(mask,c*2)),depth+1))return true;
        }
        return false;
    }
    let solution=search(new Uint8Array(n).fill(7),-1,0,1,0);
    return [n,e.length,nodes,solution];
}
const proof=[];
const [v,e]=graph();
const [vertices,edges,nodes,found]=solve(v,e,proof);
if(found||proof.length!==nodes)throw Error("constraint failure");
console.log(JSON.stringify({vertices,edges,nodes,proof}));
