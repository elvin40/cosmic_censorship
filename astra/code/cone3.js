// NUMERICAL. Physical u=i/n,v=k/n. Explicit trapezoidal scheme.
function cone(n,h,s,record){
 const l=new Float64Array(n+1).fill(1),j=Float64Array.from(l,(_,k)=>s*h(k/n));
 const f=l.slice(),g=l.slice(),L=l.slice(),J=l.slice(),F=l.slice(),G=l.slice();
 function rhs(i,l,j,f,g){
 let r=0,p=0,e=0,a=0,b=0,Y=0,mx=0,hi=0,deep=0;
 f[i]=g[i]=0;
 for(let k=i+1;k<=n;k++){
   r+=(l[k]+l[k-1])/(2*n);p+=(j[k]*l[k]+j[k-1]*l[k-1])/(2*n);
   const q=j[k]-p/r,A=l[k]*q*q/r;
   e+=(a+A)/(2*n);a=A;
   const B=l[i]*Math.exp(e)*A*r;
   Y+=(b+B)/(2*n);b=B;
   const rate=Y/(r*r); f[k]=-rate*l[k];g[k]=rate*q;
   const mu=Y/(r*l[i]*Math.exp(e));
   if(mu>mx){mx=mu;hi=k}
   if(mu>.15)deep=Math.max(deep,r);
 }
 return [mx,hi,deep]
 }
 let maxmu=0,dl=1;
 for(let i=0;i<n;i++){
  let row=rhs(i,l,j,f,g);maxmu=Math.max(maxmu,row[0])
  if(record)record(i,l,j,row)
  if(!(maxmu<.95&&l[i]>1e-7))return [maxmu,i,dl];
  for(let k=i+1;k<=n;k++){L[k]=l[k]+f[k]/n;J[k]=j[k]+g[k]/n;if(!(L[k]>0))return [maxmu,i,dl]}
  rhs(i+1,L,J,F,G);
  for(let k=i+1;k<=n;k++){l[k]+=(f[k]+F[k])/(2*n); j[k]+=(g[k]+G[k])/(2*n);dl=Math.min(dl,l[k])}
 }
 if(record)record(n,l,j,[0,n,0])
 return [maxmu,n,dl]
}

function compare(n,h,s,t){
 let old=[],d=0,where=[],sharp=0,wt=[];
 let A=cone(n,h,s,(i,l)=>{old.push(l.slice())});
 let B=cone(n,h,t,(i,l)=>{if(!old[i])return;
 for(let k=i;k<=n;k++){
 const m=l[k]-old[i][k], p=(1-old[i][k])*(t*t/(s*s)-1)+m;
 if(m>d){d=m;where=[i,k,l[k],old[i][k]]}
 if(p>sharp){sharp=p;wt=[i,k,l[k],old[i][k]]}
 }});
 return {n,s,t,A,B,d,where,sharp,wt}
}
function gaussian(x,m,w){return Math.exp(-((x-m)**2)/(2*w*w))}

