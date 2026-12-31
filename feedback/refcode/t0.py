from ref import *;import time,sys
sys.path.insert(0,'../review_four');import importlib;import s4
f=lambda v:v*np.exp(-((v-1.2)/.35)**2);s0=s4.thr(*s4.lin(3.,801),f(s4.lin(3.,801)[0]));print('s0',s0)
for x in (.3,.6,.95,.99):
    p=[]
    for N in (101,201,401,801,1601):
        v,vp=lin(3.,N);t=time.time();A,E,C,T,last,n=go(v,vp,x*s0*f(v));t=time.time()-t;K=Klog(E,vp[::2])[0];p.append(K[[(N-1)//4,3*(N-1)//8,(N-1)//2]]);
        print(x,N,last,n,'K',p[-1],'res %.2e all %.2e  k/r_x-1 %.2e t %.2f'%(np.nanmax(C[:,3]),np.nanmax(C[:,8]),np.nanmax(abs(C[:,2])),t))
    k=s4.run(v,vp,s4.ser(x*s0*f(v)),False,False)[2][0][[(N-1)//2,3*(N-1)//4,N-1]]
    d=[abs(p[i]-p[i+1]) for i in range(4)];print('diffs',d,'ratios',[d[i]/d[i+1] for i in range(3)],'vs s4',abs(k-p[-1]))
for x in (1.01,1.1,1.5,3):
    for N in (201,401,801):
        v,vp=lin(3.,N);A,E,C,T,last,n=go(v,vp,x*s0*f(v),trap=True);print(x,N,'last',last/(N-1)*3,'n',n,'T',T[0]/(N-1)*3,T[1]/(N-1)*3,T[2:])
