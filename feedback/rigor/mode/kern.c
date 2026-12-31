/* Plain loops only: every output entry is a sum of products of doubles, evaluated by the conventional algorithm (any order, fused or not).
   So |computed - exact| <= gamma_n * sum |a||b|, n = number of terms + 1 (Higham, Lemma 3.1 and 3.5). No library call. Compile without -ffast-math. */
#include <stddef.h>
#define R restrict
/* C(n,t) = A(n,k) B(k,t) */
void mm(ptrdiff_t n, ptrdiff_t k, ptrdiff_t t, const double*R A, const double*R B, double*R C){
  for(ptrdiff_t i=0;i<n;i++){ double*R c=C+i*t; for(ptrdiff_t x=0;x<t;x++) c[x]=0;
    for(ptrdiff_t j=0;j+3<k;j+=4){ double a=A[i*k+j],b=A[i*k+j+1],d=A[i*k+j+2],e=A[i*k+j+3]; if(a==0&&b==0&&d==0&&e==0) continue; const double*R p=B+j*t,*R q=p+t,*R r=q+t,*R s=r+t;
      for(ptrdiff_t x=0;x<t;x++) c[x]+=a*p[x]+b*q[x]+d*r[x]+e*s[x]; }
    for(ptrdiff_t j=k-k%4;j<k;j++){ double a=A[i*k+j]; const double*R p=B+j*t; for(ptrdiff_t x=0;x<t;x++) c[x]+=a*p[x]; } } }
/* W[i][n][tau] += K[p][n%2][q+Q-1][tau] * X[j][n-q+Q-1][tau], pairs p=(i,j); X rows start at n=-(Q-1); 0<=n<No, X has Nx+Q-1 rows. Field 0 is odd in n on both sides. */
void conv(ptrdiff_t P,const ptrdiff_t*R I,const ptrdiff_t*R J,ptrdiff_t Q,ptrdiff_t Nx,ptrdiff_t No,ptrdiff_t T,const double*R K,const double*R X,double*R W){
  ptrdiff_t S=2*Q-1,H=Nx+Q-1; for(ptrdiff_t z=0;z<4*No*T;z++) W[z]=0;
  for(ptrdiff_t b=0;b<T;b+=64){ ptrdiff_t B=T-b<64?T-b:64;
   for(ptrdiff_t p=0;p<P;p++){ ptrdiff_t i=I[p],j=J[p]; for(ptrdiff_t n=(i==0);n<No;n+=1+(i==0)){ double*R w=W+(i*No+n)*T+b; const double*R k=K+((p*2+n%2)*S)*T+b; const double*R x=X+j*H*T+b;
     /* row index of X: h=n-q+Q-1 in [0,H) */ ptrdiff_t q0=n+Q-1-(H-1)>-(Q-1)?n+Q-1-(H-1):-(Q-1), q1=n+Q-1<Q-1?n+Q-1:Q-1, st=1; if(j==0){ st=2; if(((n-q0)%2+2)%2==0) q0++; }
     ptrdiff_t q=q0; for(;q+3*st<=q1;q+=4*st){ const double*R k0=k+(q+Q-1)*T,*R k1=k0+st*T,*R k2=k1+st*T,*R k3=k2+st*T,*R x0=x+(n-q+Q-1)*T,*R x1=x0-st*T,*R x2=x1-st*T,*R x3=x2-st*T; for(ptrdiff_t t=0;t<B;t++) w[t]+=k0[t]*x0[t]+k1[t]*x1[t]+k2[t]*x2[t]+k3[t]*x3[t]; }
     for(;q<=q1;q+=st){ const double*R k0=k+(q+Q-1)*T,*R x0=x+(n-q+Q-1)*T; for(ptrdiff_t t=0;t<B;t++) w[t]+=k0[t]*x0[t]; } } } } }
#include <math.h>
/* t = (O_mu+sh)^{-1} y, sh>=0, for one field, scaled by k2^n: rows n, columns (re,im) of m=2k+s. rq=k2^-sp. ey[n]: bound of the modulus of the error of y in row n.
   E[n][k]: bound of the modulus of (computed t)-(exact t); uses |f|<=1. c=32u covers fewer than 12 rounded operations per step and the relative errors of mu, rq. */
void oinv(ptrdiff_t N,ptrdiff_t K,int s,int sp,double mu,double sh,double rq,const double*R y,const double*R ey,double*R t,double*R E){
  const double c=32*0x1p-53;
  for(ptrdiff_t n=N-1;n>=0;n--){ int in=n+sp<N; const double*y0=y+n*2*K,*y1=in?y0+sp*2*K:0,*t1=in?t+(n+sp)*2*K:0,*E1=in?E+(n+sp)*K:0; double e0=ey[n]+(in?ey[n+sp]*rq:0),lr=mu*(n+1)+sh,nr=mu*(n+(sp==2))-sh;
    for(ptrdiff_t k=0;k<K;k++){ double h=.5*(2*k+s),L2=lr*lr+h*h,a=lr/L2,b=-h/L2; double ur=in?y1[2*k]*rq:0,ui=in?y1[2*k+1]*rq:0,dr=y0[2*k]-ur,di=y0[2*k+1]-ui,vr=in?t1[2*k]*rq:0,vi=in?t1[2*k+1]*rq:0;
      double fr=nr*a+h*b,fi=nr*b-h*a; /* (nr - i h)(a + i b) */
      t[2*(n*K+k)]=dr*a-di*b-(fr*vr-fi*vi); t[2*(n*K+k)+1]=dr*b+di*a-(fr*vi+fi*vr);
      if(E) E[n*K+k]=((e0+c*(fabs(y0[2*k])+fabs(y0[2*k+1])+fabs(ur)+fabs(ui)))/sqrt(L2)+(in?E1[k]*rq:0)+c*(fabs(vr)+fabs(vi)))*(1+c); } } }
