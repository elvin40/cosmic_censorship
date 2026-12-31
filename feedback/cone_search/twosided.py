"""Two-sided cones K = {f : |f(x) - l(f) x0(x)| <= d*om(x)*l(f)} on dh in C^0[0,1] modulo translation (gauge: f = dh - dphi(1)/phi_u(1) h_u).
Exact worst case over nodal data (row sums, multiplier alpha for the constraint l(f)=0). Reports smallest d that works, or the violation."""
from base import *
def quot(K):                                     # projector along h_u onto {dphi(1)=0}, commuted with P
    o=K['o']; pu=K['pu']; hu=pu+o.x*K['pux']; Q=np.eye(o.N)-np.outer(hu,o.A[-1])/pu[-1]; return Q,Q@K['P']
def minl1(rows,l,om):                            # min_alpha sum_j om_j |rows_ij - alpha l_j| : weighted median
    s=np.abs(l)*om; r=rows/np.where(l==0,1,l); r=np.where(l==0,0,r); out=np.zeros(len(rows))
    for i in range(len(rows)):
        k=np.argsort(r[i]); c=np.cumsum(s[k]); al=r[i][k][np.searchsorted(c,c[-1]/2)]; out[i]=(np.abs(rows[i]-al*l)*om).sum()
    return out
def margin(P,l,x0,om,d):                         # >=0 iff invariant; value = min over x of [d om (a+l(Pd)) -|..|]/(a d om)
    x0=x0/(l@x0); a=l@P@x0; c=P@x0-a*x0; lp=l@P; m=np.inf
    if a<=0: return -np.inf,a
    for s in (1,-1):
        rows=P-np.outer(x0,lp)-s*d*np.outer(om,lp); need=s*c+d*minl1(rows,l,om); m=min(m,((d*om*a-need)/(a*d*om)).min())
    return m,a
def grow(P,l,om,d,x0):                           # lower bound of l(Pf)/l(f) on K
    x0=x0/(l@x0); lp=(l@P)[None]; return (l@P@x0)-d*minl1(lp,l,om)[0]
def best(P,l,x0,om):
    g=[(margin(P,l,x0,om,d)[0],d) for d in np.geomspace(1e-3,1e3,49)]; return max(g)
