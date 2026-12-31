// Fixed first velocity v=0. Velocity ball radius 0.4.
// Gaussian tangent experiment. Normalized plane wave response for q=k*h.
function row(q,N){
 let sum=0,den=0;
 for(let i=0;i<N;i++){
   const r=.4*(i+.5)/N, g=Math.sqrt(1+r*r);
   const weight=r*r*(2-g)/g;
   for(let j=0;j<N;j++){
     const u=g+(2-g)*(j+.5)/N, x=q*r*u/g;
     sum+=weight*(x?Math.sin(x)/x:1);
   }
   den+=N*weight;
 }
 return [q,N,sum/den].join(",");
}
// q in [0,0.25,1,4,16,64,256], N in [256,512,1024]
