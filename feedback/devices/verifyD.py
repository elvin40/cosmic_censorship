"""(1) independent exact check of w4d.py: the ingoing constraint d/dy log(lam/N) = -r phi_y^2/nu, N=nu/c, is not used in the algorithm. It must hold as a polynomial identity at orders 2 and 4.
(2) W4<0 for an explicit datum with small integer coefficients, exact rational value."""
from w4d import *
def full(coef,N):
    e=N/2;f=n=N-1;p=solve({}, {(0,m):c for m,c in enumerate(coef)},e);p2=mul(p,p);G=sh(ix(p2,1),2);I=ix(p2,N)
    k=Iy(sh(I,1));k={a:f*b for a,b in k.items()};kc=ctr(k);S=sh(ix(k,0),1);S1=ix(k,0);nu=add((-1,kc),(1,sh(ix(add((f,sh(I,1))),0),1)));fy=add((e,ix(p,e-1)))
    B=add((e,mul(nu,p)),(e,mul(k,fy)),(e,mul(S1,add((1,p),(-1,fy)))),(-e*e*e,mul(S1,ix(p,e-1))),(-e*e,ix(add((1,mul(nu,p)),(-(e-1),mul(S1,p))),e-1)))
    q3=solve(sh({a:b for a,b in B.items() if a[1]>0},-1),{},e);inn=add((1,mul(G,p2)),(2,mul(p,q3)),(1,mul(k,p2)),(-N,mul(S1,p2)))
    k4=Iy(sh(add((-f,mul(kc,I)),(f*(n+1),mul(S1,I)),(f,ix(inn,N))),1))
    H=F(1,2);x={(0,1):F(1)};n2=add((-1,Dy(add((-1,sh(ix(k,0),1))))));assert not any(add((1,n2),(-1,nu)).values())
    n4=add((-1,Dy(sh(ix(add((-1,k4),(H,mul(k,k))),0),1))))
    p3=add((1,q3),(1,mul(k,p)));lc2=add((-1,kc),(1,G))
    lc4=add((-1,ctr(k4)),(1,sh(ix(add((2,mul(x,mul(p,p3))),(-1,mul(mul(x,k),p2)),(-1,mul(S,p2))),0),1)))
    f3=add((e*e,mul(S1,ix(p,e-1))),(e,ix(add((1,mul(nu,p)),(-(e-1),mul(S1,p)),(1,q3)),e-1)))
    r2=add((1,Dy(add((-1,k),(1,lc2),(-1,n2)))),(1,mul(x,mul(fy,fy))))
    r4=add((1,Dy(add((-1,k4),(1,lc4),(-1,n4),(H,mul(n2,n2))))),(2,mul(x,mul(fy,f3))),(-1,mul(S,mul(fy,fy))),(-1,mul(mul(n2,x),mul(fy,fy))))
    return not any(r2.values()),not any(r4.values()),len(r4)
if __name__=='__main__':
    for D in(F(7,2),4,5,11,20): print('D',D,'orders 2 and 4 vanish identically:',full([F(1),F(-3),F(2)],F(D)-2))
    for D,y,c in((20,F(1),[-1170,5754,-11039,10422,-4868,903]),(20,F(7,10),[-1991,11213,-24391,25964,-13628,2834]),(50,F(1),[4217,-16977,27175,-21627,8562,-1350])):
        k,w=W([F(z) for z in c],F(D-2),y);print('D',D,'y',y,'phi_v coefficients',c,'W2=%.6g W4=%.6g ratio %.5f exact sign %d'%(k,w,w/k**2,(w>0)-(w<0)))
    print('three more digits; K4=W4+W2^2/2 < 0 means that K(s)/s^2 decreases, so kappa>=2K fails too')
    for D,y,c in((20,F(1),(-1170473,5753728,-11038790,10422185,-4868255,903127)),(18,F(7,10),(-1273112,7683199,-17582393,19485501,-10577541,2265278)),(20,F(7,10),(-1991321,11212554,-24390830,25964054,-13627542,2834403))):
        k,w=W([F(z,1000) for z in c],F(D-2),y);print('D',D,'y',y,'1000*coefficients',c,'W4/W2^2=%.5f K4/W2^2=%.5f signs %d %d'%(w/k**2,w/k**2+F(1,2),(w>0)-(w<0),(w+k*k/2>0)-(w+k*k/2<0)))
