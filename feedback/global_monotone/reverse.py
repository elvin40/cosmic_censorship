"""Strong field. Outer pulse J=pulse(.4,.6), inner pulse I=pulse(.1,.3) of phi_v. For fixed e: threshold amplitude s of s*J (+ e*I in the same field | - e*I same field | e*I in an independent field).
R = end of the regular interval, T = first trapped amplitude, first singular ray inside [0,.66]."""
from nf import *
I=lambda v:pulse(v,.1,.3);J=lambda v:pulse(v,.4,.6)
M=dict(same=lambda e:(lambda s,v:[s*J(v)+e*I(v)]),opposite=lambda e:(lambda s,v:[s*J(v)-e*I(v)]),independent=lambda e:(lambda s,v:[s*J(v),e*I(v)]))
for e in (0.,.02,.05,.1,.2,.3):
    for nm in M:
        if e==0 and nm!='same': continue
        print('e=%.2f %-12s'%(e,nm),' '.join('N=%d: %.6f %.6f'%(N,*thr(M[nm](e),.66,N,.05,1.2)) for N in (401,801)),flush=True)
