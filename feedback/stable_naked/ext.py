"""smooth exterior of a refined state: analytic series at C, then lines dX/dt=X-(1+eta)B (method of ../third/exteriorm.py, with drift). eta->inf is the future light cone of O. args: files"""
import sys; sys.path.insert(1,'../rising')
from gen import *; import sys,json; from scipy.integrate import DOP853
def ser(c,y): return sum(z*y**k for k,z in enumerate(c))
def cone_series(s,u):
    P=np.exp(u[-1]); w1,w2=s.lines(u); Y=s.march(u[:,None],[w2])[0][...,0]; X,h0,ph0,g0,b0=Y
    q=s.cone(Y,P,u[-2]); h=q['h']; dt=q['dt']; a=q['a']; G_=[1+a];B=[1+0*a];ph=[q['F']];th=[h[0]-ph[0]];M=[a]; cv=lambda X,Y,k:sum(X[j]*Y[k-j] for j in range(k+1)); T2=[]
    for k in range(1,s.oC+1): T2.append(cv(th,th,k-1)); Q=sum(G_[j]*T2[k-1-j] for j in range(k)); ph.append(((k-1)*ph[k-1]-th[k-1])/k); B.append(((k-1)*B[k-1]-M[k-1])/k); G_.append(((k-1)*G_[k-1]-Q)/k); M.append(G_[k]-B[k]); th.append(h[k]-ph[k])
    return h,ph,G_,B,q,P
def ext(s,u,eta0=.01,etam=1e8,rtol=1e-9,n1=14):
    h,ph,G_,B,q,P=cone_series(s,u); h,ph,G_,B=[c[:n1] for c in (h,ph,G_,B)]; dt=q['dt']; Dt=s.DE/P/dt[:,None]; Dh=s.Dd/P/dt[:,None]; kd=u[-2]/dt; X=1+eta0*np.ones(s.nt); n=s.nt
    for _ in range(40): y=1-X; b=ser(B,y); bx=(ser(G_,y)-b)/X; d=-np.linalg.solve(Dt-np.diag(1-(1+eta0)*bx),Dt@X-X+(1+eta0)*b); X=X+d
    if abs(d).max()>1e-9: return 'no start line',[]
    Fe=s.F1[0]; Fd=s.F1[1]; Y=np.array([ser(c,1-X) for c in (h,ph,G_,B)]+[np.log(X)])
    def f(l,y):
        e=np.exp(l); h,ph,g,b,lX=y.reshape(5,n); w=b*np.exp(-lX); m=(g-b)*np.exp(-lX); th=h-ph; q=np.linalg.solve(Dt+np.diag((1+e)*(m-w)),-w); hs=-q*(Dh@h+kd-m*th)/(e*w); return e*np.r_[Fd@hs,q*th,q*g*th*th,q*(g-b),q]
    r=DOP853(f,np.log(eta0),Y.ravel(),np.log(etam),rtol=rtol,atol=rtol,max_step=.5); L=[]
    for _ in range(4000):
        if r.status!='running': break
        r.step(); y=r.y.reshape(5,n); mu=1-y[3]/y[2]; bad=r.status=='failed' or not np.isfinite(mu).all()
        if not bad: L.append((float(np.exp(r.t)),y.copy()))
        if bad or mu.max()>.9999: return 'STOP max mu %.5f min mu %.3f'%(mu.max(),mu.min()),L
    return 'future cone reached' if r.status=='finished' else 'step limit',L
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f.startswith('known'): u=np.load('st/%s.npz'%f)['u']; alt=True
        elif f=='css': u=np.zeros(18); u[-2]=3**-.5; u[-1]=np.log(3.); alt=False
        else: o=[z for z in json.load(open(f)) if 'u' in z][-1]; u=np.array(o['u']); alt=o['q']['kap']==0
        K=(len(u)-2)//2
        for nt,e0,rt,n1 in ((3*K+8*(K<16)*2,.01,1e-8,12),(4*K+(16 if K<16 else 0),.01,1e-9,14),(5*K+16,.005,1e-9,14)):
            nt+=nt%2; s=G(K,nt,alt); w,L=ext(s,u,e0,rtol=rt,n1=n1); mus=np.array([(1-y[3]/y[2]).max() for _,y in L]); i=np.argmax(mus) if len(L) else 0
            print(f,'nt',nt,'eta0',e0,w,'steps',len(L),'eta_end %.4e x at the largest mu %.5f'%(L[-1][0],np.exp(L[-1][1][4][np.argmax(1-L[-1][1][3]/L[-1][1][2])])) if L else '','mu along:',[(float('%.3g'%L[j][0]),round(float(mus[j]),4)) for j in np.linspace(0,len(L)-1,8).astype(int)] if L else '',flush=True)
