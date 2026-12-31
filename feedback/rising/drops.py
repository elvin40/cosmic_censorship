"""K_c over one period: smallest rate per unit U, largest decrease, fraction of time with K_c falling; U=-log(proper time to O). x=-log(V-y) (label): dx=dU*(1+..) not used here."""
from gen import *; import json,glob
def rep(n,u,alt,nts):
    K=(len(u)-2)//2
    for nt in nts:
        s=G(K,nt,alt); q=s.info(u); r=q['rt']; nt4=len(r); T=np.exp(u[-1]); m=2048; f=np.fft.rfft(r); R=np.fft.irfft(np.r_[f,np.zeros(m//2+1-len(f))],m)*m/nt4; Kc=np.cumsum(np.r_[R,R,R])*T/m; D=max(np.max(np.maximum.accumulate(Kc)-Kc),0); print('%-10s nt %d P %.5f <a> %.5f kap %.4f c %.1e rate min %.4f mean %.4f max %.4f | largest decrease %.4f, falling %.1f %% of the time'%(n,nt,q['P'],q['am'],q['kap'],q['c'],R.min(),R.mean(),R.max(),D,100*(R<0).mean()),flush=True)
if __name__=='__main__':
    rep('new',np.array(json.load(open('st/ref_E_28.json'))[-1]['u']),False,(160,224))
    for n in (1,2): z=[json.load(open(f)) for f in glob.glob('st/ref_N[RL]_*.json')]; z=[o for o in z if len(o)==4 and 'q' in o[-1] and abs(o[-1]['q']['P']-(3.44545,7.6963)[n-1])<2e-3]; o=min(z,key=lambda o:o[-1]['q']['c']); rep('sol %d'%n,np.array(o[-1]['u']),True,(160,224))
    rep('sol 3',np.array(json.load(open('st/ref_HT_22.json'))[-1]['u']),True,(160,224))
    for f in sorted(glob.glob('../third/sol/p4_*K24.npz')): u=np.load(f)['u']; rep(f[-14:-4],np.r_[u[:-1],0,u[-1]],True,(160,))
