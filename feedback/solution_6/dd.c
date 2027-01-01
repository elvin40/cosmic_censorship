// Double-double evaluation of the residual of the collocation equations (about 31 digits). cc -O3 -mcpu=native -ffp-contract=off -shared -o dd3.so dd.c
#include <math.h>
typedef struct{double h,l;} dd;
static inline dd qs(double a,double b){double s=a+b;return (dd){s,b-(s-a)};}
static inline dd ts(double a,double b){double s=a+b,v=s-a;return (dd){s,(a-(s-v))+(b-v)};}
static inline dd add(dd a,dd b){dd s=ts(a.h,b.h),t=ts(a.l,b.l);s.l+=t.h;s=qs(s.h,s.l);s.l+=t.l;return qs(s.h,s.l);}
static inline dd neg(dd a){return (dd){-a.h,-a.l};}
static inline dd sub(dd a,dd b){return add(a,neg(b));}
static inline dd mul(dd a,dd b){double p=a.h*b.h,e=fma(a.h,b.h,-p);e+=a.h*b.l+a.l*b.h;return qs(p,e);}
static inline dd dvd(dd a,dd b){double q=a.h/b.h;dd r=sub(a,mul((dd){q,0},b));double q2=r.h/b.h;r=sub(r,mul((dd){q2,0},b));double q3=r.h/b.h;return add(qs(q,q2),(dd){q3,0});}
static dd ddexp(dd x){const dd L={0.6931471805599453,2.3190468138462996e-17};double k=nearbyint(x.h/L.h);dd r=sub(x,mul((dd){k,0},L));r.h/=512;r.l/=512;dd s=r,t=r;for(int i=2;i<11;i++){t=dvd(mul(t,r),(dd){i,0});s=add(s,t);}
  for(int i=0;i<9;i++){dd q=mul(s,s);s.h*=2;s.l*=2;s=add(s,q);} s=add(s,(dd){1,0});s.h=ldexp(s.h,(int)k);s.l=ldexp(s.l,(int)k);return s;}
static inline dd dot(const dd*a,const dd*b,int n){dd s={0,0};for(int j=0;j<n;j++)if(a[j].h!=0)s=add(s,mul(a[j],b[j]));return s;}
static dd BE={1,0};static int MODE=0; // term (G-B)theta/x is multiplied by BE=1+beta; MODE 1: the scalar unknown is beta (H fixed), MODE 0: H
static double SH=0; // the Newton matrix (not the residual) uses J-SH*I: moves all rates by SH
void setshift(double z){SH=z;}
void setbeta(double h,double l,int m){BE=add((dd){h,l},(dd){1,0});MODE=m;}
void expt(const dd*x,dd*y){*y=ddexp(*x);}
// f for nt states h (nt,nx); A average, I1 = int_1^x, AC = int_0^1, D,DL derivatives, x, xi=1/x
void rhs(int nt,int nx,const dd*h,const dd*A,const dd*I1,const dd*AC,const dd*D,const dd*DL,const dd*x,const dd*xi,dd*f){
  dd th[nx],w[nx],E[nx],G[nx];
  for(int t=0;t<nt;t++){const dd*u=h+t*nx;
    for(int i=0;i<nx;i++){th[i]=sub(u[i],dot(A+i*nx,u,nx));w[i]=mul(mul(th[i],th[i]),xi[i]);}
    for(int i=0;i<nx;i++)E[i]=ddexp(dot(I1+i*nx,w,nx));
    dd g=dvd((dd){1,0},dot(AC,E,nx));for(int i=0;i<nx;i++)G[i]=mul(E[i],g);
    for(int i=0;i<nx;i++){dd B=dot(A+i*nx,G,nx),v=sub(B,x[i]);if(i==nx-1)v=(dd){0,0};dd hx=dot((v.h>=0?D:DL)+i*nx,u,nx);f[t*nx+i]=add(mul(v,hx),mul(BE,mul(mul(sub(G[i],B),th[i]),xi[i])));}}}
