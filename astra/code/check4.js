// Run with node code/check4.js, or evaluate check4 in plain JS. One JSON record per case.
function check4(job) {
 if (job.kind==="diamond") {
   const {h,b}=job, a=(1-b)*(1+b);
   // G=-T dT^2+T dx^2, T=1 to 1-h. Solve conserved momentum
   // b = integral_0^1 P/sqrt(P^2+1-h*t) dt. Composite Simpson.
   const avg=(f)=>{let y=f(0)+f(1),N=512;
     for(let i=1;i<N;i++)y+=(2+2*(i%2))*f(i/N);
     return y/(3*N)};
   let lo=0,hi=2/Math.sqrt(a);
   for(let i=0;i<68;i++){
     const P=(lo+hi)/2;
     if(avg(t=>P/Math.sqrt(P*P+1-h*t))<b)lo=P;else hi=P;
   }
   const P=(lo+hi)/2;
   const length=avg(t=>(1-h*t)/Math.sqrt(P*P+1-h*t));
   const moment=t=>(1-h*t)**2+(h*b*Math.min(t,1-t))**2/5;
   const volume=16*avg(x=>(x/2)**3*(moment(x/2)+moment(1-x/2)));
   const ratio=volume*a*a/length**4;
   return {...job,ratio,slope:(ratio-1)/h**2,pred:(7-b*b)/120};
 }
 if(job.kind==="kasner"){
   const {u,T}=job, p=[-u,1+u,u*(1+u)].map(x=>x/(1+u+u*u));
   const D=p.map(x=>x*(1-x));
   const [i,j,k]=[0,1,2].sort((a,b)=>D[a]-D[b]);
   const slope=Math.sqrt((D[j]-D[i])/(D[k]-D[j]));
   const x=-slope*T**(-p[i]),z=T**(-p[k]);
   const tide=Math.abs((z*z*D[i]+x*x*D[k])/(x*x+z*z)-D[j]);
   return {...job,p,tide};
 }
}
const jobs=[];
for(const b of [0,0.8,0.99,0.999999])for(const h of [.1,.03,.01])jobs.push({kind:"diamond",b,h});
for(const u of [1.01,2,5,20])for(const T of [1,.98,.8,.5])jobs.push({kind:"kasner",u,T});
if(typeof process!=="undefined") for(const j of jobs)console.log(JSON.stringify(check4(j)));