function scan(n,count,seed){
 const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 let best={sharp:-1},bad={d:-1},final=0;
 for(let i=0;i<count;i++){
 let pulses=Array.from({length:6},()=>[rand()*.82+.08,.018+.23*rand()**3,2*rand()-1]);
 let h=x=>pulses.reduce((s,[m,w,a])=>s+a*gaussian(x,m,w),0);
 let l=0,r=10;
 for(let it=0;it<8;it++){let s=(l+r)/2;let a=cone(n,h,s);if(a[1]==n&&a[0]<.55&&a[2]>.12)l=s;else r=s}
 if(l>0){let p=compare(n,h,.97*l,l);if(p.sharp>best.sharp)best={pulses,...p};if(p.d>bad.d)bad={pulses,...p};if(p.sharp>1e-6)final++}
 }
 return {bad,best,final}
}
// Supremum on each cut. Compute a=|nu|/|nu_end| and moment L by trapezoids.
function tests(n,h,s,d=.9){
 let p=[],out=[],X=0;
 const run=cone(n,h,s,(i,l,j)=>{
 if(i>=n-1)return;
 let r=0,z=0,e=0,old=0,Y=0,last=0,b=0,I=0,max=0,Q=[],end=0;
 for(let k=i+1;k<=n;k++){
 const dr=(l[k]+l[k-1])/(2*n);
 r+=dr;z+=(l[k]*j[k]+l[k-1]*j[k-1])/(2*n);
 const sq=(j[k]-z/r)**2,A=l[k]*sq/r;
 e+=(A+old)/(2*n);old=A;
 const B=l[i]*Math.exp(e)*A*r;Y+=(B+last)/(2*n);last=B;
 const mu=Y/(r*l[i]*Math.exp(e)),F=1-mu;
 const u=l[k]*Math.pow(r,3-d)*sq;I+=(b+u)/(2*n);b=u;
 const L=I/Math.pow(r,4-d);
 const cost=(2*mu+Math.abs(3*mu-sq)*Math.min(1/(2-d),sq>0?3*L/sq:Infinity))/F;
 end=l[i]*Math.exp(e)*F;
 Q.push([r,end,cost]);max=Math.max(mu,max)
 }
 if(!i)X=r;
 let P=-Infinity;
 for(let [w,a,c] of Q)P=Math.max(P,r*a/(w*end)*(c-d));
 p.push([Math.log(X/r),P,max,-Math.log(l[n]),r,Math.log(end/(l[i]*Math.exp(e)*l[n]))]);
 });
 let total=0,bad=0,min=0;
 for(let k=1;k<p.length;k++){
 let t=p[k][0],dt=t-p[k-1][0];total+=dt*((p[k][1]+p[k-1][1])/2-1+d);
 bad+=dt*+(p[k][2]>.15);min=Math.min(min,total);
 if(k==p.length-1||k==Math.floor(n*.65)||k==Math.floor(n*.8))out.push({t,total,bad,min,gamma:p[k][3],G:p[k][5]-p[0][5]});
 }
 return {n,s,d,run,out,peak:Math.max(...p.map(z=>z[1]))};
}

// Formal coefficient s^4 by exact flat variance and its variation.
// Left/trapezoidal quadrature in x, trapezoidal in v. h array includes endpoints.
function quartic(h,u){
 const n=h.length-1,d=new Float64Array(n+1),z=d.slice(),k=d.slice(),q=d.slice(),w=d.slice(),m=d.slice();
 let total=0;
 for(let i=0;i<u;i++){
 let sum=0,H=0,Q=0,R=0,f=0,b=0,e=0,a=0,c=0;
 for(let j=i+1;j<=n;j++){
  const t=j-i;sum+=(h[j]+h[j-1])/2;H=sum/t;
  Q+=(h[j]**2+h[j-1]**2)/2; k[j]=Math.max(0,(Q-sum*H)/(t*t));
  q[j]=h[j]-H;m[j]=H;
  let A=q[j]**2/t;
  e+=(a+A)/2;a=A;
  const B=e*q[j]**2;R+=(b+B)/2;b=B;
  f+=(d[j]+d[j-1])/2
 }
 for(let j=i;j<=n;j++){
  const C=2*z[j]*(h[j]-H)-d[j]*(h[j]-H)**2;R+=C*(j==i||j==n?.5:1);
 }
 const t=n-i;const rate=k[n]*(-d[n]-d[i]+2*f/t)+R/(t*t);
 total+=rate;
 for(let j=i+1;j<=n;j++){d[j]+=k[j];z[j]+=k[j]*q[j]}
 }
 return [d[n],total,total/(d[n]**2)]
}


function optimize(n,u,seed,steps=1000){
 const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296)
 let f=Array.from({length:n+1},(_,i)=>i/n), best=quartic(f,u)[2];
 for(let k=0;k<steps;k++){
 let a=(rnd()-.5)*Math.pow(10,2*rnd()-2),b=rnd(),w=.035+.3*rnd();
 let g=f.map((x,i)=>x+a*gaussian(i/n,b,w)),v=quartic(g,u)[2];
 if(v<best){f=g;best=v}
 }
 return {n,u,best,f}
}

