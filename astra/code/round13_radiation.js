// Evaluate diagnostic(n,N) in plain JavaScript. n=0 is the averaged model.
function diagnostic(n,N){
 function bump(u){
   let y=8*u-3,t=1-y*y;
   if(t<1e-5)return [0,0];
   const a=Math.exp(1-1/t);
   return [a,-16*y*a/(t*t)]
 }
 let dt=1.5/N, area=0;
 for(let j=0;j<N;j++)area+=dt*bump((j+.5)*dt)[0]**2;
 const scale=Math.sqrt(2/area);
 function solve(a){
  function rhs(t,r,v){
   let [f,g]=bump(t); f*=scale;g*=scale;
   let b=.07*Math.sin(4*t),bp=.28*Math.cos(4*t),zp=-.55*Math.sin(5*t);
   if(n){
     b+=a*f*Math.sin(n*t)/n;
     bp+=a*(f*Math.cos(n*t)+g*Math.sin(n*t)/n);
   }
   let P=bp*bp+.25*Math.exp(4*b)*zp**2+(n?0:a*a*f*f/2);
   return [v,-P*r]
  }
  let r=1,v=0,m=0;
  for(let j=0;j<=N;j++){
    const t=dt*j;
    if(j>=N/2&&j<=5*N/6)m+=dt*(j===N/2||j===5*N/6 ? .5:1)*r*Math.exp(.07*Math.sin(4*t));
    if(j===N)break;
    const stage=(c,p)=>rhs(t+c*dt,r+c*dt*p[0],v+c*dt*p[1]);
    let p=rhs(t,r,v),q=stage(.5,p),s=stage(.5,q),w=stage(1,s);
    r+=dt/6*(p[0]+2*q[0]+2*s[0]+w[0]);v+=dt/6*(p[1]+2*q[1]+2*s[1]+w[1])
  }
  return m;
 }
 const a=.01,b0=solve(0),l=solve(-a),h=solve(a);
 return [n,N,b0,(h-l)/(2*a),(h+l-2*b0)/(a*a),(b0-Math.min(h,l))/(b0*a*a)].join(',')
}
