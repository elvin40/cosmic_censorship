"""Where is m>0?  Largest x/rho_c with m<=0, over the half period, for the label rule x_g=max(zero of theta, gam*rho_c)."""
from resp import *
for a in sys.argv[2:]:
    for gam in (float(v) for v in sys.argv[1].split(',')):
        o=G(a,max(1.,gam),1,1,gam=gam); r=[]
        for j in range(o.n+1): k=np.arange(o.lo[j],o.K); m=o.F['m'][j,k]; z=np.where(m<=0)[0]; r.append(o.X[j,k[z[-1]]]/o.rc[j] if len(z) else 0.)
        r=np.array(r); b=r.argmax(); print(a,'gamma %.2f: largest x/rho_c with m<=0: %.2f at t=%.2f (x_f/rho_c %.2f, rho_c %.4f)'%(gam,r[b],o.t[b],o.xf[b]/o.rc[b],o.rc[b]),'| times with m<=0 beyond rho_c: %.2f'%((r>1).sum()*o.dt),flush=True)