// Terminal cut b, a fixed incoming ray ending at label v=n/n.
// Measured drop size λ(s,b)/[−∂s λ(s,b)] via centered differences.
function trace(n,s,h,steps){
 const vals=[];
 const end=cone(n,h,s,(i,l,j,row)=>{if(steps.includes(i))vals.push([i/n,l[n],l[i],row[0]])});
 return {end,vals}
}
function sensitivity(n,s,h,eps,which){
 let rows=which.map(u=>Math.round(n*u)),runs=[-1,0,1].map(l=>trace(n,s+l*eps,h,rows));
 return runs[1].vals.map(([u,l,a,m],i)=>{
 let left=runs[0].vals[i],right=runs[2].vals[i];
 if(!left||!right)return [u,l,a,m];
 return [u,l,a,m,...[1,2].map(j=>{
 let y=runs[1].vals[i][j],D=(left[j]-right[j])/(2*eps),curv=(left[j]+right[j]-2*y)/(eps*eps);
 return [D,y/D,y*curv/(D*D)]
 })]})
}


// Shared v grid on all cuts, midpoint u and right endpoints in v.
function operator(n,s,nt,umax=.8,umin=0){
 let rows=[],idx=Array.from({length:nt},(_,i)=>Math.round(n*(umin+(i+.5)*(umax-umin)/nt))),lo=Math.round(n*umin),hi=Math.round(n*umax),T0,T;
 let stop=cone(n,x=>gaussian(x,.5,.08),s,(i,l,j)=>{
 if(!idx.includes(i)&&i!==lo&&i!==hi)return;
 let r=new Float64Array(n+1),q=r.slice(),f=r.slice(),g=r.slice(),p=0,e=0,A=0,B=0,Y=0;
 for(let k=i+1;k<=n;k++){
 r[k]=r[k-1]+(l[k]+l[k-1])/(2*n);
 p+=(j[k]*l[k]+j[k-1]*l[k-1])/(2*n);
 let H=(j[k]-p/r[k])**2,aa=l[k]*H/r[k]; e+=(A+aa)/(2*n);A=aa;
 let bb=Math.exp(e)*aa*r[k];Y+=(B+bb)/(2*n);B=bb;
 let F=1-Y/(r[k]*Math.exp(e));f[k]=Math.sqrt(F);
 q[k]=(j[k]-p/r[k])*f[k];
 g[k]=l[k]**2*Math.exp(e)*(H-3*(1-F))/(r[k]**2*f[k])
 }
 let x=r[n],t=-Math.log(x);if(i===lo)T0=t;if(i===hi)T=t;if(!idx.includes(i))return;
 rows.push({x,t,i,r,f,g,q,D:Math.exp(e)*f[n]**2,l:l.slice()})
 })
 if(rows.length!==nt||!T)return {stop};
 let N=nt*(n+1),blank=()=>new Float64Array(N),signal=blank(),B=blank(),a=blank(),b=blank(),c=blank();

 let edges=rows.map((o,k)=>k?(o.t+rows[k-1].t)/2:T0);edges.push(T);
 rows.forEach(({x,t,i,r,f,g,q,D,l},h)=>{
 let dt=edges[h+1]-edges[h],sum=0;
 for(let k=i+1;k<=n;k++){
 let m=h*(n+1)+k,w=Math.sqrt(dt*l[k]/(n*x));
 a[m]=w*f[k]/r[k];b[m]=r[k]/(l[k]*n);c[m]=g[k]*x*dt/(D*w);
 signal[m]=w*q[k]; B[m]=a[m]*(sum+.5*b[m]);sum+=b[m]
 }})
 function dot(x,y){let v=0;for(let i=0;i<N;i++)v+=x[i]*y[i];return v}
 function project(x,mode){
 if(mode===0)return;
 const len=mode===1?n+1:N;
 for(let t=0;t<N;t+=len){
 let r=0,p=0;for(let k=t;k<t+len;k++){r+=x[k]*B[k];p+=B[k]**2}
 for(let k=t;k<t+len;k++)x[k]-=r/p*B[k]
 }}
 function apply(x,mode){
 let y=blank(),z=x.slice(),v=new Float64Array(n+1);project(z,mode);
 for(let t=0;t<nt;t++){
 let sum=0;
 for(let k=1;k<=n;k++){
 let m=t*(n+1)+k,d=c[m]*x[m],u=b[m]*(v[k]+.5*d);
 y[m]=a[m]*(sum+.5*u);sum+=u;v[k]+=d
 }}
 project(y,mode);v.fill(0)
 for(let t=nt-1;t>=0;t--){
 let sum=0;
 for(let k=n;k>=1;k--){
 let m=t*(n+1)+k,d=a[m]*z[m],u=b[m]*(sum+.5*d);
 y[m]=(y[m]+c[m]*(v[k]+.5*u))/2;sum+=d;v[k]+=u
 }}
 return y
 }

 let mass=dot(signal,signal);
 function top(mode){
 let test=dot(signal,apply(signal,mode))/mass,rem=signal.slice();project(rem,mode);
 let x=Float64Array.from(signal,w=>w/Math.sqrt(mass)),old=blank(),beta=0,D=[],E=[];
 for(let k=0;k<26;k++){let y=apply(x,mode),a=dot(x,y);D.push(a);E.push(beta);
 for(let i=0;i<N;i++)y[i]-=a*x[i]+beta*old[i];
 beta=Math.sqrt(dot(y,y));if(beta<1e-13)break;old=x;x=y;for(let i=0;i<N;i++)x[i]/=beta}
 let l=-1e5,r=1e5;for(let k=0;k<60;k++){let z=(l+r)/2,p=1;
 for(let i=0;i<D.length;i++){p=z-D[i]-E[i]**2/p;if(p<=0)break}
 if(p<=0)l=z;else r=z}
 return [dot(rem,rem)/mass,test,r]
 }
 return {n,s,nt,umin,umax,T0,T,bnorm:dot(B,B),mass,raw:top(0),cut:top(1),global:top(2)}
}


