"""Exterior orbits from the cone node: scan of the amplitude C of the |z|^kappa term. Window of C for which the orbit reaches a regular outgoing cone (no marginally trapped sphere)."""
from css import *
sg=lambda k,C:(lambda t,s:0 if t[0]=='r' else np.sign(s.y[1,-1]))(*ext(k,C))
def edge(k,a,b,v):                # largest C with sg==v side a
    for _ in range(60):
        m=(a+b)/2
        if (sg(k,m)==v): a=m
        else: b=m
    return b
if __name__=='__main__':
    for k2 in (.05,.1,.2,.25,.3,.32,.33,1/3,.34,.36,.4,.5,.57613):
        k=k2**.5; lo=edge(k,-1.,20.,1); hi=edge(k,20.,-1.,-1); m=(lo+hi)/2; t,s=ext(k,m)
        print('k2 %.5f  H->+inf for C<%.8f, H->-inf for C>%.8f, width %.2e, at the middle: %s, min over orbit of rho %.4f'%(k2,lo,hi,hi-lo,t,s.y[0,5:].min()),'last',np.round(s.y[:,-1],4))
