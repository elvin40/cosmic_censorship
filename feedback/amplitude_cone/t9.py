"""Phase-dependent cone on the threshold solution. (c^2)'=m(c,t)-delta with m from t4/inst; a closed solution with a positive integral of s gives growth.
delta>0 is chosen so that c^2 is periodic. Reports c(T), mean of s (lower bound for the rate per t). Both data families; three resolutions. Then the same weight on n=0..7 at constant c."""
from ac import *; from t5 import bode,ZK
from multiprocessing import get_context
CG=np.arange(.1,.96,.025)
def tab(a): h,M,deg,w=a; return [(q[0],q[2]) for q in inst(numbers(Ops(M),h,w,deg),CG)]
if __name__=='__main__':
    PW=((1.,1.),(1.5,2.)); P=get_context('fork').Pool(8)
    for tag in TAGS[:2]:
        B,St=bgrun(tag,128,Tend=7.8)
        for M,deg,NT in ((48,16,36),(64,24,72),(96,36,72)):
            S0=[state(B,St,T,M) for T in 4.0+np.arange(NT+1)*HE/NT]; t=np.array([-np.log(q[2]) for q in S0])
            for p,r in PW:
                w=YQ**p*(1-YQ)**r; R=np.array(P.map(tab,[(q[1],M,deg,w) for q in S0],2)); m,s=R[:,:,0],R[:,:,1]; sub=8
                def go(y,dl,j0=0,full=False):
                    y0=y; I=0; path=[]
                    for i in [(j0+a)%NT for a in range(NT)]:
                        path.append((i,np.sqrt(y)))
                        for u in range(sub):
                            z=u/sub; f=lambda y,z:(1-z)*np.interp(np.sqrt(y),CG,m[i])+z*np.interp(np.sqrt(y),CG,m[i+1]); d=(t[i+1]-t[i])/sub; k1=f(y,z)-dl; y1=y+d*k1
                            if not .012<y1<.9: return (-1,0,path)
                            I+=d*((1-z)*np.interp(np.sqrt(y),CG,s[i])+z*np.interp(np.sqrt(y),CG,s[i+1])); y+=d/2*(k1+f(y1,z+1/sub)-dl)
                    return y-y0,I/(t[-1]-t[0]),path
                best=None
                for j0 in range(0,NT,NT//18):
                    for c in np.arange(.3,.92,.05):
                        g=go(c*c,0,j0)
                        if g[0]<=0: continue
                        a,b=0,1.
                        for _ in range(30):
                            z=(a+b)/2; e=go(c*c,z,j0)[0]
                            if e>0: a=z
                            else: b=z
                        g=go(c*c,a,j0)
                        if best is None or a>best[0]: best=(a,g[1],c,j0,g[2])
                if best is None: print(tag,M,deg,(p,r),'no closed cone'); continue
                pa=sorted(best[4]); print(tag,'M %d deg %d phases %d w=x^%.1f(1-x)^%.1f: strict margin %.3f, mean s %.2f, c between %.2f and %.2f; c(T) at 9 phases'%(M,deg,NT,p,r,best[0],best[1],min(q[1] for q in pa),max(q[1] for q in pa)),[round(float(q[1]),2) for q in pa[::NT//9]],flush=True)
    for n in range(8):
        for M,deg in ((64,20),(96,36)):
            o=Ops(M); h,_=bode(ZK[n],o); l='n %d M %d'%(n,M)
            for nm,w in (('x(1-x)',YQ*(1-YQ)),('x^1.5(1-x)^2',YQ**1.5*(1-YQ)**2),('x^2(1-x)',YQ**2*(1-YQ)),('author',W)):
                d=numbers(o,h,w,deg); r=max(inst(d,CG)); l+=' | %s a1 %+.3f margin %+.3f c %.2f s %.2f'%(nm,d['a1'],*r)
            print(l,flush=True)
