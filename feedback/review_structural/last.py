"""(a) n=6,7 with simple weights, three resolutions; (b) k-family growing mode against translation cut at large xi; (c) instantaneous form on the threshold, two resolutions; (d) inertia of the symplectic form."""
from rs import *
CS=np.arange(.2,.96,.02); TS=np.geomspace(1,20000,120)
print('(a) map over H, amplitude axis')
for k2 in KS[4:]:
    for M,d in ((64,24),(96,40),(128,60)):
        o,h,L,r=css(k2,M); print('  k2 %.4f M %d newton %.0e'%(k2,M,r),{n:text(cone(*setup(o,sl.expm(L*HE),h,h,d,w)[:3],CS,TS)) for n,w in (('x(1-x)',YQ*(1-YQ)),('x^2(1-x)',YQ**2*(1-YQ)),('author',W))},flush=True)
print('(b)'); from inequality_ import mode
for k2,X in ((.05,120),(.2,60),(.3,50),(.32,50)): mode(k2,X)
print('(c) largest d(c^2)/dt, c=.3,.5,.7,.9'); import sc; from gen import inst; from axes import gramw; import main_cone as mc
B,St=bgrun(TAGS[0],128,Tend=7.8)
for T in (4.17,4.69,5.2):
    for M,d in ((48,20),(96,40)): sc.DEG=d; o=Ops(M); h=state(B,St,T,M)[1]; print('  T %.2f M %d'%(T,M),[round(float(inst(o,h,gramw(o,mc.W),c,1)[0]),3) for c in (.3,.5,.7,.9)],flush=True)
print('(d)'); from mech import om,iner; from sc import reduced
for T in (4.6,5.02):
    K=kit(B,St,T,96); o,h=K['o'],K['h']; h1=-state(B,St,K['T']+HE,96)[1]; O0,O1=om(o,h),om(o,h1); u=hu_(o,h)
    for d in (12,20,28,40): sc.DEG=d; Z=reduced(gramw(o,mc.W),[u]); P=K['P']; Q=Z.T@O0@P@Z; M_=(P@Z).T@O1@(P@P@Z)-np.exp(2*HE)*Q; print('  T %.2f deg %d inertia of Omega(f,Sf)'%(T,d),iner(Q),'of its change',iner(M_))
