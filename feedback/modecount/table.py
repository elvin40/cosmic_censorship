"""Final table: condition Y=0 on the measured core curve (integer family nu+2 pi i j/log L, 3 terms), refined minima, against measured rates; rate-0 phase count and period step"""
import sys; sys.argv=['x','.12','0']
from predict import *; from nodes_n import N
ga={2:.33899,3:.23233,4:.17549,5:None}
for n,f in ((2,'s2r'),(3,'s3'),(4,'s4r'),(5,'s5e')):
    o=[]
    for lX in (0.,.12,.24):
        c=getcurve(f,lX); H=c['H']; s,Q=setup(c,on=False); L=np.arange(-.3,4.6,.01); e=np.array([sv((l-1)*H/L0,s,Q,H,3,False) for l in L]); i=np.where((e[1:-1]<e[:-2])&(e[1:-1]<e[2:])&(e[1:-1]<.4))[0]+1
        z=np.sqrt(3*c['U']*-c['V']); Z=np.trapezoid(z,c['t'])/(c['t'][-1]-c['t'][0]); o.append((L[i][::-1],Z,z))
        r=rates(Z,H); print(n,'lX',lX,'H %.3f mean Z %.3f Z/H %.3f sd/mean %.3f'%(H,Z,Z/H,z.std()/Z),'N(0)=%.2f'%N(Z,-H/L0),'determinant',L[i][::-1].round(2),'Bessel zeros',r[r>-.1].round(2))
        if lX==.12:
            m=np.array(D[n][1]); p=L[i][::-1][:len(m)]; b=r[:len(m)]; print('   meas-det',(m-p).round(2) if len(p)==len(m) else p,'H*mean %.2f'%(H*(m-p).mean() if len(p)==len(m) else np.nan),'| meas-Bessel',(m-b).round(2),'H*mean %.2f'%(H*(m-b).mean()))
            cc=Z/H; print('   period step 2H-step if two zeros per solution: %.3f; upper end 1+c log L = %.2f'%(4*H/(N(Z,-H/L0)-.25),1+cc*L0))