// R (q,nx) for one element: h (q+1,nx), a (q,q), d=H/N
void res(int q,int nx,const dd*h,const dd*f,const dd*a,const dd*d,double*R){for(int i=0;i<q;i++)for(int j=0;j<nx;j++){dd s={0,0};for(int l=0;l<q;l++)s=add(s,mul(a[i*q+l],f[l*nx+j]));s=sub(sub(h[(i+1)*nx+j],h[j]),mul(*d,s));R[i*nx+j]=s.h+s.l;}}
void addto(int n,dd*a,const double*b){for(int i=0;i<n;i++)a[i]=add(a[i],(dd){b[i],0});}
// ---- linear algebra in double-double, matrices stored as separate high and low parts (row major)
#include <stdlib.h>
#include <string.h>
#define R_ restrict
static inline void axpy(int n,double ch,double cl,const double*R_ xh,const double*R_ xl,double*R_ yh,double*R_ yl){ // y-=c*x
  for(int j=0;j<n;j++){double p=ch*xh[j],e=fma(ch,xh[j],-p);e+=ch*xl[j]+cl*xh[j];double a=yh[j],b=-p,s=a+b,v=s-a,t=(a-(s-v))+(b-v);double u=yl[j],w=-e,s2=u+w,v2=s2-u,t2=(u-(s2-v2))+(w-v2);t+=s2;double g=s+t;t=t-(g-s)+t2;double z=g+t;yh[j]=z;yl[j]=t-(z-g);}}
#define G(A,i,j,n) ((dd){A##h[(long)(i)*(n)+(j)],A##l[(long)(i)*(n)+(j)]})
// solves M X = B, M (n,n), X in B (n,m); partial pivoting, blocks of rows
int lusolve(int n,int m,double*Mh,double*Ml,double*Bh,double*Bl){int nb=32;int c=0;
  for(int k0=0;k0<n;k0+=nb){int k1=k0+nb<n?k0+nb:n;
    for(int k=k0;k<k1;k++){int p=k;double b=fabs(Mh[(long)k*n+k]);for(int i=k+1;i<n;i++){double a=fabs(Mh[(long)i*n+k]);if(a>b){b=a;p=i;}} if(b==0)return 1;
      if(p!=k){for(int j=0;j<n;j++){double t=Mh[(long)k*n+j];Mh[(long)k*n+j]=Mh[(long)p*n+j];Mh[(long)p*n+j]=t;t=Ml[(long)k*n+j];Ml[(long)k*n+j]=Ml[(long)p*n+j];Ml[(long)p*n+j]=t;}
        for(int j=0;j<m;j++){double t=Bh[(long)k*m+j];Bh[(long)k*m+j]=Bh[(long)p*m+j];Bh[(long)p*m+j]=t;t=Bl[(long)k*m+j];Bl[(long)k*m+j]=Bl[(long)p*m+j];Bl[(long)p*m+j]=t;}}
      dd piv=G(M,k,k,n);for(int i=k+1;i<n;i++){dd a=G(M,i,k,n);if(a.h==0)continue;dd l=dvd(a,piv);Mh[(long)i*n+k]=l.h;Ml[(long)i*n+k]=l.l;axpy(k1-k-1,l.h,l.l,Mh+(long)k*n+k+1,Ml+(long)k*n+k+1,Mh+(long)i*n+k+1,Ml+(long)i*n+k+1);}}
    for(int i=k0+1;i<n;i++){int ke=i<k1?i:k1;for(int k=k0;k<ke;k++){double lh=Mh[(long)i*n+k],ll=Ml[(long)i*n+k];if(lh==0)continue;axpy(n-k1,lh,ll,Mh+(long)k*n+k1,Ml+(long)k*n+k1,Mh+(long)i*n+k1,Ml+(long)i*n+k1);axpy(m,lh,ll,Bh+(long)k*m,Bl+(long)k*m,Bh+(long)i*m,Bl+(long)i*m);}}}
  for(int k1=n;k1>0;k1-=nb){int k0=k1>nb?k1-nb:0;
    for(int i=k1-1;i>=k0;i--){for(int k=i+1;k<k1;k++)axpy(m,Mh[(long)i*n+k],Ml[(long)i*n+k],Bh+(long)k*m,Bl+(long)k*m,Bh+(long)i*m,Bl+(long)i*m);dd p=G(M,i,i,n);for(int j=0;j<m;j++){dd x=dvd(G(B,i,j,m),p);Bh[(long)i*m+j]=x.h;Bl[(long)i*m+j]=x.l;}}
    for(int i=0;i<k0;i++)for(int k=k0;k<k1;k++)if(Mh[(long)i*n+k]!=0)axpy(m,Mh[(long)i*n+k],Ml[(long)i*n+k],Bh+(long)k*m,Bl+(long)k*m,Bh+(long)i*m,Bl+(long)i*m);}
  return 0;}
