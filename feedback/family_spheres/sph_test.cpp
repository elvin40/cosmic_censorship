// Rigorous positivity checks with first-order affine forms (5 noise symbols: eps|1/eps, k|kappa, two surface parameters, phi) + error term.
// Every operation adds an upper bound of its rounding error (4 ulp of the magnitudes) to the error term.
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdio>
using std::fabs; typedef double d; const d U=1e-15, W=1+1e-14;
const int NS=5;
struct A{ d c,g[NS],e; A(d v=0):c(v),g{0,0,0,0,0},e(0){} d R()const{return (fabs(g[0])+fabs(g[1])+fabs(g[2])+fabs(g[3])+fabs(g[4])+e)*W;} d lo()const{return c-R()-U*(fabs(c)+R());} d hi()const{return c+R()+U*(fabs(c)+R());} };
static A mk(d lo,d hi,int i){A a; a.c=.5*(lo+hi); a.g[i]=.5*(hi-lo)*W+U*(fabs(lo)+fabs(hi)); return a;}
static inline A operator+(const A&a,const A&b){A r; r.c=a.c+b.c; d m=fabs(a.c)+fabs(b.c); for(int i=0;i<NS;i++){r.g[i]=a.g[i]+b.g[i]; m+=fabs(a.g[i])+fabs(b.g[i]);} r.e=(a.e+b.e+U*m)*W; return r;}
static inline A operator-(const A&a){A r=a; r.c=-r.c; for(int i=0;i<NS;i++)r.g[i]=-r.g[i]; return r;}
static inline A operator-(const A&a,const A&b){return a+(-b);}
static inline A operator*(const A&a,const A&b){A r; r.c=a.c*b.c; d m=fabs(r.c),q=0,c2=0,ra=0,rb=0; 
  for(int i=0;i<NS;i++){r.g[i]=a.c*b.g[i]+b.c*a.g[i]; m+=fabs(a.c*b.g[i])+fabs(b.c*a.g[i]); ra+=fabs(a.g[i]); rb+=fabs(b.g[i]); d s=a.g[i]*b.g[i]; c2+=s; q+=fabs(s);}
  // diagonal terms g_i h_i xi^2, xi^2 in [0,1]: centre 1/2, radius 1/2
  r.c+=.5*c2; r.e=(ra*rb-q+.5*q+fabs(a.c)*b.e+fabs(b.c)*a.e+ra*b.e+rb*a.e+a.e*b.e)*W+8*U*(m+ra*rb+q); if(r.e<0)r.e=0; return r;}
static inline A operator*(d s,const A&a){A r; r.c=s*a.c; d m=fabs(r.c); for(int i=0;i<NS;i++){r.g[i]=s*a.g[i]; m+=fabs(r.g[i]);} r.e=(fabs(s)*a.e+U*m)*W; return r;}
static inline A sq(const A&a){return a*a;}
// f(c+x), |x|<=R : f(c)+f'(c)x+err, err<= max|f''| R^2/2
static A lin(const A&a,d f,d f1,d f2){A x=a; x.c=0; A r=f1*x; r.c=f; r.e=(r.e+.5*f2*a.R()*a.R())*W+4*U*(fabs(f)+fabs(f1)*a.R()); return r;}
static bool bad=false;
static A inv(const A&a){d l=a.lo(),h=a.hi(); if(l<=0&&h>=0){bad=true;return A(0);} d m=std::min(fabs(l),fabs(h)); return lin(a,1/a.c,-1/(a.c*a.c),2/(m*m*m)*W);}
static A sqr(const A&a){d l=a.lo(); if(l<=0){bad=true;return A(0);} d s=sqrt(a.c); return lin(a,s,.5/s,.25/(l*sqrt(l))*W);}
static A Cos(const A&a){return lin(a,cos(a.c),-sin(a.c),1);} static A Sin(const A&a){return lin(a,sin(a.c),cos(a.c),1);}

// Scaled variables: eps=E/d (chart 1: d=1; chart 2: E=1, d=1/eps).  b,X,H are multiplied by d.  See FAMILY_SPHERES.md, Section 2.
inline A cst(const A&,d v){return A(v);} inline d cst(const d&,d v){return v;}
inline d lo_(const A&a){return a.lo();} inline d lo_(const d&a){return a;}
inline d Cos(d x){return cos(x);} inline d Sin(d x){return sin(x);} inline d inv(d x){return 1/x;} inline d sqr(d x){return sqrt(x);} inline d sq(d x){return x*x;}
static A third(const A&a){A r=(1./3)*a; r.e+=1e-15*fabs(r.c); return r;}
template<class S> struct Par{S E,d,k2,c,g,a,b,dd,w,ad,bw1,bw2,HD[5],h0p,K[3]; int mid;};   // HD: h0,g_c2,g_s2,g_c4,g_s4 (H_D=h0+d g)
// product of trig polynomials {1,c2,s2,c4,s4}: used only for degree 2 x degree 2
template<class S> static void mul22(const S*x,const S*y,S*z){ // x,y on {1,c2,s2}
  z[0]=x[0]*y[0]+.5*(x[1]*y[1]+x[2]*y[2]); z[1]=x[0]*y[1]+x[1]*y[0]; z[2]=x[0]*y[2]+x[2]*y[0]; z[3]=.5*(x[1]*y[1]-x[2]*y[2]); z[4]=.5*(x[1]*y[2]+x[2]*y[1]);}
