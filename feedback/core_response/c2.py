"""Is the core condition |dtau|<=beta w0 (x/x_i) m_i of FRONT_PASSAGE preserved?  L1 norm of the core rows at t0+H, by x/x_i, on two grids; weights q(x)=Q0+(1-Q0)x/x_i"""
from kern import *
for a in sys.argv[1:]:
    nm,g,ref=a.split(':'); o=G(nm,float(g),float(ref),START,gam=GAM); q=KR(o); r=widths(o,q,1e-5); x=r['xc']; print(a,'Q0',Q0,'n',o.n,'outer %.3f core %.3f at x/x_i %.4f'%(r['out'],r['cor'],x[r['core'].argmax()]),'| core row by x/x_i:',' '.join('%.3f:%.3f'%(x[i],r['core'][i]) for i in (0,1,2,4,8,16,32,64,100) if i<len(x)),flush=True)
