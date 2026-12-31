"""|(O+s)^-1 L(s)h| for the stored doubles h, w, mu, s: integers (../exact.py) for L(s)h, Arb for (O+s)^-1. args: cfg RefAplusB.dat
The background is RT's file truncated to |m|<140, |n|<320 and to multiples of 2^-400 (mu also); d0 bounds the distance to the RT solution in the RT norm."""
import sys,json,os,time; sys.path.insert(1,'..')
from common import *
import flint
from exact import residual
from fractions import Fraction as Fr
flint.ctx.prec=500; arb,acb,q_=flint.arb,flint.acb,flint.fmpq; cf=json.load(open(sys.argv[1])); z=np.load(cf['ref']); w,h=z['w'],z['a']; mu,s=float(z['mu']),float(z['s']); assert s==SH
e=400; M,N=w.shape[1:]; h=np.pad(h,((0,0),(0,M-h.shape[1]),(0,N-h.shape[2]))); Q=np.vectorize(lambda x:round(Fr(float(x))*2**e),otypes=[object]); I=lambda C:[(Q(c.real),Q(c.imag)) for c in C]
H=I(h); import re; hd,rest=open(sys.argv[2]).read().split('MultiField\nnum_comp 4\n'); mi=int(re.search(r'coeff (-?\d+)',hd).group(1))>>250; assert abs(mi/2**e-mu)<1e-16; W=[]; d0=0.
for p in rest.split('Field\n')[1:]:
    q=re.findall(r'\((-?\d+),(-?\d+)\)',p); assert len(q)==450*1350 and 'TwoExp -650' in p; a=[[[int(c[k])>>250 for c in q[r*1350:r*1350+N]] for r in range(M)] for k in (0,1)]; W.append(tuple(np.array(x,object) for x in a))
    mm,nn=np.arange(450)[:,None],np.arange(1350)[None]; ab=np.array([abs(int(c[0]))/2**650+abs(int(c[1]))/2**650 for c in q]).reshape(450,1350)*np.where(mm==0,1,2)*np.where(nn==0,1,2)*(65/64)**mm*1.25**nn; d0+=ab[M:].sum()+ab[:M,N:].sum()
d0=d0*(1+1e-9)+2.**-277+2.**-398*4*M*N*4*(65/64)**M*1.25**N; print('d0',d0,flush=True)
assert all(H[0][k][:,::2].any()==False for k in (0,1)) and not any(H[i][1][0].any() for i in range(4)) and not any(H[i][k][(1 if i<3 else 0)::2].any() for i in range(4) for k in (0,1))
P=residual([(a+c,b+d) for (a,b),(c,d) in zip(W,H)],mi,e); R=residual([(a-c,b-d) for (a,b),(c,d) in zip(W,H)],mi,e); den=8*2**(2*e); sa,ma=arb(s),arb(mu); k1,k2=arb(cf['k1']),arb(cf['k2']); tot=arb(0); L1=arb(0)
for i in range(4):
    MM,NN=P[i][0].shape; sp=2 if i==0 else 1
    for m in range(int(SM[i]),MM,2):
        t=[acb(0)]*(NN+3); y1=[acb(0)]*(NN+3); hh=arb(m)/2; line=arb(0)
        for n in range(NN-1,-1,-1):
            y=acb(arb(q_(int(P[i][0][m,n]-R[i][0][m,n]),den)),arb(q_(int(P[i][1][m,n]-R[i][1][m,n]),den)))
            if m<M and n<N: v=acb(arb(q_(int(H[i][0][m,n]),2**e)),arb(q_(int(H[i][1][m,n]),2**e))); y+=sa*v; L1+=(abs(v.real)+abs(v.imag))*k2**n*k1**m*(1 if n==0 else 2)*(1 if m==0 else 2)*arb(cf['g'][i])
            y1[n]=y; LL=acb(ma*(n+1)+sa,hh); t[n]=(y-y1[n+sp])/LL-acb(ma*(n+(sp==2))-sa,-hh)/LL*t[n+sp]; line+=(abs(t[n].real)+abs(t[n].imag))*k2**n*(1 if n==0 else 2)
        tot+=line*k1**m*(1 if m==0 else 2)*arb(cf['g'][i])
# quantization of w and h to 2^-400: at most 2^-400 per coefficient; allowance
al=arb(2)**-400*M*N*8*k1**(2*M)*k2**(2*N)*1000
r=tot+al*(1+L1); print('r0 =',r.str(8),' |h| =',L1.str(8),'allowance',al.str(3)); json.dump(dict(r0=float(r.upper())*(1+1e-12),h=float(L1.upper())*(1+1e-12),d0=d0,dmu0=2.**-277+2.**-400),open('r0_'+os.path.basename(sys.argv[1]),'w'))
