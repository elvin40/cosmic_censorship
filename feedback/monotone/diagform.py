"""checks the diagonal formula exactly: lim w_y/(v-y) = (sigma/12) e^{K(y,y)} (b+sigma B1+sigma^2 B2+..)^2, h_v(y,y)=s e^{K(y,y)}(b+sigma B1+...), b=h0'(y).
B_k are taken from the evolved field h (engine source with h returned), then compared with the c_n'."""
from ex2 import *
import exactser as X_,inspect
from exactser import divx,at0
src=inspect.getsource(X_.coeffs).replace('def coeffs','def coeffs_h').replace('if m<n: h.append','h.append').replace('sum((Ky[i]*th[m-i] for i in range(1,m+1)),Z)))','sum((Ky[i]*(th[m-i]) for i in range(1,m+1)),Z)))').replace('return [-l for l in lam[1:]]','return [-l for l in lam[1:]],h,K')
exec(src,X_.__dict__);coeffs_h=X_.coeffs_h
def state(h0,n=4,y=1):
    """at the label (y,y): c, lim c'/x, (b,B1,..)"""
    c,h,K=coeffs_h(h0,n);a=[E(p,y,y) for p in c];d=[E(divx(dv(p)),y,y) for p in c]
    H=[E(p.derivative('x'),y,y) for p in h[:n]];k=[E(p,y,y) for p in K]     # d_v at fixed y = d_x
    em=[fmpq(1)]
    for m in range(1,n): em.append(sum((-i*k[i]*em[m-i] for i in range(1,m+1)),fmpq(0))/m)
    B=[sum((em[i]*H[m-i] for i in range(m+1)),fmpq(0)) for m in range(n)]
    ep=[fmpq(1)]
    for m in range(1,n): ep.append(sum((i*k[i]*ep[m-i] for i in range(1,m+1)),fmpq(0))/m)
    sq=[sum((B[i]*B[m-i] for i in range(m+1)),fmpq(0)) for m in range(n)]
    pred=[sum((ep[i]*sq[m-i] for i in range(m+1)),fmpq(0))/12 for m in range(n)]
    return a,d,B,pred
if __name__=='__main__':
    v=Y+X;R=random.Random(3)
    for t in range(12):
        h=sum((R.randint(-9,9)*v**k for k in range(1,R.randint(3,6))),ctx.constant(0))
        a,d,B,p=state(h,4);print(h,'formula exact:',d==p,'b,B1,B2=',[float(q) for q in B[:3]],flush=True)
    # sign change of B1 with B2!=0 and explicit strong violation, degree 5
    for co in ((-515,-2622,7812,-4444),(-17823,-12286,52295,16432,-36285),(-178,-123,523,164,-363),(-18,-12,52,16,-36)):
        h=sum((q*v**(k+1) for k,q in enumerate(co)),ctx.constant(0));a,d,B,p=state(h,4);x=a[1]/a[0];s=d[2]-x*d[1]+x*x*d[0]/2
        print(co,d==p,'B/scale',[float(B[i]/(a[0]**i)) for i in range(4)],'S3 form/(sum abs)',float(s/(abs(d[2])+abs(x*d[1])+x*x*d[0]/2)))
        c=coeffs(h,4);D=[dv(q) for q in c]
        for y in (fmpq(4,5),fmpq(9,10),fmpq(95,100),fmpq(98,100),fmpq(99,100)):
            q=quant([E(z,y,1) for z in c],[E(z,y,1) for z in D]);print('   y',y,{k:(float(q[k][0]) if k!='S=c3-c2^2/2c1' else 1,'d %.3g'%float(q[k][1]/abs(q[k][0]))) for k in ('R3','R4','Q=c1c3-c2^2/2','S=c3-c2^2/2c1')},flush=True)