static d mag(const A&a){return fabs(a.c);} static d mag(d a){return fabs(a);}
// q: k (null slice, mid=0) or kappa=sqrt(1-k^2) (mid slice, mid=1)
template<class S> static Par<S> par(S E,S dl,S q,int mid,int ch2){ Par<S> p; p.E=E;p.d=dl;p.mid=mid; S one=cst(E,1.),E2=sq(E),d2=sq(dl),k2=mid?one-sq(q):sq(q); p.k2=k2;
  S G=d2*k2+4*E2; p.g=inv(G); S f=sqr(.25*(G*inv(d2+E2))); p.c=mid?q*f:sqr(one-k2)*f; S cg=p.c*p.g;
  if(mid){p.a=cst(E,.5);p.b=2*(cg*(dl*E));p.dd=2*(cg*E2);} else {p.a=.5*(one+q);p.b=(cg*(dl*E))*(q+2*one);p.dd=cg*(2*E2-d2*q);}
  p.ad=p.a*dl; S w2=E2+sq(p.ad); p.w=sqr(w2); S iw=inv(w2); p.bw1=(p.b*p.ad+p.dd*E)*iw; p.bw2=(p.dd*p.ad-p.b*E)*iw; // W=1+d(bw1 c2+bw2 s2)
  // H_D: 4 cr h0+4 d cr g+cp g' = -d u^2+(E+d c c2)u'/2
  S cr[3]={p.a,p.b,p.dd},c1[3]={E,dl*p.dd,-(dl*p.b)},u[3]={p.a,p.b,p.dd-p.c},s[3]={E,dl*p.c,cst(E,0.)},up[3]={cst(E,0.),u[2],-u[1]},z1[5],z2[5]; mul22(u,u,z1); mul22(s,up,z2);
  S M[5][6]; for(auto&r:M)for(auto&v:r)v=cst(E,0.); for(int i=0;i<5;i++)M[i][5]=z2[i]-dl*z1[i]; for(int i=0;i<3;i++)M[i][0]=ch2?4*(dl*cr[i]):4*cr[i];
  for(int j=1;j<5;j++){int m=j<3?2:4; bool sn=(j==2||j==4); // g=cos m or sin m ; 4d cr g + cp g'
    // write g=e, g'=m e~ ; use product with modes; modes 6 cancel identically
    S al0=4*(dl*cr[0]),al1=4*(dl*cr[1]),al2=4*(dl*cr[2]); d mm=m; S b0=mm*c1[0],b1=mm*c1[1],b2=mm*c1[2]; // g'=+b*cos for sin, -b*sin for cos
    int I=m==2?1:3; if(!sn){M[I][j]=M[I][j]+al0; M[I+1][j]=M[I+1][j]-b0;} else {M[I+1][j]=M[I+1][j]+al0; M[I][j]=M[I][j]+b0;}
    if(m==2){ if(!sn){ // (al1 c2+al2 s2)c2-(b1 c2+b2 s2)s2
        M[0][j]=M[0][j]+.5*(al1-b2); M[3][j]=M[3][j]+.5*(al1+b2); M[4][j]=M[4][j]+.5*(al2-b1);}
      else { M[0][j]=M[0][j]+.5*(al2+b1); M[3][j]=M[3][j]+.5*(b1-al2); M[4][j]=M[4][j]+.5*(al1+b2);} }
    else { // cos4: c2c4->c2/2, s2c4->-s2/2, c2s4->s2/2, s2s4->c2/2 (mode 6 part cancels)
      if(!sn){M[1][j]=M[1][j]+.5*(al1-b2); M[2][j]=M[2][j]-.5*(al2+b1);} else {M[1][j]=M[1][j]+.5*(al2+b1); M[2][j]=M[2][j]+.5*(al1-b2);} } }
  if(ch2){ // chart 2 (E=1): h0=d h0', mean equation divided by d (mean of E g' and of E u'/2 vanish identically)
    S o=cst(E,0.); M[0][0]=4*p.a; M[0][1]=.5*(4*p.b-2*(-p.b)); M[0][2]=.5*(4*p.dd+2*p.dd); M[0][3]=o;M[0][4]=o; M[0][5]=.5*(p.c*(up[1]*.5))*2.-z1[0]; }
  for(int c=0;c<5;c++){int r=c; for(int i=c;i<5;i++)if(mag(M[i][c])>mag(M[r][c]))r=i; for(int j=0;j<6;j++)std::swap(M[c][j],M[r][j]); S v=inv(M[c][c]); for(int j=c;j<6;j++)M[c][j]=M[c][j]*v;
    for(int i=0;i<5;i++)if(i!=c){S f=M[i][c]; for(int j=c+1;j<6;j++)M[i][j]=M[i][j]-f*M[c][j];}}
  for(int i=0;i<5;i++)p.HD[i]=M[i][5]; p.h0p=p.HD[0]; if(ch2)p.HD[0]=dl*p.h0p;
  // H2=d(K0+d K), 2 cr K0+2 d cr K+(E+d c1)K'=-2u, K=K1 c2+K2 s2
  S k[3][4]; for(int i=0;i<3;i++){k[i][0]=2*cr[i];k[i][3]=-2*u[i];} S c1c=dl*p.dd,c1s=-(dl*p.b);
  k[0][1]=dl*cr[1]-c1s;k[0][2]=dl*cr[2]+c1c; k[1][1]=2*(dl*p.a);k[1][2]=2*E; k[2][1]=-(2*E);k[2][2]=2*(dl*p.a); // modes 4 cancel identically
  for(int c=0;c<3;c++){int r=c; for(int i=c;i<3;i++)if(mag(k[i][c])>mag(k[r][c]))r=i; for(int j=0;j<4;j++)std::swap(k[c][j],k[r][j]); S v=inv(k[c][c]); for(int j=c;j<4;j++)k[c][j]=k[c][j]*v; for(int i=0;i<3;i++)if(i!=c){S f=k[i][c]; for(int j=c+1;j<4;j++)k[i][j]=k[i][j]-f*k[c][j];}}
  for(int i=0;i<3;i++)p.K[i]=k[i][3]; return p;}
