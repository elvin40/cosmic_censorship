// Evaluate round12Jet() in plain JavaScript. The columns are integers.
function round12Jet(){
 const axis=i=>[0,1,2].map(j=>+(j===i)), add=(a,b,t=1)=>a.map((v,i)=>v+t*b[i]),
 outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y)), sq=a=>outer(a,a);
 const cols=[], lines=[];
 function push(n,t){cols.push(outer(n,t))}
 for(let i=0;i<3;++i){
   const e=axis(i),f=axis((i+1)%3),g=axis((i+2)%3);
   push(e,add(sq(f),sq(g),-1)); push(e,add(outer(f,g),outer(g,f)));
   for(const s of [-1,1]) push(add(e,f,s),add(sq(add(e,f,-s)),sq(g),-2));
 }
 function rank(cs){
   let rows=cs.map(c=>c.slice()), k=0;
   for(let j=0;j<rows[0].length;j++){
     let i=rows.findIndex((r,l)=>l>=k&&Math.abs(r[j])>1e-8);
     if(i<0)continue;
     [rows[k],rows[i]]=[rows[i],rows[k]];
     for(let l=k+1;l<rows.length;l++)rows[l]=add(rows[l],rows[k],-rows[l][j]/rows[k][j]);
     k++;
   }
   return k;
 }
 const div=c=>axis(0).map((_,i)=>c[i]+c[12+i]+c[24+i]);
 lines.push('check,value','gradient_rank,'+rank(cols),'max_abs_divergence,'+Math.max(...cols.flatMap(div).map(Math.abs)));
 const zero=[0,0,0,0,0], basis=i=>zero.map((x,j)=>+(i===j));
 // STF coordinates 11,22,12,13,23, electric then magnetic. Q=diag(1,2,-3).
 const pair=(a,b)=>a.concat(b), W=[1,2,-3];
 const jet=[pair([0,1,0,0,0],zero),pair([1,0,0,0,0],zero),pair(zero,[1,-1,0,0,0]),pair(zero,[0,-1,0,0,0])];
 for(const [i,j,k] of [[0,1,2],[0,2,3],[1,2,4]]){
    const c=basis(k).map(x=>x*(W[i]-W[j]));
    jet.push(pair(c,zero),pair(zero,c));
 }
 lines.push('weyl_orbit_and_derivatives_rank,'+rank(jet));
 return lines.join('\n');
}
