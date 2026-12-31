"""Adversarial: background = minimizer of Q_p, amplitude up to the threshold; response at arrival V=1 to the source (0,p) over flat."""
import sys;sys.path[:0]=['../order_proof','../review_scan']
from qform import *
import red,two
def resp1(v,h,js,i=0):
    N=len(v);dl=np.r_[v[1]-v[0],(v[2:]-v[:-2])/2,v[-1]-v[-2]];o=[];r=[]
    for j in js:
        es=np.zeros((N,N));es[i,j]=1/dl[j]/((v[1]-v[0])/2 if i==0 else dl[i]);K,I,P,_,_=red.run(v,h,np.zeros(N),es,False);o.append(I[-1])
        I0=red.run(v,0*h,np.zeros(N),es,False)[1][-1];r.append(I[-1]/I0)
    return K.max(),K[-1],np.array(r)
if __name__=='__main__':
    for p in (.95,.98):
        t=np.linspace(0,1,81);xs=1-np.exp(-t*8)*(1-t);xs[-1]=1.;xs=np.unique(np.r_[xs,p]);A,_=form(p,0,4,xs);e,U=sl.eigh(A[1:,1:],norm(xs)[1:,1:]);u=np.r_[0,U[:,0]]
        print('p',p,'eig',e[0],'h at',[(round(a,2),round(float(np.interp(a,xs,u)),3)) for a in (0,.2,.4,.6,.8,.9,.95,.98,1)])
        for N in (101,201,401):
            s=np.linspace(0,1,N);v=1-(1-s)*(1-.75*s) ;v[-1]=1.           # finer near 1
            h=np.interp(v,xs,u);s0=two.thr(v,h);js=[int(np.argmin(abs(v-p)))]
            for x in (.02,.3,.6,.9,.99,.999): k=resp1(v,h*s0*x,js);print('  N',N,'s/s*',x,'maxK %.3f K1 %.3f'%k[:2],'W/flat',k[2],'predicted 1+Q',1+(x*s0)**2*(u@A@u),flush=True)
