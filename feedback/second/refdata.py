"""guesses and reference lines from h on a (tau,x) grid"""
import sys; sys.dont_write_bytecode=True
from two import *; sys.path.insert(0,'../lead'); import ext as X
def ref(h,x,XL):
    o=X.XE(h.shape[1],XL); b=h@o.B.T; g=np.exp((o.x*b*b)@o.J.T); gb=g@o.Av.T; g1=(gb@o.e1)[:,None]; return o,[h,h@o.Av.T,g/g1,gb/g1]
def mk(h,x,H,XL,m=512,kc=20):
    """lines from the reference metric, time harmonics cut smoothly at 2*kc"""
    o,Y=ref(h,x,XL); n=len(h); c=np.fft.fft(Y[3],axis=0)/n; k=np.fft.fftfreq(n,1/n); c=c*np.exp(-(abs(k)/kc)**8)[:,None]; T=np.real(np.exp(2j*np.pi*np.outer(np.arange(2*m+1)/(2*m),k))@c)@o.Vi.T
    def bf(i,x): q=np.arccos(np.clip(2*x/XL-1,-1,1)); return T[i]@np.cos(np.outer(np.arange(o.nx),q))
    return lines(bf,H)
def from_h(s,h,x,H,XL): o,Y=ref(h,x,XL); return s.guess(None,h[:,0],1/(1/Y[3][:,0]),Y[1]@o.e1,H)
def at(s,o,Y,sg):
    """reference fields on the line sg at the times of s (exact Fourier and polynomial interpolation)"""
    xx=s.line(sg)[0][:,0]; n=len(Y[0]); E=o.ev(xx); out=[]
    for i,f in enumerate(Y): F=np.r_[f,-f] if i<2 else np.r_[f,f]; c=np.fft.fft(F,axis=0)/(2*n); k=np.fft.fftfreq(2*n,1/(2*n)); out.append(np.einsum('ij,ij->i',np.real(np.exp(1j*np.pi*np.outer(s.tau,k))@c),E))
    return np.array(out)
def load_lead(): z=np.load('../lead/sol/second_echoing.npz'); return z['h'],z['x'],3.85,1.25
def load_thr(): z=np.load('../examples/sol/threshold.npz'); return z['u'][:-1].reshape(64,96),z['x'],.5/z['u'][-1],1.
if __name__=='__main__':
    import time
    np.set_printoptions(precision=3,linewidth=180,suppress=True)
    for nm,g,Ks in (('thr',load_thr,(16,24)),('lead',load_lead,(8,16,32))):
        h,x,H,XL=g(); ln=mk(h,x,H,XL); o,Y=ref(h,x,XL); np.savez('sol/lines_%s.npz'%nm,ln=ln); print(nm,'line coefficient tails: tau',abs(ln)[-3:].max(),'sg',abs(ln)[:,-3:].max())
        for K in Ks:
            s=Two(K,ln=ln); u=from_h(s,h,x,H,XL); A,N,F,_=s.split(u); print(' K',K,'x on lines sg=.02,.5,.98',[tuple(np.round([s.line(q)[0].min(),s.line(q)[0].max()],4)) for q in (.02,.5,.98)])
            for nm2,run,sgs in (('L',lambda:s.left(A[:,None],N[:,None],H),(.95,.9,.8,.7,.6,.5,.4,.3,.2)),('R',lambda:s.right(F[:,None],H),(.05,.1,.2,.3,.4,.5,.6,.7,.8,.9))):
                for q in sgs:
                    s.xm=q; t=time.time()
                    try: Z=run()[...,0]
                    except FloatingPointError: print('  ',nm2,q,'fail'); break
                    print('  ',nm2,q,'steps',s.steps,'%.2fs'%(time.time()-t),'max difference from reference h,ph,G,B',abs(Z-at(s,o,Y,q)).max(1),flush=True)
