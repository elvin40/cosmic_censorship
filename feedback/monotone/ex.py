"""exact c_1..c_n (polynomials in (y,x)) and derivative tests on a rational label grid. d = derivative in y at fixed v (d_Y - d_X) or fixed x (d_Y)"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../posrep')
from exactser import coeffs,Y,X,fmpq,ctx
dv=lambda P:P.derivative('y')-P.derivative('x')
dx=lambda P:P.derivative('y')
def E(P,y,v):return P(fmpq(y),fmpq(v)-fmpq(y)) if P!=0 else fmpq(0)
def quant(c,d):
    """value and derivative of the tested quantities, from the values c and derivatives d (lists of 4)"""
    c1,c2,c3,c4=c;a,b,g,e=d;o={}
    o['c2']=(c2,b);o['c3']=(c3,g)
    o['c2/c1']=(c2/c1,(b*c1-a*c2)/c1**2);o['c2/c1^2']=(c2/c1**2,(b*c1-2*a*c2)/c1**3)
    o['R3']=(c1*c3/c2**2,(a*c3*c2+c1*g*c2-2*c1*c3*b)/c2**3)
    o['R4']=(c1**2*c4/c2**3,(2*c1*a*c4*c2+c1**2*e*c2-3*c1**2*c4*b)/c2**4)
    o['Q=c1c3-c2^2/2']=(c1*c3-c2**2/2,a*c3+c1*g-c2*b)
    o['S=c3-c2^2/2c1']=(c3-c2**2/(2*c1),g-c2*b/c1+c2**2*a/(2*c1**2))
    o['T=c4-2c3^2/3c2']=(c4-2*c3**2/(3*c2),e-4*c3*g/(3*c2)+2*c3**2*b/(3*c2**2))   # Schur complement of the shifted matrix, 1/6 of it
    return o
def scan(h,labels,der=dv,n=4):
    c=coeffs(h,n);D=[der(p) for p in c];best={}
    for y,v in labels:
        q=quant([E(p,y,v) for p in c],[E(p,y,v) for p in D])
        for k,(a,b) in q.items():
            s=float(b*fmpq(y)/abs(a)) if a!=0 else float('nan')      # logarithmic derivative in y
            if k not in best or s<best[k][0]: best[k]=(s,y,v,float(a))
    return best
LAB=[(fmpq(i,40)*fmpq(v,8),fmpq(v,8)) for v in (1,2,4,6,8) for i in range(1,41)]+[(fmpq(1,1000)*fmpq(v,8),fmpq(v,8)) for v in (4,8)]
def show(name,b): print(name,' | '.join('%s: %+.3g @(%.3g,%.3g)'%(k,q[0],float(q[1]),float(q[2])) for k,q in b.items()),flush=True)
if __name__=='__main__':
    v=Y+X
    for nm,h in [('v',v),('v^3',v**3),('1-(1-v)^6',1-(1-v)**6),('v+3(1-v)^8',v+3*(1-v)**8),('v+10(1-v)^12',v+10*(1-v)**12),('v-10(1-v)^12',v-10*(1-v)**12)]:
        for lab,d in (('fixed v',dv),('fixed x',dx)): show(nm+' '+lab,scan(h,LAB,d))
