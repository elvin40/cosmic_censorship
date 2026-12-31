"""Leading coefficient of the area of a small diamond, independent check on cylindrical waves: psi=s exp(-(R/w)^2), at the axis E^2=24 s^2/w^4, B=0. Predicted 1/1080 from Kasner (diamond.py)."""
from cylq import *
for w,N in ((2.,801),(4.,801),(4.,1601)):
    R=np.linspace(0,8,N);h=R[1]
    for tau in (.8,1.6):
        s=.05;v=[(Atau(Sol(R,q*np.exp(-(R/w)**2),0*R,0*R,0*R,3.),np.array([tau]),h,20)[0]-1) for q in (s,-s)];print('w',w,'N',N,'tau',tau,'1080*(A/(pi tau^2)-1)/(E^2 tau^4) = %.4f'%(1080*np.mean(v)/(24*s*s/w**4*tau**4)))
