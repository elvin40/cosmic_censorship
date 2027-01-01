"""Positivity of m^* in the label l_t(psi)=0 on x>=x_i, size of c^=l_t(psi*) (difference of the two labels), and size of V between core and front. usage: LAB=6 outer.py name:ref ..."""
from quotker import *
def coef(o,ell):
    """beta(t)=l_t(psi*) in the units of the stored label"""
    b=np.zeros(o.n+1)
    for j in range(o.n+1):
        a=np.arange(o.lo[j],o.I[j]+1); x=o.X[j,a]; f=lambda y:o.F[y][j,a]; w=np.gradient(np.log(x)); g=(lambda t,m:(2*f('th')*t-f('a')*m)/x) if ell=='N' else (lambda t,m:t*np.sqrt(x)); u,v=g(f('tau'),f('m')),g(f('tV'),f('mV')); b[j]=(u*v*w).sum()/(v*v*w).sum()
    return b
if __name__=='__main__':
    for a in sys.argv[1:]:
        nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); s=o.t-tfront(o); F=o.F; n=o.n; print('%s H %.3f L %.3f'%(a,o.H,-np.log(o.rc.min())))
        for ell in 'NT':
            b=coef(o,ell); mn=np.zeros(n+1); mg=np.zeros(n+1)
            for j in range(n+1):
                k=np.arange(o.I[j],o.K); mh=F['m'][j,k]-b[j]*F['mV'][j,k]; mn[j]=(mh/F['m'][j,-1]).min()
                vc=np.nanmax(abs(F['tV'][j,o.lo[j]:o.I[j]+1])); mg[j]=b[j]*vc/F['m'][j,-1]
            J=[int(abs(s-v).argmin()) for v in np.linspace(s[0],s[-1],15)]
            print('  l=%s: min over t,x>=x_i of m^*/m*_C %.3f at t-t_f %.2f; m^*>0 on x>=x_i for %.0f%% of the times'%(ell,mn.min(),s[mn.argmin()],100*(mn>0).mean())); print('     t-t_f                 ',' '.join('%7.2f'%s[j] for j in J)); print('     min m^*/m*_C          ',' '.join('%7.2f'%mn[j] for j in J)); print('     c^ sup_core|tau_V|/m*_C',' '.join('%7.2f'%mg[j] for j in J))
        # V between core and front
        r=[]
        for j in range(n+1):
            k=np.arange(o.I[j],o.K); v=np.maximum(abs(F['tV'][j,k]),abs(F['mV'][j,k])); r.append((v.min()/np.nanmax(abs(F['tV'][j,o.lo[j]:o.I[j]+1])),o.X[j,k[v.argmin()]]))
        r=np.array(r); print('     min_{x>=x_i} max(|tau_V|,|m_V|)/sup_core|tau_V|:',' '.join('%.0e(x=%.2g)'%tuple(r[j]) for j in J),flush=True)
