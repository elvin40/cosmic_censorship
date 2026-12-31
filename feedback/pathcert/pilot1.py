"""floating point pilot: amplification factor of the error propagation. args: s-range"""
from solve import *; from errprop import *
import sys,time
def cells(ss,L=8.,D=1/64,n=14,Nu=96,pw=.25,eps=1e-9):
    x,T,Ti,I=cheb(n); o=solve(ss,np.arange(0,L+1e-9,pw),n,Nu); nc=int(np.ceil(HP/D)); m=round(pw/D); Ug=np.arange(nc+1)*D; k=np.fft.fftfreq(Nu,1/Nu)*OM; F=np.exp(1j*np.outer(k,Ug))/Nu
    C={q:[] for q in ('th','K','G','Q','QL','RL','h','ph')}
    for p in o:
        y=np.linspace(-1,1,m+1); W=np.cos(np.arange(n+1)[None]*np.arccos(np.clip(y,-1,1))[:,None])@Ti
        ev=lambda f:np.real(np.einsum('ij,sjk->sik',W,np.fft.fft(f,axis=-1))@F)
        v={q:ev(f) for q,f in dict(th=p['h']-p['ph'],K=p['K'],G=p['nu']+p['R']*p['K'],Q=p['Q'],R=p['R'],h=p['h'],ph=p['ph']).items()}
        mx=lambda f:np.max([f[:,:-1,:-1],f[:,1:,:-1],f[:,:-1,1:],f[:,1:,1:]],axis=0).max(0); mn=lambda f:-mx(-f)
        for q in ('th','h','ph','K','G','Q'): C[q].append(mx(abs(v[q])))
        C.setdefault('KL',[]).append(mn(v['K'])); C['QL'].append(mn(v['Q'])); r=v['R'][:,:-1]; C['RL'].append(np.minimum(r[:,:,:-1],r[:,:,1:]).min(0))
    C={q:np.vstack(f) for q,f in C.items()}; J=len(C['th'])
    for q in ('eh','eq','eph','eG','eK'): C[q]=np.full(J,eps)
    C['jq']=np.zeros(J)
    C['T']=C['th'][0].max()/D*1.05; return C,o
if __name__=='__main__':
    Dp=abs(np.gradient(phic(np.linspace(0,P,20001)),P/20000)).max(); print('D',Dp)
    for ss in ([.458],[.7],[.65,.7,.75],[.85],[1.],[.96,1.]):
        for D in (1/64,1/128):
            C,o=cells(np.array(ss),D=D); r=propagate(C,D,Dp*max(ss),1e-9,1e-9,hist=True)
            if r is None: print(ss,D,'no bound'); continue
            H=r['hist']; print(ss,'D=1/%d'%round(1/D),' amplification (h,logQ,ph,K,logG) at l=1,2,4,6,8:',*['| '+' '.join('%.0f'%(v/1e-9) for v in H[round(l/D)-1][1:]) for l in (1,2,4,6,8)],flush=True)
