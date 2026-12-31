"""Generator form of the symplectic law: F_t(psi)=omega(L psi,psi)-y y'+y^2 = 2 int(B-x)tau^2 dx + 2 int x psibar^2 dx - Var_G(Gamma[psi]), label of C.
Exact law: dF/dt = 2F - 2(y'-y)^2 + (d_t F)(psi), d_t F = derivative of the coefficients.
Prints the number of negative directions of F_t over a half period (all psi, and modulo the shift V), and the extreme values of (d_t F) on {F<=0}: is Q=-F monotone there?
usage: gen.py names"""
from forms import *; from scipy.linalg import eigh; from scipy.interpolate import BSpline
def sp(b,m,deg=3): e=b.rc.min()*2; s=np.arcsinh(b.x/e); s=s/s[-1]; t=np.r_[[0]*deg,np.linspace(0,1,m-deg+1),[1]*deg]; return np.nan_to_num(BSpline(t,np.eye(m),deg)(np.minimum(s,1-1e-13)))
def Fm(b,s,Y):
    f=b.f(s); o=b.o; g=b.Q; A=o.A; tau=Y-A@Y; pb=A@Y; Gd=f['B']*(1+f['a']); Ga=o.I@((2*f['th']*b.xi)[:,None]*tau); c=(g*Gd)@Ga; q=lambda U,w:U.T@((g*w)[:,None]*U); return 2*q(tau,f['B']-b.x)+2*q(pb,b.x)-q(Ga,Gd)+np.outer(c,c)/(g@Gd)
if __name__=='__main__':
    for nm in sys.argv[1:]:
        b=Bg(nm); 
        for m in ((40,70) if b.N>150 else (24,34)):
            Y=sp(b,m); C=Y.T@(b.Q[:,None]*Y); R=np.linalg.cholesky(C).T; T=Y@np.linalg.inv(R); neg=[];bad=[];good=[];e=1e-3
            for k in range(24):
                s=k/24; F=Fm(b,s,T); dF=(8*(Fm(b,s+e,T)-Fm(b,s-e,T))-(Fm(b,s+2*e,T)-Fm(b,s-2*e,T)))/(12*e*b.H); w=np.linalg.eigvalsh(F); neg.append(int((w<-1e-7*w[-1]).sum()))
                # law with the flux dropped: need 2F+dF-2sF... S-lemma: exists c with 2F-2(y'-y)^2+dF <= 2c F+...: test max over c of the smallest eigenvalue of (c F - dF)
                f=b.f(s); L=b.o.rhs(f['h'][None],True)[1][0]; yv=b.o.A[-1]@T; v=(b.o.A[-1]@(L@T))-yv; X=2*np.outer(v,v)-dF
                cs=np.r_[-np.geomspace(1e-2,60,40)[::-1],0,np.geomspace(1e-2,60,40)]; good.append(max(np.linalg.eigvalsh(X+c*F)[0] for c in cs))
            print(nm,'splines',m,'negative directions of F over 24 phases:',neg,'| min and max over phases of max_c min eig(2(y\'-y)^2-d_tF+cF): %.3f %.3f; phases with a value > -1e-6: %d'%(min(good),max(good),sum(z>-1e-6 for z in good)),flush=True)
