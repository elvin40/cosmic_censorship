"""eps=2: the ingoing expansion of {D=R} changes sign before the foliation ends; fixed R, three resolutions. Also end of the foliation min_psi max D."""
from cone import *
for n in(128,256,512):
    c=Cone(2.,n); c.table(700); Dm=[c.Dt[:c.imax(i)+1,i].max() for i in range(n//4)]; k=int(np.argmin(Dm)); print('n',n,'min Dmax %.5f at psi %.3f'%(Dm[k],c.psi[k]))
    for R in(.17,.18,.185,.19,.193,.195):
        l=c.SR(R)
        if l is None: print('  R',R,'beyond the end'); continue
        q=c.sec(l); j=int(np.argmax(q['thb'])); print('  R %.3f mu %.5f max thb R/2 %.4f at psi %.3f  min th R/2 %.4f'%(R,q['mu'],q['thb'][j]*q['R']/2,c.psi[j],q['th'].min()*q['R']/2))
