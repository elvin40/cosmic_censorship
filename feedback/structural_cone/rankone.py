"""Test 7. Split P = sg u m' + P0 on the complement of translation (norm N): sg u m' = leading singular part of the mass-response part of P (difference of P with and without mass response), P0 = the rest.
Scalar inequality (S): (sg <m,u> - p)^2 > 4 p' sg, p=|P0|, p'=|P0' m|, and sg<m,u> > p. It gives the invariant cone |f| <= K <m,f>. Any number of half echoes n; self-similar: time nH."""
import sc; from sc import *; from conv import hu_; from axes import gramw; from main_cone import W; from circ import css
sc.DEG=24
def test(o,P,Pn,h0,h1,H):
    N=gramw(o,W); u0,u1=hu_(o,h0),hu_(o,h1); Z0=reduced(N,[u0]); Z1=reduced(N,[u1]); A=Z1.T@N@P@Z0; A0=Z1.T@N@Pn@Z0; T=Z1.T@N@Z0     # coordinates; T identifies the two frames
    U,s,V=np.linalg.svd(A-A0); u,m,sg=U[:,0],V[0],s[0]; u=T.T@u; R=T.T@A-sg*np.outer(u,m); mu=m@u; mu,sgn=abs(mu),np.sign(mu); p=np.linalg.norm(R,2); q=np.linalg.norm(R.T@m); a=T.T@(Z1.T@N@h1); a/=np.linalg.norm(a)
    ok=sgn>0 and sg*mu>p; d=(sg*mu-p)**2/(4*q*sg)
    rate=''
    if ok and d>1: K=((sg*mu-p)-np.sqrt((sg*mu-p)**2-4*q*sg))/(2*q); rate='rate>=%.2f'%(np.log(sg*mu-q*K)/H)
    return 'sg %7.1f second %5.1f sign %+d <m,u> %.3f p %5.1f p1 %5.1f | ratio (S) %.2f %s %s | cos(u,axis) %.2f cos(m,axis) %.2f'%(sg,s[1],sgn,mu,p,q,d if ok else -d,'HOLDS' if ok and d>1 else 'fails',rate,abs(u@a),abs(m@a))
if __name__=='__main__':
    for k2 in (1/3,.5761319757,.6968790018,.7655895725,.8093510178):
        o,h,L,_=css(k2,64); k,a,K0=lin(o,h,np.eye(64),(1,1,0)); L0=K0/(-a)
        for t in (1,2,3,4,5): print('k2 %.4f time %dH'%(k2,t),test(o,sl.expm(L*HE*t),sl.expm(L0*HE*t),h,h,HE*t))
    for tag in TAGS:
        B,S=bgrun(tag,128,Tend=7.8)
        for T in np.arange(4.0,5.72,.17):
            K=kit(B,S,T,64); P0=hmap(B,S,T,64,eps=(1,1,0))[0]; print(tag[4:],'T %.2f'%K['T'],test(K['o'],K['P'],P0,K['h'],-state(B,S,K['T']+HE,64)[1],HE),flush=True)
