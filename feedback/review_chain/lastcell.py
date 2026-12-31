"""errprop.py uses max instead of min for the damping bound of the neighbor of the last U-cell. With the author's rule put into prop(), do the two recursions agree to rounding?"""
import rigor; from rigor import *
r=stageA(.71875,.03125,4.,4,lambda *a,**k:None); M0,Dp=supphic(); c=r[0][3]; s=.75; f=propagate(c,D,Dp*s,1e-20,0.,cap=.1); K=('h','q','ph','K','Ga','S3')
src=open(H0+'/rigor.py').read(); a=src.index('def prop('); b=src.index('def mytail('); ns=dict(vars(rigor)); code=src[a:b]; assert 'min(kl[0],kl[1])' in code; exec(code.replace('min(kl[0],kl[1])','max(kl[0],kl[1])'),ns)
for nm,p in (('correct rule (min)',prop),('rule of errprop.py (max)',ns['prop'])): e=p(c,Dp*s,1e-20); print(nm,'arb/author - 1: min %.2e max %.2e'%(min((e[k]/f[k]-1).min() for k in K),max((e[k]/f[k]-1).max() for k in K)))
