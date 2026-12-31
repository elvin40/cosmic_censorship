// V8. Emit a row immediately after each angular cap.
function rankTrial(width){
 const rows=[];
 const add=(a,b)=>a.map((x,i)=>x+b[i]);
 const dot=(a,b)=>a.reduce((s,t,i)=>s+t*b[i],0);
 const times=(a,t)=>a.map(x=>x*t);
 const unit=a=>times(a,1/Math.sqrt(dot(a,a)));
 const cross=([x,y,z],[u,v,w])=>[y*w-z*v,z*u-x*w,x*v-y*u];
 function tensor(a,b,c,d){return [0,1,2].map(i=>add(times(b,a[i]),times(d,c[i])))}
 const five=t=>[t[0][0],t[1][1],t[0][1],t[0][2],t[1][2]];
 for(let i=0;i<48;i++){
   let r=width*Math.sqrt((i+.5)/48),t=2.399963229728653*i;
   const m=unit([r*Math.cos(t),r*Math.sin(t),1]);
   const u=unit(cross(m,[1,0,0])),v=cross(m,u);
   const plus=five(tensor(u,u,v,times(v,-1))),a=five(tensor(u,v,v,u));
   for (const w of [plus.concat(a), a.concat(times(plus,-1))]) {
     rows.push(w.concat(Array(30).fill(0)),Array(10).fill(0).concat(m.flatMap(q=>times(w,q))));
   }
 }
 let sizes=[];
 for(let i=0;i<34;i++){
    const scores=rows.map(x=>dot(x,x)),j=scores.indexOf(Math.max(...scores));
    const n=Math.sqrt(scores[j]); sizes.push(n); if(n<1e-15)break;
    const u=unit(rows[j]);
    for(let l=0;l<rows.length;l++)for(let pass=0;pass<2;pass++)rows[l]=add(rows[l],times(u,-dot(u,rows[l])));
 }
 return [width,sizes.filter(s=>s>1e-11).length,sizes.at(-1)].join(",");
}
for(const w of [1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625])await save(rankTrial(w));
