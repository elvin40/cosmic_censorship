// x is log affine time from the beginning of a pulse of width N.
// w=r/s, b'=sin^2(pi*x/N)/N on [0,N]. Continue to x=N+1.
function sample(N,stepsPerUnit){
 const dt=1/stepsPerUnit;
 let w=1,v=0,b=0;
 function rhs(t,p,q){
   const z=(t>=0&&t<N)? Math.sin(Math.PI*t/N)**2/N:0;
   return [q,-q-z*z*p,z];
 }
 for(let j=0;j<(N+1)*stepsPerUnit;j++){
   const t=j*dt;
   const stage=(c,u)=>rhs(t+c*dt,w+c*dt*u[0],v+c*dt*u[1]);
   const a=rhs(t,w,v),d=stage(.5,a),e=stage(.5,d),f=stage(1,e);
   const delta=i=>dt*(a[i]+2*d[i]+2*e[i]+f[i])/6;
   w+=delta(0);v+=delta(1);b+=delta(2);
 }
 return [N,stepsPerUnit,1-w*w,N*(1-w*w),w*Math.exp(b),w*Math.exp(-b)].join(",");
}
// For N of [4,16,64,256,1024] and stepsPerUnit of [32,64] save each returned row.
