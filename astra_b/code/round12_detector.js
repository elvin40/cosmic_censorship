// Round 12. Compute exact moments through degree three of uniformly filled disks.
// Evaluate round12Detector() in plain JavaScript.
function round12Detector() {
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),mul=(a,c)=>a.map(v=>v*c),sum=(a,b)=>a.map((v,i)=>v+b[i]);
 const norm=a=>Math.hypot(...a), unit=a=>mul(a,1/norm(a));
 const cross=(a,b)=>a.map((_,i)=>a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]);
 const out=['directions,angles,successes,min_height_margin,min_transverse'];
 for(const count of [100,1000]){
   let hits=0, mh=Infinity,mt=Infinity;
   for(let n=-3;n<count;n++){
     const z=(2*n+1)/count-1,t=n*2.399963229728653;
     const u=n<0?[0,1,2].map(j=>+(j===n+3)):[Math.sqrt(1-z*z)*Math.cos(t),Math.sqrt(1-z*z)*Math.sin(t),z];
     const p=unit(cross(u,Math.abs(u[0])<.8?[1,0,0]:[0,1,0])),q=cross(u,p);
     let best=0,bt=0;
     for(let j=0;j<32;j++){
       let v=j*Math.PI/16;
       const x=sum(mul(p,.21*Math.cos(v)),mul(q,.21*Math.sin(v))),r=.031,area=Math.PI*r*r;
       const cov=(i,k)=>r*r/4*((i===k?1:0)-u[i]*u[k]);
       const B=u.map((v,i)=>v*[1,2,-3][i]), b=[0,0,0];
       let D=-dot(x,B),d=0;
       for(let i=0;i<3;i++)for(let l=0;l<3;l++)if(l!==i){
         const k=3-i-l, y=x[k]*x[k]+cov(k,k);
         b[i]+=y*u[l];d-=(x[i]*y+2*x[k]*cov(i,k))*u[l];
       }
       const height=a=>area*((1-a**3)*D+(1-a**5)*d);
       if(height(.9)*height(1.1)>=0)continue;
       const margin=Math.min(Math.abs(height(.9)),Math.abs(height(1.1)));
       let transverse=Infinity;
       for(let i=0;i<=10;i++){
         const a=.9+.02*i;
         let w=sum(mul(B,1+a*a),mul(b,1+a**4));
         transverse=Math.min(transverse,area*norm(cross(w,u)));
       }
       if(transverse>0&&margin>best){best=margin;bt=transverse}
     }
     if(best>0)hits++;
     mh=Math.min(mh,best);mt=Math.min(mt,bt);
   }
   out.push([count+3,32,hits,mh,mt].join(','));
 }
 return out.join('\n');
}
