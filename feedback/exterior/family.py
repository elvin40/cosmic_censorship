"""Identity (2.1) on spheres in the exact family F(eps,c) (one Killing field for c!=0), general code: normals and derivatives by 4th-order differences.
Coordinates (s,r,x,y) [s=sigma], collapse r->0, K=(2 r d_r+x d_x+y d_y+4 s d_s)/3."""
import numpy as np
def metric(P,ep,c):
    s,r,x,y=P; S=ep*(x*x+y*y)+c*(x*x-y*y); Sx,Sy=2*(ep+c)*x,2*(ep-c)*y; D=r*r+S*S
    # dB=-4S dx^dy : B = B1 dx+B2 dy, B2_x-B1_y=-4S
    B1=np.zeros_like(x)+4*(ep-c)*y**3/3; B2=-4*(ep+c)*x**3/3
    o=np.ones_like(x); z=0*o
    W=[z,z,-Sy,Sx]; b=[o,z,B1,B2]; w=[z,o,W[2],W[3]]; f=(r+ep*S)/D
    g=np.array([[.5*(b[i]*w[j]+b[j]*w[i])+f*b[i]*b[j]+(D if i==j and i>1 else 0) for j in range(4)] for i in range(4)]); return g
KK=lambda P: np.array([4*P[0],2*P[1],P[2],P[3]])/3
St=[(-2,1/12),(-1,-8/12),(1,8/12),(2,-1/12)]
def Gam(P,ep,c,h=1e-3):
    d=[]
    for k in range(4):
        e=np.zeros((4,1)); e[k]=h; d.append(sum(w*metric(P+m*e,ep,c) for m,w in St)/h)
    d=np.array(d); gi=np.linalg.inv(np.moveaxis(metric(P,ep,c),-1,0)); gi=np.moveaxis(gi,0,-1)     # d[k,a,b]
    L=.5*(np.einsum('cab...->abc...',d)+np.einsum('bac...->abc...',d)-d); return np.einsum('ad...,dbc...->abc...',gi,np.einsum('dbc...->dbc...',L))
def frame(X,th,ph,ep,c,h=1e-3):
    e1=sum(w*X(th+m*h,ph) for m,w in St)/h; e2=sum(w*X(th,ph+m*h) for m,w in St)/h; P=X(th,ph); g=metric(P,ep,c); K=KK(P)
    dot=lambda u,v: np.einsum('i...,ij...,j...->...',u,g,v)
    h11,h12,h22=dot(e1,e1),dot(e1,e2),dot(e2,e2); det=h11*h22-h12**2
    def perp(v): a,b=dot(v,e1),dot(v,e2); return v-((h22*a-h12*b)/det*e1+(h11*b-h12*a)/det*e2)
    T=np.zeros_like(P); T[1]=-1.; n=perp(T); n=n/np.sqrt(-dot(n,n)); r=np.zeros_like(P); r[0]=P[0]; r[2:]=P[2:]; v=perp(r); v=v+dot(v,n)*n; v=v/np.sqrt(dot(v,v))
    # n future timelike normal, v outward spacelike normal
    lp,lm=n+v,n-v; L=2*lp/dot(K,lp); Lb=-2*lm/dot(L,lm)
    return dict(P=P,e=(e1,e2),h=(h11,h12,h22,det),K=K,L=L,Lb=Lb,g=g,dot=dot,sgn=dot(K,lp))
def test(name,X,ep,c,n):
    x,w=np.polynomial.legendre.leggauss(n); ph=np.arange(2*n)*np.pi/n; TH,PH=np.meshgrid(np.arccos(x),ph,indexing='ij'); W=(np.outer(w,np.ones(2*n))*np.pi/n/np.sin(TH)).ravel(); th,p=TH.ravel(),PH.ravel()
    f=frame(X,th,p,ep,c); G=Gam(f['P'],ep,c); h=1e-3; dot=f['dot']; h11,h12,h22,det=f['h']; hi=np.array([[h22,-h12],[-h12,h11]])/det
    def cov(key):
        d=[sum(w_*frame(X,th+m*h,p,ep,c)[key] for m,w_ in St)/h, sum(w_*frame(X,th,p+m*h,ep,c)[key] for m,w_ in St)/h]
        return [d[A]+np.einsum('abc...,b...,c...->a...',G,f['e'][A],f[key]) for A in (0,1)]
    dL,dLb=cov('L'),cov('Lb'); chi=np.array([[dot(dL[A],f['e'][B]) for B in (0,1)] for A in (0,1)]); chib=np.array([[dot(dLb[A],f['e'][B]) for B in (0,1)] for A in (0,1)])
    t=np.einsum('ab...,ab...->...',hi,chi); tb=np.einsum('ab...,ab...->...',hi,chib); sh=np.einsum('ab...,cd...,ac...,bd...->...',chi,chi,hi,hi)-t*t/2
    z=np.array([.5*dot(dL[A],f['Lb']) for A in (0,1)]); z2=np.einsum('a...,ab...,b...->...',z,hi,z); a=-dot(f['K'],f['Lb'])/2
    Yl=np.array([dot(f['K'],f['e'][A]) for A in (0,1)]); zY=np.einsum('a...,ab...,b...->...',Yl,hi,z)
    # F=dK_flat/2 on (L,Lb)
    dK=np.array([sum(w_*np.einsum('ij...,j...->i...',metric(f['P']+m*h*np.eye(4)[k][:,None],ep,c),KK(f['P']+m*h*np.eye(4)[k][:,None])) for m,w_ in St)/h for k in range(4)])
    F=.5*np.einsum('a...,ab...,b...->...',f['L'],dK-np.swapaxes(dK,0,1),f['Lb']); q=1+F/2-zY; I=lambda u:(u*np.sqrt(det)*W).sum()
    print(name,'eps',ep,'c',c,'n',n,'a in [%.3f,%.3f]'%(a.min(),a.max()),'th_out in [%.3f,%.3f]'%(t.min(),t.max()),'th_in max %.3f'%tb.max(),
      '\n   lhs %.7f rhs %.7f | charge %.1e | area law %.1e | (1/4pi)int|zeta|^2 %.4f, (1/8pi)int a|chi|^2 %.4f'%(I(q*t),8*np.pi-2*I(z2)+I(a*(t*t/2-sh)),I(F),I(a*t-tb)-2*I(1+0*a),I(z2)/4/np.pi,I(a*sh)/8/np.pi),flush=True)
def ell(R,Z,r0=1.,m=0.):
    return lambda th,ph: np.array([Z*np.cos(th),r0+0*th,R*np.sin(th)*np.cos(ph)*(1+m*np.sin(th)*np.cos(ph)),R*np.sin(th)*np.sin(ph)])
if __name__=='__main__':
    for ep,c in ((0,0),(.3,0),(.3,.03),(1,.3)):
        for R,Z in ((.9,.7),(1.1,1.2)):
            for n in (16,24): test('ellipsoid R=%.1f Z=%.1f'%(R,Z),ell(R,Z,m=.1),ep,c,n)
    for ep,c in ((0,0),(.3,.03)): test('large',ell(1.6,12.),ep,c,40)
