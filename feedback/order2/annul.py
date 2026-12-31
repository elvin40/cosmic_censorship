"""Annular data (h=0 for v<V1): point sources (t,rho), t<V1, rho>V1; responses I and H-type sign at labels y<=V1 (before any wave reaches the center).
Reports min over sources and labels of I(y,v)/J(v) and of I_y sign, amplitude up to the first cone with mu near 1 on y<=V1."""
import numpy as np,red
def prof(nm,v,V1):
    s=np.clip((v-V1)/(1-V1),0,None);b=np.clip(s/.15,0,1);b=b*b*(3-2*b)
    return {'step':b,'ramp':s,'osc':np.sin(9*s)*b,'pulse':b*np.exp(-((s-.3)/.2)**2),'neg':b*np.cos(5*s)}[nm]
def go(N=161):
    v=np.linspace(0,1,N)
    for V1 in (.3,.6,.8):
        i1=int(round(V1*(N-1)))
        for nm in ('step','ramp','osc','pulse','neg'):
            f=prof(nm,v,v[i1])
            for a in (.5,1.,1.5,2.,3.,5.,8.):
                h=a*f;d=v[1];mn=9.;arg=None;bad=False
                for i in (0,i1//2,3*i1//4):
                    for j in range(i1+2,N-2,max(1,(N-i1)//10)):
                        es=np.zeros((N,N));es[i,j]=1/d/d*(2 if i==0 else 1);K,I,P,KK,II=red.run(v,h,np.zeros(N),es,True)
                        J=II[i+1,j+2:]   # just after the source
                        B=II[i+1:i1+1,j+2:]
                        if not np.isfinite(B).all() or not np.isfinite(KK[i1]).all() or (i1>1 and KK[i1].max()==0): bad=True;break
                        q=B/J;m=np.nanmin(q)
                        if m<mn: mn=m;k=np.unravel_index(np.argmin(q),q.shape);arg=(v[i],v[j],v[i+1+k[0]],v[j+2+k[1]],KK[i+1+k[0],j+2+k[1]])
                    if bad: break
                if bad: print(V1,nm,a,'singular');break
                print(V1,nm,'a=%.1f min I/J %.4f'%(a,mn),'at t,rho,y,v,K',np.round(arg,3) if arg else '',flush=True)
go()
