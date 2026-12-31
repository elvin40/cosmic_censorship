"""Tests 1.1 to 1.3. Usage: delay.py tag M"""
from spectrum import *
tag=sys.argv[1];M=int(sys.argv[2]);B,S=bgrun(tag,128,11.5);Tof=lambda s:-np.log(B.us-s[0]); yy=np.linspace(0,1,401)
E=lambda o,y:np.cos(np.outer(np.arccos(np.clip(2*y-1,-1,1)),np.arange(o.N)))@o.C
# peak events of mu inside the domain
Ts=np.array([Tof(s) for s in S]); xx=np.linspace(0,1,1201); Ex=E(B.o,xx); mm=[];yp=[]
for s in S:
    b,g,gb=B.o.geo(s[2]);m=Ex@(1-gb/g);k=min(max(m.argmax(),1),1199);q=(m[k+1]-m[k-1])/(2*(2*m[k]-m[k+1]-m[k-1]));mm.append(m[k]+q*(m[k+1]-m[k-1])/4);yp.append((k+q)/1200*s[1])
mm=np.array(mm);rp=np.array(yp); ok=(Ts>2.2)&(Ts<9.3); j=[i for i in range(2,len(mm)-2) if ok[i] and mm[i]==mm[max(i-20,0):i+21].max()]
gbS=[B.o.C@B.o.geo(s[2])[2] for s in S]
def arrive(i,r,full=False):                         # T at which the ingoing ray from (S[i],r) reaches the center
    gb=lambda k,r:np.cos(np.arccos(np.clip(2*min(max(r,0)/S[k][1],1)-1,-1,1))*np.arange(B.N))@gbS[k]
    while i<len(S)-1:
        du=S[i+1][0]-S[i][0];k1=gb(i,r)/2;rn=r-du/2*(k1+gb(i+1,r-du*k1)/2)
        if rn<=0: return -np.log(B.us-S[i][0]-du*r/(r-rn))
        r=rn;i+=1
    return np.nan
TP=[Ts[i] for i in j]; T0=TP[1]
def modes(T):
    P,C,h,R,u,Tb=hmap(B,S,T,M); w,V=np.linalg.eig(P); W=np.linalg.inv(V); p=lambda z:np.argmin(abs(w-z)); return C,h,R,u,Tb,w,V,W,[np.argmax(abs(w)),p(np.exp(HE)),p(1),p(-1)]
def obs(o,h,D):                                     # dmu, dh, dtheta on the uniform grid y
    e=E(o,yy);b=o.B@h;g=np.exp(o.J@(o.x*b*b));gb=o.A@g;db=o.B@D;dg=g[:,None]*(o.J@(2*(o.x*b)[:,None]*db));dgb=o.A@dg
    return e@(-dgb/g[:,None]+(gb/g**2)[:,None]*dg),e@D,e@(o.x[:,None]*db),e@(1-gb/g)