template<class S> struct T{S v,r,p;}; // value, rho d/drho, (1/d) d/dphi
template<class S> static T<S> operator+(const T<S>&a,const T<S>&b){return {a.v+b.v,a.r+b.r,a.p+b.p};}
template<class S> static T<S> operator-(const T<S>&a,const T<S>&b){return {a.v-b.v,a.r-b.r,a.p-b.p};}
template<class S> static T<S> operator*(const T<S>&a,const T<S>&b){return {a.v*b.v,a.r*b.v+a.v*b.r,a.p*b.v+a.v*b.p};}
template<class S> static T<S> mulS(const S&s,const T<S>&a){return {s*a.v,s*a.r,s*a.p};}
template<class S> static T<S> mulR(int n,const S*Rp,const T<S>&a){return {Rp[n]*a.v,Rp[n]*(a.r+cst(a.v,2.*n)*a.v),Rp[n]*a.p};} // times rho^(2n)
template<class S> static T<S> sq(const T<S>&a){return {sq(a.v),2*(a.v*a.r),2*(a.v*a.p)};}
// y=[sigma,h4,gamma_c2,gamma_s2,gamma_c4,...] (2+2nm entries), z=[h2,iota_c2,iota_s2]
template<class S> struct Geo{T<S> X,X1,br,bp,N; S db,u,tr,Rr,s0,cr,cp;};
template<class S> static Geo<S> geo(const Par<S>&p,const S*y,const S*y1,int nm,const S*z,S R,S ph){ Geo<S> G; S o=cst(R,0.),one=cst(R,1.); const S&dl=p.d; 
  std::vector<S> C(nm+3),Sn(nm+3); for(int n=0;n<nm+3;n++){C[n]=Cos(cst(R,2.*n)*ph);Sn[n]=Sin(cst(R,2.*n)*ph);} S c2=C[1],s2=Sn[1]; S Rp[4]={one,R,sq(R),R*sq(R)}; S r0=one-R;
  S cr=p.a+p.b*c2+p.dd*s2,crp=2*(p.dd*c2-p.b*s2),c1=p.dd*c2-p.b*s2,c1p=-2*(p.dd*s2+p.b*c2),cp=p.E+dl*c1,cpp=c1p; // cpp=cp'/d
  S uc=p.dd-p.c,u=p.a+p.b*c2+uc*s2,up=2*(uc*c2-p.b*s2);
  S W=one+dl*(p.bw1*c2+p.bw2*s2),Wp=2*(p.bw2*c2-p.bw1*s2),Wpp=-4*(p.bw1*c2+p.bw2*s2); T<S> Wt{W,o,Wp}; // Wpp=(W_phi)'
  S iw=inv(sq(p.E)+sq(p.ad)); T<S> crT{cr,o,o},P{sq(dl*cr)+sq(cp),o,2*(dl*(cr*crp))+2*(cp*cpp)}; (void)crT;
  auto ser=[&](const S*g,int m,S*q){for(int i=0;i<4;i++)q[i]=o; for(int n=1;n<=m;n++){d wn=2*n; const S&a=g[2*n-2],&b=g[2*n-1]; S f=a*C[n]+b*Sn[n],h=b*C[n]-a*Sn[n]; q[0]=q[0]+f;q[1]=q[1]+wn*h;q[2]=q[2]-(wn*wn)*f;q[3]=q[3]-(wn*wn*wn)*h;}};
  S h[4]; ser(p.HD+1,2,h); S d2=sq(dl); S iot[4]; ser(z+1,1,iot);
  auto XY=[&](const S*yy,T<S>&X,S*gm){ser(yy+2,nm,gm); X=mulS(yy[1]*(4*(p.a*iw)),Wt*P); S v=4*(d2*(cr*gm[0]))+dl*(cp*gm[1]); X.v=X.v+v; X.p=X.p+4*(dl*(crp*gm[0]+cr*gm[1]))+dl*(cpp*gm[1])+cp*gm[2];};
  S gm[4],gt[4]; T<S> X4,X4b; XY(y,X4,gm); XY(y1,X4b,gt); const S&sg=y[0];
  // H = rho^4 H4 + r0 rho^2 H2
  T<S> H4{sg*(p.HD[0]+dl*h[0])+y[1]*sq(W)+d2*gm[0],o,sg*h[1]+2*(y[1]*(W*Wp))+dl*gm[1]};
  T<S> H2{z[0]*W+d2*iot[0],o,z[0]*Wp+dl*iot[1]};
  S H4pp=sg*h[2]+2*(y[1]*(dl*sq(Wp)+W*Wpp))+dl*gm[2], H2pp=z[0]*Wpp+dl*iot[2]; // (H_phi)'
  T<S> K4{dl*H4.p,o,H4pp},K2{dl*H2.p,o,H2pp};
  T<S> X2=mulS(2*(z[0]*(p.a*iw)),P); X2.v=X2.v+2*(d2*(cr*iot[0]))+dl*(cp*iot[1]); X2.p=X2.p+2*(dl*(crp*iot[0]+cr*iot[1]))+dl*(cpp*iot[1])+cp*iot[2];
  T<S> uT{dl*u,o,up},sT{p.E+dl*(p.c*c2),o,-2*(p.c*s2)};
  T<S> X=mulR(2,Rp,X4)+mulR(1,Rp,mulS(r0,X2+mulS(2*sg,uT))); X.v=X.v+dl*(sg*sq(r0)); G.X=X; G.X1=X4b;
  // b_r=rho br, b_phi=rho bp
  G.br=mulR(1,Rp,mulS(cst(R,4.),H4)); T<S> t{2*(r0*H2.v),o,2*(r0*H2.p)}; G.br=G.br+t;
  G.bp=mulR(1,Rp,K4-mulS(sg,sT)); T<S> t2{r0*K2.v,o,r0*K2.p}; G.bp=G.bp+t2;
  G.N=mulR(1,Rp,sq(G.br)+sq(G.bp)); G.db=R*(16*H4.v+dl*H4pp+2*(sg*(dl*(p.c*s2))))+r0*(4*H2.v+dl*H2pp);
  G.u=u;G.tr=2*p.a;G.Rr=r0+R*u;G.s0=sg;G.cr=cr;G.cp=cp; return G;}
