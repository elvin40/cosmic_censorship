"""Mode in the core: lower and upper value of N/(e (x/x0)^p) as functions of the shift delta, and the profile. usage: modecurve.py states deltas kap [profile]"""
from cone import *
if __name__=='__main__':
    ds=[float(v) for v in sys.argv[2].split(',')]; kap=float(sys.argv[3])
    for nm in sys.argv[1].split(','):
        c=CN(nm,ds); print(nm,'H %.4f'%c.H,'rates',fmt(c.w[:2],c.H))
        for d in ds:
            x0=kap*c.rc(c.t0[d]); w,V=np.linalg.eig(c.S[d]); r=c.f[d]['N']@V[:,w.real.argmax()].real; r*=np.sign(c.mean@r); e=c.s.o.ev(np.array([x0]))[0]@c.J@r; b=c.mode(d,x0); xx=np.array([.01,.03,.06,.1,.15,.2,.3,.4,.5,.7,1,1.5,3,6]); xx=xx[xx*x0<1]; E=c.s.o.ev(xx*x0)
            print(' d %.2f x0 %.5f outer [%.2f,%.2f] core [%.2f(%.3f),%.2f(%.3f)]'%(d,x0,*b[:3],b[4]/x0,b[3],b[5]/x0),end='')
            if len(sys.argv)>4: print('\n   x/x0      ',' '.join('%6.2f'%v for v in xx),'\n   N/(e x/x0)',' '.join('%6.2f'%v for v in E@r/e/xx),'\n   theta     ',' '.join('%6.2f'%v for v in E@c.f[d]['th']),'\n   a         ',' '.join('%6.2f'%v for v in E@c.f[d]['a']),'\n   JN/e      ',' '.join('%6.2f'%v for v in E@c.J@r/e))
            else: print()
