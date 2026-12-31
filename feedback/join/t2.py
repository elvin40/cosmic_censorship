# (a) collapse sign: first trapped sphere r_T against distance; (b) dispersal sign: sup r|h_r| and tail on the cone after exit; three exteriors
from lib import *
from numpy import *
R,c=9.,2.9014;B=0.35
core=lambda v:exp(-((v-1)/B)**2)*v
ext={'none':lambda v:0*v,'dispersing':lambda v:.55*exp(-((v-5.)/.35)**2),'collapsing':lambda v:1.0*exp(-((v-5.)/.35)**2)}
def grid1(N,eps): return ref.clus(R,N,c,eps,.75)
def run(f,s,N,eps,store=0,trap=True):
    v,vp=grid1(N,eps);X,k=ref.first(vp,atleast_2d(s*f(v)));return v,vp,ref.run(vp,X,k,store,trap,1e9 if not trap else .7,12)
def wprof(v,vp,A,h):
    i=2*h;r=A[h,1,0,i:];k=A[h,4,0,i:];rx=A[h,0,0,i:]+vp[i:];m=A[h,3,0,i:]
    mx=gradient(m);th=sqrt(maximum(2*k*mx,0))/abs(rx);sg=ones(len(th))
    for j in range(2,len(th)):                     # sign by linear continuation
        p=2*th[j-1]*sg[j-1]-th[j-2]*sg[j-2];sg[j]=sg[j-1] if abs(p-th[j]*sg[j-1])<=abs(p+th[j]*sg[j-1]) else -sg[j-1]
    th=th*sg;w=th+r*gradient(th)/rx;return r,th,w,2*m/maximum(r,1e-300)
if __name__=='__main__':
    out=[]
    for en,e in ext.items():
        f=lambda v:core(v)+e(v)
        # own threshold of the core on this grid
        N,eps=2401,2e-3;lo,hi=1.39,1.40
        for _ in range(44):
            m=(lo+hi)/2;v,vp,(A,E,C,T,last,n)=run(f,m,N,eps,0,True)
            coll=(isfinite(T[0]) and T[2]<.5) or (not isfinite(T[0]) and v[last]<c+.02)
            if coll: hi=m
            else: lo=m
        s0=(lo+hi)/2;print('##',en,'s*',s0,'sup r|h_r| of exterior data',max(abs(v*gradient(s0*f(v),v))[v>3.3]),flush=True)
        for d in 10.**-arange(2,11):
            v,vp,(A,E,C,T,last,n)=run(f,s0*(1+d),N,eps,0,True);row=dict(ext=en,side='+',d=d,u=v[int(T[0])] if isfinite(T[0]) else None,rT=T[2],scaled=T[2]/d**gam,cons=T[5]);out.append(row);print(row,flush=True)
        for d in 10.**-arange(2,9,2):
            v,vp,(A,E,C,T,last,n)=run(f,s0*(1-d),N,eps,2,True)
            # cones after exit: vertex label between c and c+... ; report sup w on r<0.3 on the first cones where it is < 0.44, and the tail by decades of r
            rep=None
            for h in range(searchsorted(v[::2],c-.05),last//2):
                r,th,w,mu=wprof(v,vp,A,h);q=(r<.3)
                if q.sum()<20: break
                W=nanmax(abs(w[3:][q[3:]]))
                if W<.44 and v[2*h]>c-1e-1 and r[3]<1:
                    if rep is None: rep=(v[2*h],W)
                    L=[(10.**-j,float(nanmax(abs(w[3:][(r[3:]<10.**-j)&(r[3:]>10.**-(j+1))]),initial=nan) if ((r[3:]<10.**-j)&(r[3:]>10.**-(j+1))).any() else nan)) for j in range(0,5)]
                    if v[2*h]>c+1.5*d**gam*3: break
            row=dict(ext=en,side='-',d=d,first=rep,cone=v[2*h],tail=L if rep else None,later_trapped=(v[int(T[0])],T[2]) if isfinite(T[0]) else None,last=v[last],mumax=float(nanmax(C[:,4])));out.append(row);print(row,flush=True)
        json.dump(out,open('t2.json','w'),default=float)