def norms(o,h,D): m,d,t,mu=obs(o,h,D); return np.array([abs(m).max(0),np.sqrt((d**2).mean(0)),np.sqrt((t**2).mean(0)),np.sqrt((m**2).mean(0)),np.sqrt((d**2*yy[:,None]**2).mean(0))])
NN=['max|dmu|','L2 dh','L2 dtheta','L2 dmu','L2 r dh']
if __name__=='__main__':
    print('## 1.3 peak events: T, r/r_cone, mu, T of arrival at center, travel time')
    for i in j:
        ta=arrive(i,rp[i]); k=np.argmin(abs(Ts-ta)); print('  %.4f %.4f %.4f %.4f  dT=%.4f   r_max/r_cone at the arrival time %.3f'%(Ts[i],rp[i]/B.rc(Ts[i]),mm[i],ta,ta-Ts[i],rp[k]/B.rc(Ts[k])))
    print('  peak spacing',np.diff(TP))
    i=j[1]; tt=[(y,arrive(i,y*B.rc(Ts[i]))-Ts[i]) for y in (.1,.2,.3,.4,.5,.6,.7,.8,.9,.95)]; print('  travel time to center from r/r_cone at the peak phase:',' '.join('%.2f:%.3f'%q for q in tt))
    print('  r/r_cone=0.4, other phases:',' '.join('%.2f:%.3f'%(f,arrive(k,.4*B.rc(Ts[k]))-Ts[k]) for f in np.arange(0,1,.125) for k in [np.argmin(abs(Ts-T0-f*HE))]))
    C,h,R,u,Tb,w,V,W,ix=modes(T0); v=V[:,ix[0]].real[:,None]; out=march(C,h,R,u,Tb+2.2*HE,D=v,store=4,trim=False)[1]
    Tm=np.array([Tof(s) for s in out]);nm=np.array([norms(C.o,s[2],s[3])[:,0] for s in out]); ph=np.linspace(.1,1.1,161)[:-1]; rates=[]
    print('## 1.1 leading rate',np.log(abs(w[ix[0]]))/HE,' phase 0 = peak of mu, phase in units of one half echo')
    for q in range(5):
        f=CubicSpline(Tm,np.log(nm[:,q]));r=f(T0+ph*HE,1);rates.append(r);so=np.sort(np.maximum(r,0))[::-1];cs=np.cumsum(so)/so.sum()
        top=lambda a:(np.searchsorted(cs,a)+1)/160
        npk=[(round(float(ph[i]%1),2),round(float(r[i]),2)) for i in range(160) if r[i]>r[i-1] and r[i]>=r[(i+1)%160]]
        r2=f(T0+(ph[:150]+1)*HE,1)
        print('  %-10s mean %.3f min %.2f max %.2f std %.2f | time fraction for 50%%/90%% of growth %.2f/%.2f (uniform .50/.90) | fraction of time with rate<1: %.2f | maxima (phase,rate) %s | next half echo rms change %.3f'%(NN[q],r.mean(),r.min(),r.max(),r.std(),top(.5),top(.9),(r<1).mean(),npk,np.sqrt(np.mean((r2-r[:150])**2))))
    print('  correlation of rates between norms\n',np.round(np.corrcoef(rates),2))
    print('  phase  rate(5 norms)   r/rc and mu at max|dmu|   r/rc and mu at max|dh|  max mu, r/rc of max mu')
    for p in np.arange(.125,1.12,.0625):
        s=out[np.argmin(abs(Tm-T0-p*HE))];m,d,t,mu=obs(C.o,s[2],s[3]);a,c=abs(m[:,0]).argmax(),abs(d[:,0]).argmax()
        print('  %.3f '%(p%1),' '.join('%5.2f'%np.interp(p,ph,r) for r in rates),'  %.2f %.3f   %.2f %.3f   %.3f %.2f'%(yy[a],mu[a],yy[c],mu[c],mu.max(),yy[mu.argmax()]))
    rad=np.array([.1,.2,.3,.4,.5,.6,.7,.8,.9]);wd=.06; rows=[]; K=len(rad)
    print('## 1.2 inside: bump dh=exp(-((r/rc-y0)/%.2f)^2). c = max|dmu| of the excited growing mode at phase 0, scaled back to Tinj with exp(-lam dT)'%wd)
    print('  phase y0 |  c  | lag to within 10%: raw, gauge modes removed (max dmu; L2 dh) | light time to center')
    for p in np.arange(.125,1.12,.125):
        C,h,R,u,Tb,w,V,W,ix=modes(T0+p*HE); y=C.o.x*R/B.rc(Tb); G=V[:,ix].real; W4=W[ix].real
        D0=np.exp(-((y[:,None]-rad)/wd)**2); c=W4@D0; clean=D0-G[:,1:]@c[1:]
        o2=march(C,h,R,u,Tb+2.6*HE,D=np.hstack([G[:,:1],D0,clean]),store=10,trim=False)[1]; tt=np.array([Tof(s) for s in o2])
        Tref=T0+(1 if p<1 else 2)*HE; s0=o2[np.argmin(abs(tt-Tref))]; nv=norms(C.o,s0[2],s0[3][:,:1])[0,0]*np.exp(-LAM*(Tref-Tb)); dist=[]
        for s in o2:
            X=s[3];ref=X[:,:1]*c[0]; n=norms(C.o,s[2],np.hstack([ref,X[:,1:1+K]-ref,X[:,1+K:]-ref])); dist.append(np.r_[n[0,K:]/np.tile(n[0,:K],2),n[1,K:]/np.tile(n[1,:K],2)])
        dist=np.array(dist); i0=np.argmin(abs(Ts-Tb)); last=[(tt[np.where(d>.1)[0][-1]] if (d>.1).any() else Tb)-Tb for d in dist.T]
        for q in range(K):
            tc=arrive(i0,rad[q]*B.rc(Tb))-Tb
            rows.append((p%1,rad[q],c[0,q]*nv,last[q],last[K+q],last[2*K+q],last[3*K+q],tc)); print('  %.3f %.1f | %8.3f | %.2f %.2f ; %.2f %.2f | %.2f'%rows[-1],flush=True)
    a=np.array(rows);np.save(f'inject_{tag}_{M}.npy',a)
    print('  rms c over phase by radius',[(float(q),round(float(np.sqrt(np.mean(a[a[:,1]==q,2]**2))),3)) for q in rad]); print('  rms c over radius by phase',[(float(q),round(float(np.sqrt(np.mean(a[a[:,0]==q,2]**2))),3)) for q in np.unique(a[:,0])])
    a=a[np.isfinite(a[:,7])&(a[:,3:7].max(1)<4.3)]; print('  bumps with lag inside the 4.48 window and finite light time:',len(a))
    for n,cidx in (('raw,max dmu',3),('gauge removed,max dmu',4),('raw,L2 dh',5),('gauge removed,L2 dh',6)):
        f=np.polyfit(a[:,7],a[:,cidx],1); print('  lag (%s) vs light time to center: slope %.2f intercept %.2f correlation %.2f; median lag %.2f, median lag-light time %.2f, 10-90%% %.2f..%.2f; lag<light time in %d of %d'%(n,*f,np.corrcoef(a[:,7],a[:,cidx])[0,1],np.median(a[:,cidx]),np.median(a[:,cidx]-a[:,7]),*np.percentile(a[:,cidx]-a[:,7],[10,90]),(a[:,cidx]<a[:,7]).sum(),len(a)))
