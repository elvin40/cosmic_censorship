"""Nearest singularities in complex w=asinh(x/rho_c) at real times (AAA, tolerance 1e-9 and 1e-7; a pole counts if both runs give it within 0.03) of h, and the lens angle delta of the lens (al=0.1) through each: the largest admissible delta. usage: xsing.py names"""
from bg import *; from scipy.interpolate import AAA; import warnings; warnings.filterwarnings('ignore')
def poles(w,f,tol):
    r=AAA(w,f,rtol=tol,max_terms=60); p,z=r.poles(),r.residues(); m=(abs(z)>1e-6*abs(f).max())&(p.imag>1e-3); return p[m]
for nm in sys.argv[1:]:
    b=Bg(nm); tt,rc=b.rhoc(b.nt); o=[]; 
    for i in range(0,b.nt,b.nt//24):
        w=np.arcsinh(b.x/rc[i]); w1=w[-1]; f=b.X[i]-b.X[i,0]; p1,p2=poles(w,f,1e-9),poles(w,f,1e-7); p=np.array([z for z in p1 if len(p2) and abs(p2-z).min()<.03 and -.1<z.real<w1+.1])
        if len(p): d=abs(np.angle((p+.1)/(w1+.1-p))); j=d.argmin(); o.append((round(i/b.nt,3),round(float(d[j]),3),complex(np.round(p[j],3)),round(float(w1),2)))
        else: o.append((round(i/b.nt,3),None,None,round(float(w1),2)))
    v=[q[1] for q in o if q[1]]; print('==',nm,'largest admissible lens angle by phase (phase, delta, singularity in w, w(1)):',o,'\n   minimum over phases %.3f'%min(v),flush=True)
