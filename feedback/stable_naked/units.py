"""Integer data of each known smooth solution over one period: maxima of a on C, zeros of theta on C, zeros of the central rate; swing of phi_c. units.py"""
from newt import *; import glob
S_={'1':('../rising/st/ref_CT_37.json',True),'2':('../rising/st/ref_L_21.json',True),'3':('../rising/st/ref_HT_22.json',True),'P=3.940':('../rising/st/ref_E_28.json',False),'P=9.227':('sol/D2_34.json',False),'P=4.580':('sol/D3_4.json',False)}
for f in sorted(glob.glob('sol/W_*.json')): S_[f]=(f,False)
def cnt(f): d=np.diff(np.r_[f,f[0]]); d=d[abs(d)>1e-12]; return int(np.sum((d>0)&(np.roll(d,-1)<=0)))
for n,(f,alt) in S_.items():
    u=np.array(json.load(open(f))[-1]['u']); K_=(len(u)-2)//2; s=G(K_,4*K_+32,alt); w1,w2=s.lines(u); R,inf,_=s.res(u[:,None],w1,w2); q=inf[0]; P=np.exp(u[-1])*(2 if alt else 1); up=lambda z,odd:np.real(np.fft.ifft(np.pad(np.fft.fftshift(np.fft.fft(z)),(len(z)*4,len(z)*4-0))[0:0])) if 0 else z
    a=q['a']; th=q['th0']; dpc=s.Od@(np.r_[u[K_:2*K_]*s.w,-u[:K_]*s.w])/np.exp(u[-1])+u[-2]; m=2 if alt else 1
    if alt: a2=np.r_[a,a]; th2=np.r_[th,-th]; dp=np.r_[dpc,-dpc]
    else: a2,th2,dp=a,th,dpc
    zz=lambda z:int(np.sum(z*np.roll(z,-1)<0)); aa=np.sort(a2[(a2>np.roll(a2,1))&(a2>=np.roll(a2,-1))]).round(3)
    print('%-22s P %.4f <a> %.4f kap %.4f kapP %.4f | maxima of a on C: %d %s | zeros of theta on C %d | zeros of dphi_c/dU %d, maxima of |dphi_c/dU| %d'%(n,P,q['am'],u[-2],u[-2]*P,cnt(a2),aa,zz(th2),zz(dp),cnt(abs(dp))),flush=True)
