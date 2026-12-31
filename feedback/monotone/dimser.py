"""exact c_1..c_n in D=N+2 dimensions (rational D) for polynomial data phi_v = p0(v). r=x rho, L_s f=int_0^1 t^s f(y,tx)dt.
lam=e^-K, E=x^2 L_1(rho p^2/lam), c=e^{E-K(y,y)}, nu=eta rho^-eta L_{eta-1}(c rho^{eta-1} lam), K_y=eta(c-nu)/(x rho), phi_y=e rho^-e L_{e-1}(rho^{e-1} nu p), p_y=e(nu p-lam phi_y)/(x rho); eta=D-3,e=(D-2)/2"""
from ex import *
from exactser import mp_,ONE,Z,conv,inty,at0,divx
def L(f,s):return mp_(f,lambda k,c:(k,c/(fmpq(int(k[1])+1)+s)))
def power(a,p,n):                 # (1+..)^p series
    o=[ONE]
    for m in range(1,n):o.append(sum(((p*i-(m-i))*a[i]*o[m-i] for i in range(1,m+1) if i<len(a)),Z)/m)
    return o
def expo(a,n):
    o=[ONE]
    for m in range(1,n):o.append(sum((i*a[i]*o[m-i] for i in range(1,m+1)),Z)/m)
    return o
def solve(src,e):                 # q_y=(e/x)(q-e L_{e-1}q)+src at fixed v, q=0 at y=0 ; see devices/w4d.py
    q={};s={(int(k[0]),int(k[1])):c for k,c in src.to_dict().items()} if src!=0 else {}
    for m in {i+j+1 for i,j in s}:
        a=fmpq(0)
        for j in range(m,0,-1):
            a=(s.get((m-j,j-1),fmpq(0))+(j+e*j/(e+j))*a)/(m-j+1);q[m-j+1,j-1]=a
    return ctx.from_dict(q) if q else Z
def dcoeffs(p0,n,D,full=False):
    D=fmpq(D);eta=D-3;e=(D-2)/2;K=[Z];q=p0;q=q.compose(Y,X) if False else q
    # linear solution with data p0(v): top values (0,m)
    d0={(int(k[0]),int(k[1])):c for k,c in p0.compose(Y*0,X).to_dict().items()};q={}
    for (_,m),t in d0.items():
        a=t;q[0,m]=a
        for j in range(m,0,-1): a=(j+e*j/(e+j))*a/(m-j+1);q[m-j+1,j-1]=a
    p=[ctx.from_dict(q)]
    for k in range(n):
        lam=expo([-z for z in K],k+1);rho=[L(z,0) for z in lam];il=expo(K,k+1)
        if k:                      # order k of p
            pp=p+[Z];nu,_=nuc(K,rho,lam,il,p,k+1,eta);np_=[conv(nu,pp,m) for m in range(k+1)]
            fy=[conv(power(rho,-e,k+1),[e*L(conv(power(rho,e-1,k+1),np_,i),e-1) for i in range(m+1)],m) for m in range(k+1)]
            br=[np_[m]-conv(lam,fy,m) for m in range(k+1)]
            S=[e*divx(z) for z in br];src=conv(power(rho,fmpq(-1),k+1),S,k);p.append(solve(src,e))
        nu,c=nuc(K,rho,lam,il,p,k+2,eta)
        # K_{k+1}: c-nu to order k+1 needs lam,rho only through order k+1: the order k+1 part of lam,rho cancels? handled in nuc
        a=[divx(c[m]-nu[m]) for m in range(k+2)]          # order0: 0
        ir=power(rho,fmpq(-1),k+1)
        K.append(inty(eta*sum((ir[i]*a[k+1-i] for i in range(k+1)),Z)))
    lam=expo([-z for z in K],n+1)
    if full: return K,p,lam,eta,e
    return [-z for z in lam[1:]]
def nuc(K,rho,lam,il,p,n,eta):
    """c/c0 and nu/c0 times c0, c0=e^{-K(y,y)}. at order n-1 the missing lam,rho (order n-1) drop out: nu depends on the measure d(r^eta)/r^eta, which has total mass 1, so c-nu gets no contribution at top order"""
    pad=lambda a:a+[Z]*(n-len(a));lam,rho,il,p=map(pad,(lam,rho,il,p))
    p2=[conv(p,p,m) for m in range(n)];rp=[conv(rho,p2,m) for m in range(n)]
    E=[Z]+[X*X*L(conv(rp,il,m),fmpq(1)) for m in range(n-1)]
    g=expo(E,n);re=power(rho,eta-1,n);w=[conv(re,lam,m) for m in range(n)]
    nu=conv_all(power(rho,-eta,n),[eta*L(conv(g,w,m),eta-1) for m in range(n)],n)
    C=expo([-at0(z) for z in pad(K)],n)
    return conv_all(C,nu,n),conv_all(C,g,n)
def conv_all(a,b,n):return [conv(a,b,m) for m in range(n)]
if __name__=='__main__':
    from flint import fmpq as f
    c=dcoeffs(ONE/2,3,4);print([str(E(q,1,1)) for q in c],'expect 1/24 37/17280 2417/18144000')
    h=Y+X;p0=lambda co:sum((q*(Y+X)**k for k,q in enumerate(co)),Z)
    a=coeffs(h**2-3*h,3);b=dcoeffs(p0([f(-3,2),f(2,3)]),3,4);print('identical polynomials D=4, orders 1..3:',[x==y for x,y in zip(a,b)])
    for D,y,co in ((20,f(1),(-1170473,5753728,-11038790,10422185,-4868255,903127)),(18,f(7,10),(-1273112,7683199,-17582393,19485501,-10577541,2265278)),(50,f(1),(4217000,-16977000,27175000,-21627000,8562000,-1350000))):
        c=dcoeffs(p0([f(z,1000) for z in co]),3,D);a=[E(q,y,1) for q in c];d=[E(dv(q),y,1) for q in c]
        print('D',D,'y',y,'W4/W2^2=%.5f'%float(a[1]/a[0]**2),'2c1c3/c2^2=%.4f'%float(2*a[0]*a[2]/a[1]**2),'signs c3',a[2]>0)
