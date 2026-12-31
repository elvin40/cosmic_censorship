"""exact S(y)=2 y int c_2 - (int c_1)^2 <0 in D=4: lapse ratio c(y',1), polynomial phi_v on [0,1]"""
from expoly_min import poly
from chk_qprime import *
import time
for ns,a in (((0,2,8),(100,-21,1159)),((0,3,12,60),(100,488,317,6264))):
    t=time.time();p0=sum((q*(Y+X)**k for k,q in enumerate(poly(ns,a))),Z)
    for y,o1,o2 in ((r[0],r[2],r[3]) for r in S(p0,4,[fmpq(1,k) for k in (10**6,10**4,1000,500,250,100,30,10)])):
        s=2*o2-o1**2;print(ns,a,'y=',y,'S/T1^2=%.6g'%float(s/o1**2),'EXACT sign',(s>0)-(s<0),'S/(y q\')=%.4f'%float(s/(y*closed(poly(ns,a),4))),'%.0fs'%(time.time()-t),flush=True)