template<class S> static S dC(const Geo<S>&G,const T<S>&f){return G.cr*f.r+G.cp*f.p;}
template<class S> static S dB(const Geo<S>&G,const S&dl,const T<S>&f){return G.br.v*f.r+dl*(G.bp.v*f.p);}
// null homogeneous condition; out: sg*X, sg*F, and scale
template<class S> static void condN(const Par<S>&p,int start,d sg,S lam,const d*Y0,const d*Y1,int nm,S ph,S*out){ int n=2+2*nm; std::vector<S> y(n),y1(n); S one=cst(lam,1.),m=one-lam; S z[3]={cst(lam,0.),cst(lam,0.),cst(lam,0.)};
  for(int i=0;i<n;i++){y1[i]=cst(lam,Y1[i]); y[i]=start?(i==0?one:lam*Y1[i]):m*Y0[i]+lam*Y1[i];} 
  Geo<S> G=geo(p,y.data(),y1.data(),nm,z,one,ph); T<S> X=start?G.X1:G.X; X.r=4*X.v; G.N.r=6*G.N.v; S last=(4*(p.d*(G.u*y[0]))-G.db)*sq(X.v); if(start)last=lam*last;
  S w=(one+.5*G.tr)*(G.N.v*X.v); out[0]=sg*X.v; out[1]=sg*(w+X.v*dC(G,G.N)-G.N.v*dC(G,X)+last); out[2]=sg*w;out[3]=sq(X.v);}