// Jacobian of the right side f at one state u; J (nx,nx) high/low; f (nx)
void jac(int nx,const dd*u,const dd*A,const dd*I1,const dd*AC,const dd*D,const dd*DL,const dd*x,const dd*xi,dd*f,dd*fb,double*Jh,double*Jl){
  long N2=(long)nx*nx;dd th[nx],w[nx],E[nx],Gg[nx],B[nx];double*W=calloc(6*N2,8),*Th=W,*Tl=W+N2,*qh=W+2*N2,*ql=W+3*N2,*bh=W+4*N2,*bl=W+5*N2;
  for(int i=0;i<nx;i++){th[i]=sub(u[i],dot(A+i*nx,u,nx));w[i]=mul(mul(th[i],th[i]),xi[i]);}
  for(int i=0;i<nx;i++)E[i]=ddexp(dot(I1+i*nx,w,nx));dd g=dvd((dd){1,0},dot(AC,E,nx));for(int i=0;i<nx;i++)Gg[i]=mul(E[i],g);for(int i=0;i<nx;i++)B[i]=dot(A+i*nx,Gg,nx);
  for(int i=0;i<nx;i++)for(int j=0;j<nx;j++){dd t=neg(A[i*nx+j]);if(i==j)t=add(t,(dd){1,0});Th[i*nx+j]=t.h;Tl[i*nx+j]=t.l;}
  for(int i=0;i<nx;i++)for(int k=0;k<nx;k++){dd c=I1[i*nx+k];if(c.h==0)continue;c=mul(c,mul(th[k],xi[k]));axpy(nx,-2*c.h,-2*c.l,Th+k*nx,Tl+k*nx,qh+i*nx,ql+i*nx);}
  double sh[nx],sl[nx];memset(sh,0,sizeof sh);memset(sl,0,sizeof sl);for(int i=0;i<nx;i++){dd c=mul(AC[i],Gg[i]);axpy(nx,-c.h,-c.l,qh+i*nx,ql+i*nx,sh,sl);}
  for(int i=0;i<nx;i++)for(int j=0;j<nx;j++){dd t=mul(Gg[i],sub((dd){qh[i*nx+j],ql[i*nx+j]},(dd){sh[j],sl[j]}));qh[i*nx+j]=t.h;ql[i*nx+j]=t.l;}
  for(int i=0;i<nx;i++)for(int k=0;k<nx;k++){dd c=A[i*nx+k];if(c.h!=0)axpy(nx,-c.h,-c.l,qh+k*nx,ql+k*nx,bh+i*nx,bl+i*nx);}
  for(int i=0;i<nx;i++){dd v=sub(B[i],x[i]);if(i==nx-1)v=(dd){0,0};const dd*Di=(v.h>=0?D:DL)+i*nx;dd hx=dot(Di,u,nx),tx=mul(th[i],xi[i]),gb=mul(BE,sub(Gg[i],B[i]));f[i]=add(mul(v,hx),mul(gb,tx));fb[i]=mul(sub(Gg[i],B[i]),tx);dd c1=sub(hx,mul(BE,tx)),c2=mul(BE,tx),c3=mul(gb,xi[i]);
    for(int j=0;j<nx;j++){dd s=mul(c1,(dd){bh[i*nx+j],bl[i*nx+j]});s=add(s,mul(c2,(dd){qh[i*nx+j],ql[i*nx+j]}));s=add(s,mul(c3,(dd){Th[i*nx+j],Tl[i*nx+j]}));if(Di[j].h!=0)s=add(s,mul(v,Di[j]));if(i==j)s=add(s,(dd){-SH,0});Jh[i*nx+j]=s.h;Jl[i*nx+j]=s.l;}}
  free(W);}
