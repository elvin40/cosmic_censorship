/* smallest eigenvalue of diag(2g(s-L))+u c^T+c u^T-2s u u^T, by inertia of the rank-two change; at most one entry of d-m is negative */
double low(int n,const double*L,const double*u,const double*c,double g,double s){
  double b1=1e300,b2=1e300; for(int i=0;i<n;i++){double d=2*g*(s-L[i]); if(d<b1){b2=b1;b1=d;}else if(d<b2)b2=d;}
  double a=b2-400,b=b2; for(int k=0;k<42;k++){double m=.5*(a+b),r1=0,r2=0,r3=0; int neg=0; for(int i=0;i<n;i++){double D=1/(2*g*(s-L[i])-m); neg+=D<0; r1+=D*u[i]*u[i]; r2+=D*u[i]*c[i]; r3+=D*c[i]*c[i];}
    double q=r1*(2*s+r3)-(1+r2)*(1+r2); int ok=(neg==0&&q<0)||(neg==1&&q>0&&r1<0); if(ok)a=m; else b=m;} return a;}
