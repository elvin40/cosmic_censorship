"""W_4: quick_w4 formula at growing n, extrapolated, against the series of ref and of s4 (independent code)"""
from ref import *;import sys
sys.path[:0]=['..','../review_four'];import quick_w4,s4
tests={'gauss':lambda x:np.exp(-((x-.5)/.15)**2),'x':lambda x:x,'x^2':lambda x:x*x,'two opp':lambda x:np.exp(-((x-.3)/.1)**2)-.7*np.exp(-((x-.7)/.08)**2),'sin':lambda x:np.sin(12*x)}
for n,g in tests.items():
    q=[quick_w4.W24(g(np.linspace(0,1,m)))[1] for m in (401,801,1601,3201)];p=np.log2((q[1]-q[2])/(q[2]-q[3]))
    rr=q[3]+(q[3]-q[2])/(2**p-1);o=[]
    v,vp=lin(1.,401);H=np.zeros((5,401));H[1]=g(v);A,E,C,T,l,_=go(v,vp,H);W=-E[:,-1]/vp[-1];Kc=s4.run(v,vp,H,False,False)[2][:,-1]
    print('%-8s formula n=401..3201'%n,' '.join('%.8f'%x for x in q),'observed order %.2f extrapolated %.8f | ref %.8f | s4 %.8f'%(p,rr,W[4],Kc[4]-Kc[2]**2/2),flush=True)
