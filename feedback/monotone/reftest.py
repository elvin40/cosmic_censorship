"""second code (refcode/ref.py): dS3/dy, dR3/dy, dR4/dy along ALL rays for non-polynomial data, two grids: slow core + later pulse (localv class), step, thin shell, packets, and the exact counterexample"""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../localv')
from data import *
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
def series(v,vp,h):
    H=np.zeros((9,len(v)));H[1]=h;A,E,C,T,last,n=go(v,vp,H,store=1);w=-A[:,0]/vp;return [w[:,2*k] for k in (1,2,3,4)]
def rep(nm,v,vp,h,cut=12):
    N=len(v);c=series(v,vp,h/np.max(abs(h)));c1,c2,c3,c4=c;S=c3-c2**2/(2*c1);R3=c1*c3/c2**2;R4=c1**2*c4/c2**3;o=[]
    j=np.arange(N)[None];i=np.arange(0,N,2)[:,None];ok=(j>=i+cut+2)&(i>=2*2)
    with np.errstate(all='ignore'):
        for q,lo in ((R3,.5),(R4,1/6),(S,0.)):
            L=np.log(np.where(q>lo,q-lo,np.nan));d=(L[2:]-L[:-2])/((np.log(v[j]-v[i+0]+1e-300)[:-2]-np.log(abs(v[j]-v[i])+1e-300)[2:])) # d log/ d(-log x): >= -a
            m=ok[1:-1]&ok[2:]&np.isfinite(d)&(c1[1:-1]>1e-9*c1.max());z=np.where(m,d,9.);k=np.unravel_index(z.argmin(),z.shape)
            o.append('min xq\'/q %.4f @(%.4g,%.4g) neg %.2f%% minq %.4f'%(z[k],v[2*(k[0]+1)],v[k[1]],100*((z<-1e-6)&m).sum()/m.sum(),np.nanmin(np.where(ok,q-lo,np.nan)[1:])))
    print('%-22s N=%d'%nm if 0 else nm,N,'| R3:',o[0],'| R4:',o[1],'| S3:',o[2],flush=True)
if __name__=='__main__':
    for N in (401,801):
        v,vp=lin(1.,N)
        for nm,h in (('exact cex -18..-36',-18*v-12*v**2+52*v**3+16*v**4-36*v**5),('pulse',G(v,.5,.12)),('core+outer',10*G(v,.05,.03)+np.sin(9*v)),('step',np.tanh((v-.5)/.03)),('shell',G(v,.6,.02)),('packet',np.sin(25*v)*G(v,.5,.25)),('two opp',G(v,.35,.1)-.7*G(v,.7,.1))): rep(nm,v,vp,h)
        for x,B,eps,A,c,s in ((.9,-1.,1e-4,.1,.3,.05),(.9,-3.,1e-6,.02,.1,.02),(.9,2.,1e-6,.02,.1,.02)):
            v,vp=grid(N,eps,c,s);t=th(v,eps,A,c,s);rep('slow %g B=%g'%(eps,B),v,vp,x*t[2]+B*t[3])
