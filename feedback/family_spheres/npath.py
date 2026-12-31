"""Null slice: optimise a path H_D -> tube for both signs of X at a parameter point (floating point), then verify on boxes with segN."""
from lib import *; from scipy.optimize import linprog
import sys, json, time, os
NP=64; PH=np.arange(NP)*np.pi/NP; NM=12; NV=9      # NM harmonics of gamma, NV harmonics of log p
VB=np.stack([f(2*(j+1)*PH) for j in range(NV) for f in (np.cos,np.sin)],1)
class Pt:
    def __init__(s,ch,e,k):
        s.ch,s.e,s.k=ch,e,k; s.E,s.d=(e,1.) if ch==1 else (1.,e); s.sc=s.E+s.d/4; n=2+2*NM
        i=info(ch,e,k,0); a_,b_,dd=i[1:4]; c2,s2=np.cos(2*PH),np.sin(2*PH); cr=a_+b_*c2+dd*s2; cp=s.E+s.d*(dd*c2-b_*s2)
        s.Xe=fN(ch,e,k,1,1,1.,np.zeros(n),np.eye(n)[1],NM,PH)[:,0]; cols=[s.Xe]
        for j in range(NM):
            w=2*(j+1); c,q=np.cos(w*PH),np.sin(w*PH); cols+=[4*s.d*cr*c-w*cp*q,4*s.d*cr*q+w*cp*c]
        s.M=np.stack(cols,1)
    def Y(s,lt,x): # h4,gamma with X=t*Xe*exp(d V x); X/d-part solved without division by d
        lp=s.d*(VB@x); r=np.linalg.lstsq(s.M,s.Xe*(np.expm1(lp)/s.d if s.d>1e-9 else VB@x),rcond=None)[0]; r[0]=1+s.d*r[0]; return np.exp(lt)*s.sc*r
    def g(s,sg,lt,x):
        y=s.Y(lt,x)*sg; z=1/(1+np.exp(lt)); v=np.r_[z,z*y]; o=fN(s.ch,s.e,s.k,0,sg,1.,v,v,NM,PH); return o[:,1]/(o[:,2]+s.d*np.abs(o[:,3])+1e-300)
    def slp(s,sg,lt,x,stop,it=40,tr=.3):
        v=s.g(sg,lt,x); m=v.min(); n=len(x)
        for _ in range(it):
            if m>stop or tr<1e-4: break
            Jm=np.stack([(s.g(sg,lt,x+1e-6*q)-v)/1e-6 for q in np.eye(n)],1); r=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-Jm,np.ones(NP)],b_ub=v,bounds=[(-tr,tr)]*n+[(None,None)],method='highs')
            if r.x is None: tr/=3; continue
            y=x+r.x[:-1]; w=s.g(sg,lt,y)
            if w.min()>m+1e-5: x,v,m=y,w,w.min(); tr*=1.5
            else: tr/=4
        return m,x
    def move(s,sg,lt,x0,target,it=12):  # smallest change of x (sup norm) that reaches the target margin
        n=len(x0); x=x0; v=s.g(sg,lt,x); best=(v.min(),x)
        for _ in range(it):
            if v.min()>=target*.98: return v.min(),x
            Jm=np.stack([(s.g(sg,lt,x+1e-6*q)-v)/1e-6 for q in np.eye(n)],1); I=np.eye(n); one=np.ones((n,1)); dx=x-x0
            r=linprog(np.r_[np.zeros(n),1.,20.],A_ub=np.block([[-Jm,np.zeros((NP,1)),-np.ones((NP,1))],[I,-one,0*one],[-I,-one,0*one]]),b_ub=np.r_[v-target*1.03,-dx,dx],bounds=[(-.4,.4)]*n+[(0,None),(0,None)],method='highs')
            if r.x is None: break
            a=1.
            while a>.05:
                w=s.g(sg,lt,x+a*r.x[:n])
                if w.min()>v.min(): break
                a/=2
            else: break
            x=x+a*r.x[:n]; v=w
            if v.min()>best[0]: best=(v.min(),x)
        return best
CFG=[(1.,-2.,.8,.25),(.5,-3.,.8,.2),(.5,-4.,.75,.3)]
def make(ch,e,k,cfg=0,top=5.,x0=None):
    step,bot,stop,ris=CFG[cfg]
    p=Pt(ch,e,k); mi,xi=p.slp(1,9.,np.zeros(2*NV) if x0 is None else x0,9); Yi=np.r_[0,p.Y(0.,xi)]; info=[mi]; segs=[]
    for sg in (1,-1):
        x=xi; prev=sg*Yi
        for lt in np.arange(top,bot-1e-9,-step):
            m,x=p.move(sg,lt,x,max(stop*mi,ris*(1-lt))); info.append(m); z=1/(1+np.exp(lt)); nd=np.r_[z,sg*z*p.Y(lt,x)]; segs.append((0,sg,nd,prev)); prev=nd
        segs.append((1,sg,np.zeros_like(prev),prev/prev[0]))
    return segs,min(info),xi
def pre(ch,box,segs,n=96):  # floating-point check at the corners: is the path admissible on the whole cell?
    ph=(np.arange(n)+.5)*np.pi/n
    for e in box[:2]:
        for k in box[2:]:
            for i,s in enumerate(segs):
                for lam in (0.,.25,.5,.75,1.):
                    o=fN(ch,e,k,s[0],s[1],lam,s[2],s[3],NM,ph)
                    if not (o[:,0].min()>0 and o[:,1].min()>0): return False,(i,lam)
    return True,None
def verify(ch,box,segs,maxc=3000,dep=3):
    t=np.zeros(2); p=pre(ch,box,segs)
    if not p[0]: return False,('pre',)+p[1],t
    for i,s in enumerate(segs):
        r,o,tt=segAD(ch,box,s[0],s[1],s[2],s[3],NM,maxc,dep); t+=tt
        if r!=1: return False,(i,r,o.round(4).tolist()),t
    return True,None,t
if __name__=='__main__':
    for ch,e,k in [(1,1,.5),(1,.5,.1),(1,.5,.0),(1,.6,0.),(1,.4,.45),(1,.2,.7),(1,.2,.65),(1,0,.72),(1,0,.95),(1,1,.86),(2,.02,.5),(2,.0,.0),(2,.0,.86)]:
      for cfg in (0,1,2):
        t0=time.time(); segs,m,x=make(ch,e,k,cfg); t1=time.time(); o=[]
        for f in (0,.0025,.005,.01,.02,.04): 
            t2=time.time(); r=verify(ch,(max(e-f,0),e+f,max(k-f,0),k+f),segs,20000); o.append((f,r[0],r[1] if not r[0] else int(r[2]),round(time.time()-t2,2)))
            if not r[0]: break
        print(ch,e,k,cfg,len(segs),'margin',round(m,3),'fit s',round(t1-t0,2),o[-2:],flush=True)
        if o[-1][0]>.0025: break
