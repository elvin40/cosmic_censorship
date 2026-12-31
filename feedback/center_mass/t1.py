"""checks: (a) d mu/d tau identity, (b) small-cone law on Kasner, |E|^2=24 at p, (c) pole ray: theta s/2 -> 1"""
from cone import *
for eps in(0.,1.,2.):
  for n in(64,128):
    c=Cone(eps,n); c.table(700); Rm=min(c.Dt[:c.imax(i)+1,i].max() for i in range(n))
    for a in(.5,.8,.95):
        for h in(.02,.005):
            m=[(lambda q:(q['mu'],q['flux']))(c.sec(c.SR(a*Rm*np.exp(k*h)))) for k in(-1,0,1)]
            x=(m[2][0]-m[0][0])/(4*h); y=-m[1][0]/2+m[1][1]; print('eps',eps,'n',n,'R/Rmax',a,'h',h,'dmu/dtau: difference quotient %.8f formula %.8f'%(x,y))
c=Cone(0.,64); c.table(700)
for R in(.02,.04,.08): q=c.sec(c.SR(R)); print('small cone R',R,'90m/(24R^5)',90*q['R']*q['mu']/2/24/q['R']**5)
c=Cone(0.,1024)
for eta in(.5,.3,.1,.05): q=c.sec(1-eta); k=[0,1,2,4,8,16]; print('eta',eta,'psi',np.round(c.psi[k],4),'theta s/2',np.round((q['th']*q['aff']/2)[k],4),'mu',q['mu'],'s at first ray',q['aff'][0])
