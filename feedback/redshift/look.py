import csv,glob
import search3 as S3, search2 as S2, search as S
from red import *
for F in sorted(glob.glob('s2_step_C_*.csv')):
    b,FL=F.split('_')[1],float(F.split('_')[3]);W=[[float(x) for x in l] for l in csv.reader(open(F))];a=np.array(W[-1][3:]);print(F,W[-1][:2]);print(np.round(a,3).tolist())
    for N in (700,1400,2800):
        r,B=S.basis(b,N);h=a@B;d=.01;x=q(r,h*(1-d));y=q(r,h*(1+d));L=np.log((1+d)/(1-d));k=(y[6]-x[6])/L;K=(x[6]+y[6])/2
        z=np.where(K>FL,k/np.expm1(2*K),9);i=np.nanargmin(z);print(N,'c %.4f at v=%.4f K %.3f kappa %.3f kappa/K %.3f'%(z[i],r[i],K[i],k[i],k[i]/K[i]),'arrived',x[1],y[1],x[0],y[0],'pk',x[4])
        if N==2800: w=slice(max(0,i-420),i+140,28);print(np.c_[r[w],h[w],K[w],k[w]].round(3))
