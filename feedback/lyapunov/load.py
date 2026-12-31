import numpy as np,glob
def load(fn,cut=1e-4):
    z=np.load(fn); t,a=z['t'],z['c'][:,0]; b=np.r_[0,np.cumsum(np.diff(t)*(1-(a[1:]+a[:-1])/2))]; m=np.maximum.accumulate(b)+np.log(max(float(z['w']),1e-11))<np.log(cut); n=int(np.argmin(m)) if not m.all() else len(m)
    return dict(t=t[:n],G=z['G'][:n].astype(float),F=z['F'][:n].astype(float),P=z['P'][:n] if 'P' in z.files else None,c=z['c'][:n],b=b[:n],err=float(z['err']),fn=fn)
