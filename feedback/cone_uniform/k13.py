from imgN import *
K=(0,2.2,-3.5,5.); c=CN('K13 64 10 10 .05'); print('K13: rc=|u|/(2 r_C)=%.4f (constant %.1e)'%(c.rc[0],np.ptp(c.rc)),'rates',fmt(c.w[:4],c.H)); c.setN(0)
for kap in (.6,.8,1.,1.1,1.15):
    x0=kap*c.rc[0]
    if x0<.97:
        for k in (1,2,4): print(' kap %.2f x0 %.3f k=%d'%(kap,x0,k),show(c,0,x0,K,k)[2])
