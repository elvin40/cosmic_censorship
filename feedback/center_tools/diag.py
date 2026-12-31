"""Anatomy of the core kernels: where the maximum of |K_rho| lies, normalization m*_i, memory length, memory in t-s. usage: LAB=6 diag.py name:ref ..."""
from kern import *
def tfront(o): j=np.where((o.xf[:-1]>o.rc[:-1])&(o.xf[1:]<=o.rc[1:]))[0]; return o.t[j[0]] if len(j) else np.nan
if __name__=='__main__':
    for a in sys.argv[1:]:
        nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); q=KR(o); n=o.n; A=abs(q.Kc[:,q.N0:q.N0+n+1]); Kr=A.sum(1); Ke=abs(q.Kc[:,q.N0+n+1:]).sum(1); j=Kr.argmax(); I=o.I; row=np.arange(n+1); mi=o.F['m'][row,I]; mC=o.F['m'][:,-1]; rat=lambda j:(q.Kc[j,q.N0:q.N0+n+1]*mi[j]/mi); s=o.t; tf=tfront(o)
        mem=(A[j]*(s[j]-s)).sum()/Kr[j]; un=np.array([abs(rat(k)).sum() for k in range(n+1)]); jj=np.linspace(0,n,17).astype(int)
        print('%-7s H %.3f log(1/rho_c): min %.3f, at t0 %.3f | t_f-t0 %.3f | max|K_rho| %.3f at t-t_f %.2f, mean delay %.2f, signed sum %.3f | x_i/rho_c %.2f x_f/rho_c %.2f'%(a,o.H,-np.log(o.rc.min()),-np.log(o.rc[0]),tf-s[0],Kr[j],s[j]-tf,mem,q.Kc[j,q.N0:q.N0+n+1].sum(),o.xi[j]/o.rc[j],o.xf[j]/o.rc[j]),'| max|K_eta| %.3f at %.2f'%(Ke.max(),s[Ke.argmax()]-tf),'| without m*_i(s)/m*_i(t) (frame e^(-lam t)): max %.3f'%un.max(),flush=True)
        T=np.arange(-1.5,1.6,.25); J=[int(abs(s-tf-v).argmin()) for v in T]
        for l,v in (('t-t_f',s-tf),('K_rho',Kr),('K_rho unn',un),('m*_i/m*_C',mi/mC),('m*_i',mi/mi[0]),('rho*_i',o.rho[row,I]),('chi*_i',o.chi[row,I]),('eta*_i',o.eta[row,I]),('max|tau*|core/m*_i',np.array([np.nanmax(abs(o.F['tau'][k,:I[k]+1])) for k in row])/mi),('theta_i',o.F['th'][row,I]),('B_i/x_i',o.F['B'][row,I]/o.xi),('x_i/rc',o.xi/o.rc)): print('   %-20s'%l,' '.join('%8.3g'%v[k] for k in J))
