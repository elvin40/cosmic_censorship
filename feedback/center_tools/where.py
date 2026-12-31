"""Where the outer width grows in phase 1 (two.py). usage name:ref lam"""
from two import *
for a in sys.argv[1].split(','):
    nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); h=H2(o,float(sys.argv[2])); q=K2(h); tf=tfront(o); r=wid2(h,q,1e-5,lambda x:1+0*np.asarray(x)); m=r['mx']; J=np.linspace(0,h.n,25).astype(int); print(a,'t-t0  ',' '.join('%6.2f'%(h.t[j]-h.t[0]) for j in J)); print('   growth',' '.join('%6.2f'%m[min(j,len(m)-1)] for j in J)); print('   x_f   ',' '.join('%6.3f'%o.xf[j] for j in J)); print('   x_g   ',' '.join('%6.3f'%o.xg[j] for j in J)); print('   max|theta-sgn| at C: theta(1)',' '.join('%6.2f'%o.F['th'][j,-1] for j in J)); print('   |tau_V|(1)',' '.join('%6.0e'%abs(o.F['tV'][j,-1]) for j in J),flush=True)