static inline A operator*(const A&a,d s){return s*a;}
// general surface; out: Er, Q, L^2, Delta, scales
template<class S> static void condG(const Par<S>&p,const S*y,int nm,const S*z,S R,S ph,S*out){ Geo<S> G=geo(p,y,y,nm,z,R,ph); S one=cst(R,1.),o=cst(R,0.); T<S> D{one-R,o,o}; 
  if(p.mid){S c2=Cos(2*ph),s2=Sin(2*ph); S h=p.c*(p.k2*p.g); S Rp[2]={one,R}; T<S> D2{cst(R,.25)-sq(p.b)-sq(p.dd)+p.d*(h*(p.E*c2-p.d*s2)),o,-2*(h*(p.E*s2+p.d*c2))}; D=D+mulR(1,Rp,D2);}
  const T<S>&X=G.X,&N=G.N; T<S> L=sq(X)+D*N; S bX=dB(G,p.d,X),CN=dC(G,N),CX=dC(G,X),CL=dC(G,L),bL=dB(G,p.d,L);
  S dV=bX+X.v*G.db-CN-G.tr*N.v, VL=X.v*bL-N.v*CL, dU=CX+G.tr*X.v+dB(G,p.d,D)+D.v*G.db, UL=X.v*CL+D.v*bL;
  S t1=2*(p.d*(G.Rr*(y[0]*(X.v*L.v)))),t2=.5*(N.v*L.v); S Er=t1+t2-.5*(L.v*dV-.5*VL), Es=.5*UL-L.v*dU; out[0]=Er; out[1]=D.v*sq(Er)-X.v*(Er*Es)-.25*(N.v*sq(Es)); out[2]=L.v; out[3]=D.v; out[4]=t1;out[5]=t2;out[6]=X.v;}

// standard cap H=H_D+r0 H2, X=r0^2. Region A: r0=1-R, |x|^2=R (scaled variables).  out as condG (out[6]=X)
template<class S> static void finish(const S&t1,const S&N,const S&G,const S&X,const S&Dv,const S&dV,const S&VL,const S&dU,const S&UL,S*out){
  S t2=.5*(N*G),Er=t1+t2-.5*(G*dV-.5*VL),Es=.5*UL-G*dU; out[0]=Er;out[1]=Dv*sq(Er)-X*(Er*Es)-.25*(N*sq(Es));out[2]=G;out[3]=Dv;out[4]=t1;out[5]=t2;out[6]=X;}
template<class S> struct Ang{S c2,s2,c4,s4,cr,c1,u,s,K,Kp,Kpp,g,gp,gpp,D2,D2p;};
template<class S> static Ang<S> ang(const Par<S>&p,S ph){Ang<S> a; a.c2=Cos(2*ph);a.s2=Sin(2*ph);a.c4=Cos(4*ph);a.s4=Sin(4*ph); a.cr=p.a+p.b*a.c2+p.dd*a.s2;a.c1=p.dd*a.c2-p.b*a.s2;a.u=p.a+p.b*a.c2+(p.dd-p.c)*a.s2;a.s=p.E+p.d*(p.c*a.c2);
  a.K=p.K[1]*a.c2+p.K[2]*a.s2;a.Kp=2*(p.K[2]*a.c2-p.K[1]*a.s2);a.Kpp=-4*a.K; S f=p.HD[1]*a.c2+p.HD[2]*a.s2,h=p.HD[3]*a.c4+p.HD[4]*a.s4; a.g=f+h;a.gp=2*(p.HD[2]*a.c2-p.HD[1]*a.s2)+4*(p.HD[4]*a.c4-p.HD[3]*a.s4);a.gpp=-4*f-16*h;
  if(p.mid){S q=p.c*(p.k2*p.g); a.D2=cst(ph,.25)-sq(p.b)-sq(p.dd)+p.d*(q*(p.E*a.c2-p.d*a.s2));a.D2p=-2*(q*(p.E*a.s2+p.d*a.c2));} else a.D2=a.D2p=cst(ph,0.); return a;}