// Exact discarded term for m=0 evaluated by centered label differences.
function memory(n,s,finish=.8){
 let a=[],res=[],end=Math.round(n*finish);
 let run=cone(n,x=>gaussian(x,.5,.08),s,(i,l,j)=>{
 if(i>end)return;
 let r=0,p=0,E=0,Y=0,A=0,B=0;
 for(let k=i+1;k<=n;k++){
 r+=(l[k]+l[k-1])/(2*n);p+=(l[k]*j[k]+l[k-1]*j[k-1])/(2*n);
 let q=j[k]-p/r,w=l[k]*q*q/r;E+=(w+A)/(2*n);A=w;
 let g=Math.exp(E)*w*r;Y+=(B+g)/(2*n);B=g;
 }
 if([0,.2,.4,.5,.6,.7,.75].map(x=>Math.round(n*x)).includes(i)){
 a.push([i/n,r,l.slice(),j.slice()])}
 if(i!==end)return;
 for(let [start,R,L,J] of a){
 let r=0,p=0,E=0,Y=0,A=0,B=0,old=0,sum=0,loss=0,mass=0,recent=0;
 for(let k=i+1;k<=n;k++){
 let dr=(l[k]+l[k-1])/(2*n);r+=dr;p+=(l[k]*j[k]+l[k-1]*j[k-1])/(2*n);
 let q=j[k]-p/r,w=l[k]*q*q/r;E+=(w+A)/(2*n);A=w;
 let g=Math.exp(E)*w*r;Y+=(B+g)/(2*n);B=g;
 let F=1-Y/(r*Math.exp(E));
 let d=k==n?(3*J[k]-4*J[k-1]+J[k-2])/2:(J[k+1]-J[k-1])/2;
 let m=r*L[k]*d/l[k];sum+=(old+m)/2;old=m;
 let err=sum/r;
 mass+=dr*F*q*q;loss+=dr*F*err*err;recent+=dr*F*(q-err)**2
 }
 res.push([start,Math.log(R/r),mass/r,loss/r,recent/r])
 }
 });
 return {n,s,finish,run,res}
}