// element: h (q+1,nx) dd, a (q,q), d=H*ds, ds; output X (q*nx, nx+2) high/low = solution for [start value, -R, dH, R0 (ne,q,nx)]; R (q,nx)
int elem(int q,int nx,const dd*h,const dd*A,const dd*I1,const dd*AC,const dd*D,const dd*DL,const dd*x,const dd*xi,const dd*a,const dd*d,double ds,int ne,const double*R0,double*Xh,double*Xl,double*R){
  int n=q*nx,m=nx+2+ne;long N2=(long)n*n;double*Mh=calloc(2*N2,8),*Ml=Mh+N2,*Jh=malloc(16L*nx*nx),*Jl=Jh+(long)nx*nx;dd*f=malloc(sizeof(dd)*n),*fb=malloc(sizeof(dd)*n);
  for(int s=0;s<q;s++){jac(nx,h+(s+1)*nx,A,I1,AC,D,DL,x,xi,f+s*nx,fb+s*nx,Jh,Jl);for(int r=0;r<q;r++){dd c=mul(*d,a[r*q+s]);for(int i=0;i<nx;i++)axpy(nx,c.h,c.l,Jh+i*nx,Jl+i*nx,Mh+(long)(r*nx+i)*n+s*nx,Ml+(long)(r*nx+i)*n+s*nx);}}
  for(int i=0;i<n;i++){dd t=add(G(M,i,i,n),(dd){1,0});Mh[(long)i*n+i]=t.h;Ml[(long)i*n+i]=t.l;}
  res(q,nx,h,f,a,d,R);memset(Xh,0,8L*n*m);memset(Xl,0,8L*n*m);
  for(int s=0;s<q;s++)for(int i=0;i<nx;i++){long r=(long)(s*nx+i)*m;Xh[r+i]=1;Xh[r+nx]=-R[s*nx+i];dd p={0,0};for(int l=0;l<q;l++)p=add(p,mul(a[s*q+l],(MODE?fb:f)[l*nx+i]));p=mul(p,MODE?*d:(dd){ds,0});Xh[r+nx+1]=p.h;Xl[r+nx+1]=p.l;for(int c=0;c<ne;c++)Xh[r+nx+2+c]=R0[((long)c*q+s)*nx+i];}
  int e=lusolve(n,m,Mh,Ml,Xh,Xl);free(Mh);free(Jh);free(f);free(fb);return e;}
// Householder QR of W (m,n), m>=n; reflectors stay below and on the diagonal of V (m,n), R returned in W's upper part; beta (n)
void hqr(int m,int n,double*Wh,double*Wl,double*Vh,double*Vl,dd*beta){double wh[n],wl[n];
  for(int k=0;k<n;k++){dd s={0,0};for(int i=k;i<m;i++){dd a=G(W,i,k,n);s=add(s,mul(a,a));}
    double r0=sqrt(s.h);dd r={r0,0};if(r0>0){r=add(r,dvd(sub(s,mul(r,r)),(dd){2*r0,0}));} dd a0=G(W,k,k,n);dd al=a0.h>0?neg(r):r;dd v0=sub(a0,al);
    for(int i=k;i<m;i++){dd a=i==k?v0:G(W,i,k,n);Vh[(long)i*n+k]=a.h;Vl[(long)i*n+k]=a.l;}
    dd vv=sub(s,mul(a0,al));beta[k]=vv.h!=0?dvd((dd){1,0},vv):(dd){0,0};   // v.v/2 = s - a0*al
    memset(wh,0,sizeof wh);memset(wl,0,sizeof wl);for(int i=k;i<m;i++)axpy(n-k,-Vh[(long)i*n+k],-Vl[(long)i*n+k],Wh+(long)i*n+k,Wl+(long)i*n+k,wh+k,wl+k);
    for(int j=k;j<n;j++){dd t=mul(beta[k],(dd){wh[j],wl[j]});wh[j]=t.h;wl[j]=t.l;}
    for(int i=k;i<m;i++)axpy(n-k,Vh[(long)i*n+k],Vl[(long)i*n+k],wh+k,wl+k,Wh+(long)i*n+k,Wl+(long)i*n+k);}}
// apply the reflectors to the columns c0..c1 of T (m,p)
void happ(int m,int n,const double*Vh,const double*Vl,const dd*beta,int p,int c0,int c1,double*Th,double*Tl){int w=c1-c0;double wh[w],wl[w];
  for(int k=0;k<n;k++){memset(wh,0,sizeof wh);memset(wl,0,sizeof wl);for(int i=k;i<m;i++)axpy(w,-Vh[(long)i*n+k],-Vl[(long)i*n+k],Th+(long)i*p+c0,Tl+(long)i*p+c0,wh,wl);
    for(int j=0;j<w;j++){dd t=mul(beta[k],(dd){wh[j],wl[j]});wh[j]=t.h;wl[j]=t.l;}
    for(int i=k;i<m;i++)axpy(w,Vh[(long)i*n+k],Vl[(long)i*n+k],wh,wl,Th+(long)i*p+c0,Tl+(long)i*p+c0);}}