template<class S> static void capA(const Par<S>&p,S R,S ph,S*out){ Ang<S> a=ang(p,ph); S o=cst(R,0.),r0=cst(R,1.)-R; const S&dl=p.d; S cp=p.E+dl*a.c1,tr=2*p.a;
  S H4=p.HD[0]+dl*a.g,H2=dl*(p.K[0]+dl*a.K); // b_r/rho, b_phi/rho
  T<S> br{4*(R*H4)+2*(r0*H2),8*(R*H4),4*(R*a.gp)+2*(dl*(r0*a.Kp))}, bp{R*(dl*a.gp-a.s)+r0*(sq(dl)*a.Kp),2*(R*(dl*a.gp-a.s)),R*(a.gpp+2*(p.c*a.s2))+dl*(r0*a.Kpp)};
  T<S> N=sq(br)+sq(bp); N=T<S>{R*N.v,R*(N.r+2*N.v),R*N.p}; S db=R*(16*H4+dl*a.gpp+2*(dl*(p.c*a.s2)))+r0*(4*H2+sq(dl)*a.Kpp);
  if(!p.mid){ // null slice: Delta=r0, L^2=r0 G', Er=r0 Er', Es=r0^2 Es', Q=r0^3 Q'
    T<S> G=N; G.v=G.v+sq(dl)*(r0*sq(r0)); auto dC=[&](const T<S>&f){return a.cr*f.r+cp*f.p;}; auto dB=[&](const T<S>&f){return br.v*f.r+dl*(bp.v*f.p);}; S X=dl*sq(r0),Xh=dl*r0,CN=dC(N),bN=dB(N);
    S t1=2*(dl*((r0+R*a.u)*(X*G.v))),t2=.5*(N.v*G.v),Er=t1+t2-.5*(G.v*(X*db-CN-tr*N.v)-.5*(X*bN-N.v*CN)),Es=.5*(Xh*CN+bN)-G.v*(Xh*tr+db);
    out[0]=Er;out[1]=sq(Er)-X*(Er*Es)-.25*(r0*(N.v*sq(Es)));out[2]=G.v;out[3]=cst(R,1.);out[4]=t1;out[5]=t2;out[6]=X;return;}
  S X=dl*sq(r0); T<S> D{r0+R*a.D2,2*(R*a.D2),R*a.D2p}; T<S> G=D*N; G.v=G.v+sq(X); auto dC=[&](const T<S>&f){return a.cr*f.r+cp*f.p;}; auto dB=[&](const T<S>&f){return br.v*f.r+dl*(bp.v*f.p);};
  S CN=dC(N),CG=dC(G),bG=dB(G); finish<S>(2*(dl*((r0+R*a.u)*(X*G.v))),N.v,G.v,X,D.v,X*db-CN-tr*N.v,X*bG-N.v*CG,tr*X+dB(D)+D.v*db,X*CG+D.v*bG,out);}
// Region B (chart 2 only): r0=1, |x|=rho, T=eps rho^3=tan(om), everything multiplied by powers of m=cos(om)
template<class S> static void capB(const Par<S>&p,S rho,S om,S ph,S*out){ Ang<S> a=ang(p,ph); S R=sq(rho),m=Cos(om),so=Sin(om),one=cst(R,1.); const S&dl=p.d; S cp=one+dl*a.c1,tr=2*p.a,H4=p.h0p+a.g,H2=p.K[0]+dl*a.K; S mr=m*rho;
  T<S> b1{mr*(2*H2+4*(R*H4)),mr*(2*H2+12*(R*H4)),2*(mr*a.Kp)+4*(so*a.gp)}, b2{mr*(dl*a.Kp+R*a.gp)-so*a.s,mr*(dl*a.Kp+3*(R*a.gp))-3*(so*a.s),mr*a.Kpp+so*(a.gpp+2*(p.c*a.s2))};
  T<S> N=sq(b1)+sq(b2); S db=4*H2+dl*a.Kpp+R*(16*H4+a.gpp+2*(p.c*a.s2)); T<S> D{one+R*a.D2,2*(R*a.D2),R*a.D2p}; T<S> G=D*N; G.v=G.v+sq(m); S br=m*(2*H2+4*(R*H4)),bd=m*(dl*(dl*a.Kp)+R*(dl*a.gp)-R*a.s);
  auto dC=[&](const T<S>&f){return a.cr*f.r+cp*f.p;}; auto dB=[&](const T<S>&f){return br*f.r+bd*f.p;}; S CN=dC(N),CG=dC(G),bG=dB(G);
  finish<S>(2*(sq(m)*((one+R*a.u)*G.v)),N.v,G.v,m,D.v,sq(m)*db-CN-tr*N.v,m*bG-N.v*CG,m*tr+dB(D)+D.v*(m*db),m*CG+D.v*bG,out);}
template<class Fn> static bool cover3(Fn f,d*lo,d*hi,int dep,long&cnt,long maxc,d*out){cnt++; d low; if(cnt>maxc){out[2]=-9;return false;} if(f(lo,hi,low))return true; if(dep==0){out[0]=lo[0];out[1]=lo[1];out[2]=low;return false;}
  for(int q=0;q<8;q++){d l[3],h[3]; for(int i=0;i<3;i++){d m=.5*(lo[i]+hi[i]); l[i]=(q>>i&1)?m:lo[i];h[i]=(q>>i&1)?hi[i]:m;} if(!cover3(f,l,h,dep-1,cnt,maxc,out))return false;} return true;}
