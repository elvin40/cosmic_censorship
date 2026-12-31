"""Background: correctly rounded doubles of RT's RefAplusB.dat, |m|<140,|n|<320, and a bound of the distance to the RT solution in the RT norm (65/64,5/4,g=1). RT (Section 5): |true-(A+B)|<=2^-277."""
import re,sys,numpy as np
f=open(sys.argv[1]).read(); M,N=140,320; h,rest=f.split('MultiField\nnum_comp 4\n'); mu=int(re.search(r'coeff (-?\d+)',h).group(1))/2**650; W=[];d=0.
for p in rest.split('Field\n')[1:]:
    assert 'TwoExp -650' in p and 'num_m 450' in p and 'num_n 1350' in p; z=re.findall(r'\((-?\d+),(-?\d+)\)',p); assert len(z)==450*1350; q=np.array([[int(a)/2**650,int(b)/2**650] for a,b in z]); c=(q[:,0]+1j*q[:,1]).reshape(450,1350); W.append(c[:M,:N]); m,n=np.arange(450)[:,None],np.arange(1350)[None]
    wt=np.where(m==0,1,2)*np.where(n==0,1,2)*(65/64)**m*1.25**n; a=(abs(c.real)+abs(c.imag))*wt; d+=a[:M,:N].sum()*2.**-52+a[M:].sum()+a[:M,N:].sum(); print('norm',a.sum(),'tail',a[M:].sum()+a[:M,N:].sum())
d=d*(1+1e-9)+2.**-277; W=np.array(W); print('mu',repr(mu),'distance bound',d); np.savez_compressed('data/bg1.npz',mu=mu,w=W,dist=d,dmu=mu*2.**-53+2.**-277)
i=W; par=[(0,0,1),(1,0,0),(2,0,0),(3,1,0)]; assert not W[0][:,::2].any() and not W[0][1::2].any() and not W[1][1::2].any() and not W[2][1::2].any() and not W[3][::2].any()
