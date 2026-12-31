"""Test 1. Circular cones about the amplitude axis, one half echo, all norms, all cases. Data: polynomials of degree DEG; images projected mod translation in the image norm."""
from sc import *; from css576 import guess,newton
def test(N0,N1,P,h0,h1,hu0,hu1,H,quot=True):
    Z=reduced(N0,[hu0] if quot else []); R=lambda N,hu,F:F-(np.outer(hu,(hu@N@F))/(hu@N@hu) if quot else 0)
    a=Z.T@N0@R(N0,hu0,h0[:,None])[:,0]; ha=np.linalg.norm(a); a/=ha; PZ=R(N1,hu1,P@Z); x1=R(N1,hu1,h1[:,None])[:,0]; x1/=np.sqrt(x1@N1@x1); l1=x1@N1@PZ; G1=PZ.T@N1@PZ
    best=(-9,)
    for c in CS:
        q0=np.outer(a,a)-c*c*np.eye(len(a)); q1=np.outer(l1,l1)-c*c*G1
        for t in np.geomspace(.01,2e4,100):
            m=np.linalg.eigvalsh(q1-t*q0)[0]/t
            if m>best[0]: best=(m,c,t)
    ok=[(c,t) for c in CS for t in np.geomspace(.01,2e4,100) if np.linalg.eigvalsh(np.outer(l1,l1)-c*c*G1-t*(np.outer(a,a)-c*c*np.eye(len(a))))[0]>0]
    return 'margin %+.3f c %.2f t %.1f'%best+(' | INVARIANT c in [%.2f,%.2f], rate>=%.2f'%(min(o[0] for o in ok),max(o[0] for o in ok),np.log(max(o[1] for o in ok))/2/H) if ok else '')
def css(k2,M=48):
    o=Ops(M); h,_,_=newton(o,guess(k2,o)); k,a,Kg=lin(o,h,np.eye(M),(1,1,1)); return o,h-h[0],Kg/(-a),k/(-a)
if __name__=='__main__':
    for k2 in (1/3,.5761319757,.6968790018,.7655895725):
        o,h,L,_=css(k2); hu=(lambda pu:pu+o.x*(o.D@pu))(bgf(o,h,1.)[2]); P=sl.expm(L*HE); G=grams(o,h); w=np.linalg.eigvals(L); print('k2 %.4f leading rates'%k2,np.round(np.sort(w.real)[::-1][:5],3))
        for n in G: print('   %-24s'%n,test(G[n],G[n],P,h,h,hu,hu,HE))
    for tag,Ts in ((TAGS[0],np.arange(4.0,5.72,.17)),(TAGS[1],(4.0,4.36,4.8,5.3))):
        B,S=bgrun(tag,128,Tend=7.8)
        for T in Ts:
            K=kit(B,S,T,64); o,h=K['o'],K['h']; h1=-state(B,S,K['T']+HE,64)[1]; hu=lambda h:(lambda pu:pu+o.x*(o.D@pu))(bgf(o,h,1.)[2]); G0,G1=grams(o,h),grams(o,h1); print(tag[4:],'T %.2f'%K['T'])
            for n in G0: print('   %-24s'%n,test(G0[n],G1[n],K['P'],h,h1,hu(h),hu(h1),HE),flush=True)