template<class Fn> static bool cover(Fn f,d a0,d a1,d b0,d b1,int dep,long&cnt,long maxc,d*out){ cnt++; d low; if(cnt>maxc){out[2]=-9;return false;} if(f(a0,a1,b0,b1,low))return true; if(dep==0){out[0]=.5*(a0+a1);out[1]=.5*(b0+b1);out[2]=low;return false;}
  d am=.5*(a0+a1),bm=.5*(b0+b1); return cover(f,a0,am,b0,bm,dep-1,cnt,maxc,out)&&cover(f,am,a1,b0,bm,dep-1,cnt,maxc,out)&&cover(f,a0,am,bm,b1,dep-1,cnt,maxc,out)&&cover(f,am,a1,bm,b1,dep-1,cnt,maxc,out);}
extern "C" { const d PI2=3.1415926535897936;
static Par<A> pbox(int chart,const d*bx,int mid){return chart==1?par<A>(mk(bx[0],bx[1],0),A(1.),mk(bx[2],bx[3],1),mid,chart==2):par<A>(A(1.),mk(bx[0],bx[1],0),mk(bx[2],bx[3],1),mid,chart==2);}
static Par<d> ppt(int chart,d e,d k,int mid){return chart==1?par<d>(e,1.,k,mid,0):par<d>(1.,e,k,mid,1);}
int segN(int chart,const d*bx,int start,d sg,const d*Y0,const d*Y1,int nm,long maxc,d*out){ bad=false; Par<A> p=pbox(chart,bx,0); if(bad)return -1; long c=0; int n=2*nm+4;
  for(int i=0;i<n;i++) if(!cover([&](d a,d b,d q,d r,d&l){A o[4]; bad=false; condN<A>(p,start,sg,mk(a,b,2),Y0,Y1,nm,mk(q,r,3),o); l=std::min(o[0].lo(),o[1].lo()); return !bad&&l>0;},0,1,PI2*i/n,PI2*(i+1)/n,10,c,maxc,out)){out[3]=c;return 0;} out[3]=c; return 1;}
static int segR(int chart,const d*bx,int start,d sg,const d*Y0,const d*Y1,int nm,long maxc,int dep,d*out,d*tot){ int r=segN(chart,bx,start,sg,Y0,Y1,nm,dep?maxc:10*maxc,out); tot[0]+=out[3]; tot[1]+=1; if(r==1)return 1; if(dep==0)return 0;
  for(int q=0;q<4;q++){d m0=.5*(bx[0]+bx[1]),m1=.5*(bx[2]+bx[3]); d b[4]={q&1?m0:bx[0],q&1?bx[1]:m0,q&2?m1:bx[2],q&2?bx[3]:m1}; if(segR(chart,b,start,sg,Y0,Y1,nm,maxc,dep-1,out,tot)!=1)return 0;} return 1;}
int segAD(int chart,const d*bx,int start,d sg,const d*Y0,const d*Y1,int nm,long maxc,int dep,d*out,d*tot){tot[0]=tot[1]=0; return segR(chart,bx,start,sg,Y0,Y1,nm,maxc,dep,out,tot);}
int capG(int chart,const d*bx,int mid,const d*y,int nm,const d*z,long maxc,d*out){ bad=false; Par<A> p=pbox(chart,bx,mid); if(bad)return -1; long c=0; std::vector<A> Y; for(int i=0;i<2+2*nm;i++)Y.push_back(A(y[i])); A Z[3]={A(z[0]),A(z[1]),A(z[2])};
  for(int i=0;i<16;i++)for(int j=0;j<16;j++) if(!cover([&](d a,d b,d q,d r,d&l){A o[7]; bad=false; condG<A>(p,Y.data(),nm,Z,mk(a,b,2),mk(q,r,3),o); l=std::min(std::min(o[0].lo(),o[1].lo()),std::min(o[2].lo(),b>=1?1.:o[3].lo())); return !bad&&l>0;},i/16.,(i+1)/16.,PI2*j/16,PI2*(j+1)/16,7,c,maxc,out)){out[3]=c;return 0;} out[3]=c; return 1;}
// mid slice, homogeneous explicit path sigma=sin th, h4=cos th*sc, th in [0,pi], R=1
int pathG(int chart,const d*bx,d sc,long maxc,d*out){ bad=false; Par<A> p=pbox(chart,bx,1); if(bad)return -1; long c=0; A Z[3]={A(0.),A(0.),A(0.)};
  for(int i=0;i<32;i++)for(int j=0;j<8;j++) if(!cover([&](d a,d b,d q,d r,d&l){A o[7]; bad=false; A th=mk(a,b,2); A Y[2]={Sin(th),sc*Cos(th)}; condG<A>(p,Y,0,Z,A(1.),mk(q,r,3),o); l=std::min(std::min(o[0].lo(),o[1].lo()),std::min(o[2].lo(),o[3].lo())); return !bad&&l>0;},PI2*i/32,PI2*(i+1)/32,PI2*j/8,PI2*(j+1)/8,7,c,maxc,out)){out[3]=c;return 0;} out[3]=c; return 1;}
int stdcap(int chart,const d*bx,int mid,long maxc,d*out){ bad=false; Par<A> p=pbox(chart,bx,mid); if(bad)return -1; long c=0; auto ok=[&](A*o,bool dz,d&l){l=std::min(std::min(o[0].lo(),o[1].lo()),std::min(o[2].lo(),dz?1.:o[3].lo())); return !bad&&l>0;}; 
  d R0=chart==1?0:.5; if(chart==2){ for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=0;k<4;k++){d lo[3]={i/4.,PI2/2*j/4,PI2*k/4},hi[3]={(i+1)/4.,PI2/2*(j+1)/4,PI2*(k+1)/4};
    if(!cover3([&](d*a,d*b,d&l){A o[7];bad=false;capB<A>(p,mk(a[0],b[0],2),mk(a[1],b[1],3),mk(a[2],b[2],4),o);return ok(o,false,l);},lo,hi,6,c,maxc,out)){out[3]=-c;return 0;}}}
  for(int i=0;i<16;i++)for(int j=0;j<16;j++) if(!cover([&](d a,d b,d q,d r,d&l){A o[7];bad=false;capA<A>(p,mk(a,b,2),mk(q,r,4),o);return ok(o,b>=1&&!mid,l);},R0+(1-R0)*i/16,R0+(1-R0)*(i+1)/16,PI2*j/16,PI2*(j+1)/16,7,c,maxc,out)){out[3]=c;return 0;} out[3]=c; return 1;}
