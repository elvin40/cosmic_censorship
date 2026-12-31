"""Test 5. The cone of the weak theorem, unchanged, on every smooth case: norm N(f)=int (1-x) omega(x) f_x^2 dx, axis h, modulo time translation.
Margins, orientation, rate bound, convergence, more self-similar interiors, common c; instantaneous form and the scalar equation for c^2."""
import sc; from sc import *; from conv import hu_,HE; from axes import gramw,blocks,omega; from circ import css; from css576 import guess,newton; from gen import inst
om=omega(YQ); FC=np.arange(.2,.96,.02); TS=np.geomspace(1,6000,110); W=(1-YQ)*om
def tab(o,P,h0,h1,deg,w=W):
    sc.DEG=deg; a,l,G,b=blocks(o,gramw(o,w),P,h0,h1,h0,h1); I=np.eye(len(a)); R=[]
    for c in FC: m=[np.linalg.eigvalsh(np.outer(l,l)-c*c*G-t*(np.outer(a,a)-c*c*I))[0]/t for t in TS]; j=int(np.argmax(m)); R.append((m[j],c,max([t for t,v in zip(TS,m) if v>0],default=0)))
    return R,b
def show(nm,R,b):
    ok=[r for r in R if r[0]>0]; m=max(R); print('%-30s best margin %+.3f at c=%.2f'%(nm,m[0],m[1]),'| c in [%.2f,%.2f], rate>=%.2f'%(ok[0][1],ok[-1][1],np.log(max(r[2] for r in ok))/2/HE) if ok else '| NOT invariant','| <e1,P e0> %.1f'%b[0],flush=True)
if __name__=='__main__':
    for k2 in (.2,.3,1/3,.40,.45,.5761319757,.6968790018,.7655895725,.8093510178,.8395110413,.8615061528,.8782358640):
        try: o,h,L,_=css(k2,64 if k2>.75 else 48); r=np.sort(np.linalg.eigvals(L).real)[::-1][:4]; show('k2 %.4f rates %s'%(k2,np.round(r,2)),*tab(o,sl.expm(L*HE),h,h,20))
        except Exception as e: print(k2,'no smooth background',repr(e)[:80])
    al={}
    for tag in TAGS:
        B,S=bgrun(tag,128,Tend=7.8)
        for T in np.arange(4.0,5.72,.1):
            K=kit(B,S,T,64); R,b=tab(K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,64)[1],24); show(tag[4:]+' T %.2f'%K['T'],R,b)
            for r in R: al.setdefault(round(r[1],2),[]).append(r[0])
    print('worst margin over all 36 phases at fixed c:',{float(c):round(float(min(v)),3) for c,v in al.items() if .6<c<.86})
    B,S=bgrun(TAGS[0],128,Tend=7.8)
    for T in (4.17,4.85,5.02,5.19,5.53):
        for M,d in ((48,12),(64,32),(96,48),(128,64)): K=kit(B,S,T,M); show('T %.2f M %d deg %d'%(K['T'],M,d),*tab(K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,M)[1],d))
    sc.DEG=20; print('instantaneous form: largest possible d(c^2)/dt that keeps the cone, by c')
    C=(.3,.5,.6,.7,.8,.9)
    for k2 in (1/3,.5761319757,.6968790018,.7655895725): o,h,L,_=css(k2); print('  k2 %.4f'%k2,[round(float(inst(o,h,gramw(o,W),c,1)[0]),3) for c in C])
    TT=np.arange(4.0,5.7227,.0574); st=[state(B,S,T,48)[1] for T in TT]; o=Ops(48); N=gramw(o,W)
    for T,h in list(zip(TT,st))[::3]: print('  T %.2f'%T,[round(float(inst(o,h,N,c,1)[0]),3) for c in C])
    for c0 in (.5,.7,.8,.9):
        c2=c0**2
        for h in st: c2+=(TT[1]-TT[0])*inst(o,h,N,np.sqrt(max(c2,1e-6)),1)[0]
        print('  scalar equation from c=%.2f: c^2 after one half echo %.3f'%(c0,c2))
