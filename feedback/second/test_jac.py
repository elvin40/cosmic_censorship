"""Jacobian against central differences"""
from refdata import *
h,x,H,XL=load_thr(); s=Two(8,ln=np.load('sol/lines_thr.npz')['ln'],xm=.4,rtol=1e-13); u=from_h(s,h,x,H,XL); r,J=s.jac(u); assert np.allclose(r,s.res(u),atol=1e-9)
for j in range(0,s.n,5): d=np.zeros(s.n); d[j]=1e-5; f=(s.res(u+d)-s.res(u-d))/2e-5; assert abs(f-J[:,j]).max()<5e-4*(1+abs(f).max()),(j,abs(f-J[:,j]).max())
d=np.zeros(s.n); d[-1]=1e-5; print('H column error',abs((s.res(u+d)-s.res(u-d))/2e-5-J[:,-1]).max(),'max',abs(J[:,-1]).max())