void fcap(int chart,d e,d k,int mid,int reg,int np,const d*x,const d*om,const d*ph,d*o){Par<d> p=ppt(chart,e,k,mid); for(int i=0;i<np;i++){if(reg==0)capA<d>(p,x[i],ph[i],o+7*i);else capB<d>(p,x[i],om[i],ph[i],o+7*i);}}
// enclosure test: returns 1 if all sampled double values lie inside the affine enclosures of the box
int enc(int chart,int mid,const d*bx,const d*fr,int which,const d*Y0,const d*Y1,int nm,d*w){ bad=false; Par<A> P=pbox(chart,bx,mid); auto at=[&](int i){return bx[2*i]+fr[i]*(bx[2*i+1]-bx[2*i]);}; Par<d> q=ppt(chart,at(0),at(1),mid); A o[7]; d v[7]; int n=2; A a2=mk(bx[4],bx[5],2),a3=mk(bx[6],bx[7],3),a4=mk(bx[8],bx[9],4);
  if(which==0){condN<A>(P,0,1,a2,Y0,Y1,nm,a4,o);condN<d>(q,0,1,at(2),Y0,Y1,nm,at(4),v);} else if(which==1){capA<A>(P,a2,a4,o);capA<d>(q,at(2),at(4),v);n=4;} else if(which==2){capB<A>(P,a2,a3,a4,o);capB<d>(q,at(2),at(3),at(4),v);n=4;}
  else {A Z[3]={A(0.),A(0.),A(0.)};d z[3]={0,0,0};A Y[2]={Sin(a2),Cos(a2)};d y[2]={sin(at(2)),cos(at(2))};condG<A>(P,Y,0,Z,A(1.),a4,o);condG<d>(q,y,0,z,1.,at(4),v);n=4;}
  if(bad)return 2; int ok=1; w[0]=0; for(int i=0;i<n;i++){ if(!(o[i].lo()<=v[i]&&v[i]<=o[i].hi()))ok=0; w[0]=std::max(w[0],fabs(v[i]-o[i].c)/(o[i].R()+1e-300));} return ok;}
// floating-point evaluation on grids for the optimiser
void fN(int chart,d e,d k,int start,d sg,d lam,const d*Y0,const d*Y1,int nm,int np,const d*ph,d*o){Par<d> p=ppt(chart,e,k,0); for(int i=0;i<np;i++)condN<d>(p,start,sg,lam,Y0,Y1,nm,ph[i],o+4*i);}
void fG(int chart,d e,d k,int mid,const d*y,int nm,const d*z,int np,const d*R,const d*ph,d*o){Par<d> p=ppt(chart,e,k,mid); for(int i=0;i<np;i++)condG<d>(p,y,nm,z,R[i],ph[i],o+7*i);}
void info(int chart,d e,d k,int mid,d*o){Par<d> p=ppt(chart,e,k,mid); d v[]={p.c,p.a,p.b,p.dd,p.w,p.HD[0],p.HD[1],p.HD[2],p.HD[3],p.HD[4]}; for(int i=0;i<10;i++)o[i]=v[i]; for(int i=0;i<3;i++)o[10+i]=p.K[i];}
}
