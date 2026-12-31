"""Does the core background converge for long periods?  Fields as functions of X=x/rho_c at times counted from the arrival of the zero of theta at X=1 (sign: that of theta at C after the passage), and at plateau phases t/H from argmin rho_c. usage: names"""
from base import *
nm=sys.argv[1].split(','); XX=np.array([.1,.25,.5,.75,1,1.5,2,3,4]); T=[-1.5,-1.,-.5,-.25,0.,.25,.5,1.,1.5]; O={}
for a in nm:
    c=bgrd(a); s=c.s; n=c.n; E0=None; i=c.i0; best=None; xf=[]
    for j in range(2*n):
        q=(i+j); f=c.sg0**(q//n); th=s.th[q%n]*f; z=np.where((th[1:]*th[:-1]<0)&(s.x[1:]>.1*c.rc[q%n]))[0]; xf.append(s.x[z[-1]]/c.rc[q%n] if len(z) else np.nan)
    xf=np.array(xf); k=np.where((xf[:-1]>1)&(xf[1:]<=1))[0][0]; r=(xf[k]-1)/(xf[k]-xf[k+1]); tf=(k+r)*c.H/n; sC=np.sign(s.th[(i+k)%n][-1]*c.sg0**((i+k)//n)); print(a,'zero of theta at rho_c at t-argmin = %.4f (H %.4f)'%(tf,c.H))
    def F(t):                                                 # t from argmin rho_c
        q=i+t/c.H*n; w=int(np.floor(q/n)); h=c.at(np.array([q/n-w])); th,G,B=s.o.fields(h); g=c.sg0**w; rc=np.interp(q%n,np.arange(n+1),c.rc); E=evm(s.o,XX*rc); a_=G[0]/B[0]-1; ka=(s.o.I@(B[0]*th[0]*s.o.xi))/B[0]; dl=1-B[0,0]/(2*rc); return dict(th=E@th[0]*g*sC,a=E@a_,ka=E@ka*g*sC,Bx=(E@B[0])/(XX*rc),B=(E@B[0])/rc),dl,rc
    O[a]={('f',t):F(tf+t) for t in T}; O[a].update({('p',v):F(v*c.H) for v in (.1,.2,.3,.4)})
for key in O[nm[0]]:
    print('front time' if key[0]=='f' else 'plateau phase t/H','%.2f'%key[1],'| d log rho_c/dt:',' '.join('%.3f'%O[a][key][1] for a in nm),'| rho_c:',' '.join('%.4f'%O[a][key][2] for a in nm))
    for q in ('th','ka','a','Bx'):
        print('   %-3s'%q,' ; '.join('%s '%a+' '.join('%6.3f'%v for v in O[a][key][0][q]) for a in nm),'| max diff '+' '.join('%.3f'%abs(O[a][key][0][q]-O[b][key][0][q]).max() for a,b in zip(nm,nm[1:])))
