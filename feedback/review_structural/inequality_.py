from rs import *; sys.path.insert(0,H+'/../inequality'); sys.path.insert(0,H+'/../../k_selfsimilar')
from sim import Grid,EPS; from t_kfam import bg; from scipy.interpolate import BSpline
def mode(k2,X,d=.05,step=.5):
    """growing eigenvector of the compressed generator; cosines (weight omega dxi) with the amplitude and with translation, both cut at xi=Xc"""
    G=Grid(X,d); h,_=bg(k2,G); xi=G.xi; w=G.D@h; k=np.r_[0,0,0,np.arange(0,6,step),np.linspace(6,X-8,int((X-8)/3))]; k=np.r_[k,[k[-1]]*3]; n=len(k)-4
    V=np.nan_to_num(BSpline.design_matrix(np.clip(xi,0,k[-1]-1e-9),k,3).toarray()); V[xi>=k[-1]]=0; V=V[:,:-3]; LV=np.array([G.D@(G.rhs(h+1j*EPS*G.cum(v))[0].imag/EPS) for v in V.T]).T
    q=G.geo(h); ex=np.exp(np.minimum(xi,600)); hx=w*ex; tr=G.D@((q['gam'])*hx+q['p']*q['th']); W_=omega(G.x)*d; S=np.sqrt(W_)[:,None]; U,s,Vt=np.linalg.svd(S*V,full_matrices=False); g=s>1e-6*s[0]; A=U[:,g].T@(S*LV)@Vt[g].T/s[g]; e,R=np.linalg.eig(A); i=np.argmax(e.real); m=(V@Vt[g].T/s[g]@R[:,i]).real; r=[]
    for Xc in (4,8,15,30): c=xi<Xc; ip=lambda a,b:(W_*a*b)[c].sum(); cs=lambda a,b:abs(ip(a,b))/np.sqrt(ip(a,a)*ip(b,b)); r.append((Xc,'mode-amplitude %.3f mode-translation %.3f amplitude-translation %.3f'%(cs(m,w),cs(m,tr),cs(w,tr))))
    print('  k2 %.3f rate %.4f (2k2 %.3f, translation %.3f), norm of translation up to xi=8,15,30:'%(k2,e.real.max(),2*k2,1-k2),[float('%.2g'%np.sqrt((W_*tr*tr)[xi<c].sum())) for c in (8,15,30)],r,flush=True)
