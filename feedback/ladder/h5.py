"""solution 5: Newton homotopy from the center field extrapolated in n from solutions 2, 3, 4. h5.py out theta dP mode ; coefficients: log amplitude and phase, theta = weight of the second difference"""
import sys; from hom import *; from center import *; from start import sample
out,th,P=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); m=22; C=[];A=[]
for f in ('s2r','s3','s4r'): c,H=cen(f); c=align(c); C.append(np.log(abs(c[:m]))); A.append(np.unwrap(np.angle(c[:m])))
ex=lambda a:2*a[2]-a[1]+th*(a[2]-2*a[1]+a[0]); la,pa=ex(C),ex(A); K=48; e=np.arange(1,K-m+1); la=np.r_[la,la[-1]+(la[-1]-la[-4])/3*e]; pa=np.r_[pa,pa[-1]+(pa[-1]-pa[-4])/3*e]; c=np.exp(la+1j*pa); H=P/2
s,h=sample(np.r_[c.real,-c.imag],H,480,10,20,.006,ndn=256); q=s.cone(h,H); print('seed P',P,'amp',abs(c[:4]).round(3),'P(1-a) %.5f flux %.1e'%(q['P1a'],q['flux']),'tails %.1e %.1e'%s.tails(h),'1-amax',1-q['a'].max(),flush=True)
h,H,ok=homotopy(s,h,H,out=out); save(out,s,h,H); q=s.cone(h,H); print(out,ok,'P %.10f <a> %.10f P(1-a) %.10f flux %.1e tails %.1e %.1e amax %.8f'%((2*H,q['am'],q['P1a'],q['flux'])+s.tails(h)+(q['a'].max(),)),flush=True)
