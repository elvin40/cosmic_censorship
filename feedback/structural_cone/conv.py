"""Test 1b. Norm int h_x^2 (weight (1-x)^p), amplitude axis: convergence in degree and nodes, fine list of c, orientation, one fixed c for all phases, smaller p."""
import sc; from sc import *; from circ import css
FC=np.arange(.3,.96,.025); TS=np.geomspace(1,3000,70)
def gram(o,p): Ev=o.ev(np.eye(o.N),YQ)@o.D; return Ev.T@((WQ*(1-YQ)**p)[:,None]*Ev)
def hu_(o,h): pu=bgf(o,h,1.)[2]; return pu+o.x*(o.D@pu)
def table(o,N,P,h0,h1,deg):
    sc.DEG=deg; u0,u1=hu_(o,h0),hu_(o,h1); Z=reduced(N,[u0]); a=Z.T@N@h0; a/=np.linalg.norm(a); pr=lambda X:X-np.outer(u1,u1@N@X)/(u1@N@u1)
    PZ=pr(P@Z); x1=pr(h1[:,None])[:,0]; x1/=np.sqrt(x1@N@x1); l=x1@N@PZ; G=PZ.T@N@PZ; I=np.eye(len(a)); r=[]
    for c in FC:
        m=[np.linalg.eigvalsh(np.outer(l,l)-c*c*G-t*(np.outer(a,a)-c*c*I))[0]/t for t in TS]; j=int(np.argmax(m)); ok=[t for t,v in zip(TS,m) if v>0]; r.append((m[j],c,TS[j],max(ok) if ok else 0))
    return r,float(l@a)                               # orientation: component of the image of the axis along the new axis
if __name__=='__main__':
    H=HE
    show=lambda nm,r,s:print('%-34s best %+.3f (c=%.3f) rate>=%.2f | invariant for c in [%.3f,%.3f] | <axis,P axis>=%.1f'%(nm,max(r)[0],max(r)[1],np.log(max(q[3] for q in r if q[3]) )/2/H if any(q[3] for q in r) else np.nan,min([q[1] for q in r if q[0]>0],default=np.nan),max([q[1] for q in r if q[0]>0],default=np.nan),s),flush=True)
    for p in (0,.25,.5):
        print('weight (1-x)^%.2f'%p); allc={}
        for k2 in (1/3,.5761319757,.6968790018,.7655895725,.8093510178):
            o,h,L,_=css(k2); r,s=table(o,gram(o,p),sl.expm(L*HE),h,h,20); show('k2 %.4f'%k2,r,s)
        for tag,Ts in ((TAGS[0],np.arange(4.0,5.72,.1)),(TAGS[1],np.arange(4.0,5.72,.17))):
            B,S=bgrun(tag,128,Tend=7.8)
            for T in Ts:
                K=kit(B,S,T,64); o=K['o']; h1=-state(B,S,K['T']+HE,64)[1]; r,s=table(o,gram(o,p),K['P'],K['h'],h1,24); show(tag[4:]+' T %.2f'%K['T'],r,s)
                for q in r: allc.setdefault(round(q[1],3),[]).append(q[0])
        print('   fixed c for every phase: worst margin',{c:round(min(v),3) for c,v in allc.items() if .5<c<.9})
    B,S=bgrun(TAGS[0],128,Tend=7.8); print('convergence, p=0')
    for T in (4.17,4.85,5.02,5.53):
        for M,d in ((48,12),(48,24),(64,32),(96,48),(128,64)):
            K=kit(B,S,T,M); o=K['o']; h1=-state(B,S,K['T']+HE,M)[1]; r,s=table(o,gram(o,0),K['P'],K['h'],h1,d); show('T %.2f M %d deg %d'%(K['T'],M,d),r,s)