// One earlier time x, normalized outgoing interval [0,1] at flat order.
function slice4(h,b){
 let n=h.length-1,mean=new Float64Array(n+1),V=mean.slice(),M=mean.slice(),Q=mean.slice();
 let p=0,r=0,E=0,C=0,m=0,a=0,w=0;
 for(let i=1;i<=n;i++){
 p+=(h[i]+h[i-1])/(2*n);r+=(h[i]**2+h[i-1]**2)/(2*n);
 let x=i/n;mean[i]=p/x;V[i]=r-p*p/x;M[i]=V[i]/x**2;Q[i]=(h[i]-mean[i])**2;
 E+=(Q[i]/i+(i==1?0:Q[i-1]/(i-1)))/2;C+=(E*Q[i]+w)/(2*n);w=E*Q[i]
 }
 let base=C;w=M[n]*(Q[n]-mean[n]**2);let D=0;
 for(let i=n-1;i>=0;i--){
 let x=i/n,l=1-x,g=(p-x*mean[i])/l,T=r-(V[i]+x*mean[i]**2)-l*g*g;
 let f=M[i]*(Q[i]-mean[i]**2);a+=(w+f)/(2*n);w=f;
 D+=(M[i]*mean[i]+M[i+1]*mean[i+1])/(2*n);
 m+=(M[i]+M[i+1])/(2*n);
 if(i<b)C+=(a+2*g*D-g*g*m+T*(-M[i]-M[n]+2*m/l))/(n*l*l)
 }
 return [C,base,C/base]
}


function optSlice(n,b,seed,steps){
 const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 let f=Array.from({length:n+1},(_,i)=>i/n),best=slice4(f,b)[2];
 for(let k=0;k<steps;k++){
 let a=(rnd()-.5)*Math.pow(10,3*rnd()-2),t=rnd(),w=.008+.4*rnd()**3;
 let g=f.map((x,i)=>x+a*gaussian(i/n,t,w)),v=slice4(g,b)[2];
 if(v<best){f=g;best=v}
 }
 return {n,b,best,f}
}


// Rectangle scheme for Theorem 35. v grid across pulse only.
// h = normalized bump, discretized by the trapezoidal norm.
function shell(n,e,z,B=.6){
 let arr=()=>new Float64Array(n+1),h=arr(),dv=e/n,du=B/n;
 let X=Array.from({length:4},arr),[r,m,k,H]=X,area=0;
 for(let i=1;i<n;i++){let x=i/n;h[i]=Math.exp(4-1/(x*(1-x)))*Math.cos(4*Math.PI*x);area+=dv*h[i]**2}
 let p=0,E=0,G=1-e;
 for(let i=0;i<=n;i++){
 r[i]=1-e+dv*i;h[i]/=Math.sqrt(area);if(i)p+=.5*dv*(h[i]+h[i-1]);H[i]=h[i]-p/r[i];
 if(i){let old=E;E+=dv*.5*z*(H[i]**2/r[i]+H[i-1]**2/r[i-1]);G+=dv*.5*(Math.exp(E)+Math.exp(old))}
 k[i]=r[i]*Math.exp(E)/G;m[i]=.5*r[i]*(1-1/k[i])
 }
 function rhs([r,m,k,H]){
 let y=Array.from({length:4},arr),a=1,P=0,w=0,g=0;
 for(let i=0;i<=n;i++){
 let f=1-2*m[i]/r[i],l=2*k[i]*m[i]/(r[i]*r[i]);a*=Math.exp(.5*dv*(w+l));w=l;
 let v=a*H[i]/r[i];P+=.5*dv*(g+v);g=v;
 y[0][i]=-a;y[1][i]=-z*f*P**2/(2*a);y[2][i]=-z*k[i]*P**2/(r[i]*a);y[3][i]=-k[i]*f*P/r[i]
 }
 return y
 }
 for(let j=0;j<n;j++){
 let f=rhs(X),Y=X.map((v,i)=>v.map((x,t)=>x+du*f[i][t])),g=rhs(Y);
 for(let i=0;i<4;i++)for(let t=0;t<=n;t++)X[i][t]+=.5*du*(f[i][t]+g[i][t])
 }
 let l=k.map((x,i)=>x*(1-2*m[i]/r[i]));
 return [Math.min(...l),l[n],1-B/(1-B)*Math.expm1(z),r[n]-(1-G*Math.exp(-E))-z*p*p]
}
function bracket(n,e,z){
 let cut=j=>{let a=0,b=Math.min(1-e,Math.exp(-z)+.1);
 for(let i=0;i<18;i++){let m=(a+b)/2,w=shell(n,e,z,m);if(w[0]>0&&(j==0||w[3]>0))a=m;else b=m}
 return [a,b]};
 return [z,Math.exp(-z),cut(1)[0],cut(0)[1]]
}

