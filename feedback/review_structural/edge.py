"""Upper edge of the c range near the critical phase, author weight, both families."""
from rs import *
for tag,Ts in ((TAGS[0],np.arange(4.32,4.47,.02)),(TAGS[1],np.arange(5.52,5.67,.02))):
    B,S=bgrun(tag,128,Tend=7.8)
    for T in Ts: K=kit(B,S,T,64); print(tag,'T %.3f'%K['T'],['%.3f %+.3f'%(r[1],r[0]) for r in cone(*setup(K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,64)[1],24)[:3],(.725,.73,.735,.74,.745,.75),np.geomspace(20,20000,300))])