// d = R^{-1}(rhs - T1 d1 - T2 d2 - t3*dH) for one block row; T (nx, p) = [T1,T2,t3,right sides], right side in column ir
void back(int nx,int p,int ir,const double*Rh,const double*Rl,const double*Th,const double*Tl,const dd*d1,const dd*d0,const dd*dH,dd*d){
  for(int i=0;i<nx;i++){dd s=G(T,i,ir,p);s=sub(s,mul(G(T,i,2*nx,p),*dH));for(int j=0;j<nx;j++){s=sub(s,mul(G(T,i,j,p),d1[j]));s=sub(s,mul(G(T,i,nx+j,p),d0[j]));}d[i]=s;}
  for(int i=nx-1;i>=0;i--){dd s=d[i];for(int j=i+1;j<nx;j++)s=sub(s,mul(G(R,i,j,nx),d[j]));d[i]=dvd(s,G(R,i,i,nx));}}
void stages(int n,int nx,int m,int inh,const double*Xh,const double*Xl,const dd*d,const dd*dH,double*o){for(int i=0;i<n;i++){dd s=add(G(X,i,inh,m),mul(G(X,i,nx+1,m),*dH));for(int j=0;j<nx;j++)s=add(s,mul(G(X,i,j,m),d[j]));o[i]=s.h+s.l;}}
// ---- added for solution 6: Jacobians of all stages, residual, and the residual of the linear element system (for iterative refinement of a double-precision LU)
void stagejac(int q,int nx,const dd*h,const dd*A,const dd*I1,const dd*AC,const dd*D,const dd*DL,const dd*x,const dd*xi,const dd*a,const dd*d,dd*f,double*Jh,double*Jl,double*R){dd*fb=malloc(sizeof(dd)*q*nx);
  for(int s=0;s<q;s++)jac(nx,h+(s+1)*nx,A,I1,AC,D,DL,x,xi,f+s*nx,fb+s*nx,Jh+(long)s*nx*nx,Jl+(long)s*nx*nx);res(q,nx,h,f,a,d,R);if(MODE)memcpy(f,fb,sizeof(dd)*q*nx);free(fb);}   // f is replaced by the derivative with respect to beta in mode 1
static inline void axps(int n,double ch,double cl,const double*R_ xh,const double*R_ xl,double*R_ yh,double*R_ yl){ // y-=c*x, low parts summed without renormalization
  for(int j=0;j<n;j++){double p=-ch*xh[j],e=fma(-ch,xh[j],-p)-ch*xl[j]-cl*xh[j],a=yh[j],s=a+p,v=s-a;yl[j]+=((a-(s-v))+(p-v))+e;yh[j]=s;}}
// r = B - (X - d*(a x I) diag(J) X); X, B, r (q*nx,m), B and X with two parts, r in double
void elres(int q,int nx,int m,const double*Jh,const double*Jl,const dd*a,const dd*d,const double*Xh,const double*Xl,const double*Bh,const double*Bl,double*r){long N=(long)nx*m;double*Yh=calloc(2*N,8),*Yl=Yh+N,*Zh=malloc(16*q*N),*Zl=Zh+q*N;
  for(long i=0;i<q*N;i++){dd t=sub((dd){Bh[i],Bl[i]},(dd){Xh[i],Xl[i]});Zh[i]=t.h;Zl[i]=t.l;}
  for(int s=0;s<q;s++){memset(Yh,0,16*N);const double*jh=Jh+(long)s*nx*nx,*jl=Jl+(long)s*nx*nx;
    for(int k0=0;k0<nx;k0+=32)for(int i=0;i<nx;i++)for(int k=k0;k<nx&&k<k0+32;k++)if(jh[(long)i*nx+k]!=0)axps(m,-jh[(long)i*nx+k],-jl[(long)i*nx+k],Xh+((long)s*nx+k)*m,Xl+((long)s*nx+k)*m,Yh+(long)i*m,Yl+(long)i*m);
    for(int t=0;t<q;t++){dd c=mul(*d,a[t*q+s]);for(int i=0;i<nx;i++)axps(m,-c.h,-c.l,Yh+(long)i*m,Yl+(long)i*m,Zh+((long)t*nx+i)*m,Zl+((long)t*nx+i)*m);}}
  for(long i=0;i<q*N;i++)r[i]=Zh[i]+Zl[i];free(Yh);free(Zh);}
void addm(long n,double*Xh,double*Xl,const double*r){for(long i=0;i<n;i++){dd t=add((dd){Xh[i],Xl[i]},(dd){r[i],0});Xh[i]=t.h;Xl[i]=t.l;}}
void stagerhs(int q,int nx,const dd*f,const dd*a,double ds,dd*o){for(int s=0;s<q;s++)for(int i=0;i<nx;i++){dd p={0,0};for(int l=0;l<q;l++)p=add(p,mul(a[s*q+l],f[l*nx+i]));o[s*nx+i]=mul(p,(dd){ds,0});}}
