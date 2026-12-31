"""1. identities of PATH.md on the threshold interior and seed4; 2. explicit radius bound for M<1; 3. first s at which mu stops increasing (threshold)."""
from s1 import *
for n in (480,960):
    import s1; s1.NN=n
    for nm,P,c,s in [('threshold',P0,thr(n),1.),('threshold',P0,thr(n),.45),('seed4',)+center_of(4,n)+(1.,)]:
        S=march(s*c,P,L=40.); D=S['D']; R,h,ph=S['R'],S['h'],S['ph']; a=S['g']/S['gb']-1; th=h-ph; U=np.arange(n)*D
        i=n//5; k=slice(int(.3/D),None); ls=np.log(R[k,i]); I=lambda f:np.trapezoid(f[k,i],ls)
        e1=I(th**2)-(I(h**2-ph**2)-(ph[-1,i]**2-ph[k,i][0]**2))
        Rp,Rm=np.roll(R[-3],-1)*np.exp(-D),np.roll(R[-1],1)*np.exp(D); pp,pm=np.roll(ph[-3],-1),np.roll(ph[-1],1); be=(Rp*pp-Rm*pm)/(Rp-Rm); dt=-(np.log(Rp)-np.log(Rm))/2; av=lambda f:(f*dt).sum()/P; ze=ph[-2]-be
        M=np.ptp(s*c)/2; Dm=abs(np.gradient(s*c,D)).max(); Rs=(.5*4**(M*M)*np.exp(Dm**2/2+M*M))**(1/(1-M*M)) if M<1 else np.inf
        print(n,nm,s,'M %.4f | outgoing identity error %.1e of %.3f | on C: <a> %.5f <zeta^2> %.5f <beta^2>-<phi^2> %.5f | R_C max %.4f, bound R* %.3g'%(M,e1,I(th**2),av(a[-2]),av(ze**2),av(be**2)-av(ph[-2]**2),R[-1].max(),Rs),flush=True)
    c=thr(n); ds=1e-3
    for s in np.arange(.74,1.001,.02):
        A,B=[march(q*c,P0,L=30.) for q in (s-ds,s+ds)]; mu=[1-Z['gb']/Z['g'] for Z in (A,B)]; d=(mu[1]-mu[0])/2/ds; k=np.unravel_index(d.argmin(),d.shape); print(n,'s %.2f min dmu/ds at fixed (U,V) %.4f at l %.2f U %.2f; on C min %.4f max %.4f; d supmu/ds %.3f'%(s,d.min(),k[0]*A['D'],k[1]*A['D'],d[-1].min(),d[-1].max(),(mu[1].max()-mu[0].max())/2/ds),flush=True)
