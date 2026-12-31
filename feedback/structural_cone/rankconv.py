"""Convergence of the scalar inequality (S) and of the instantaneous form in degree and nodes."""
import sc; from sc import *; from rankone import test; from main_cone import W; from axes import gramw; from circ import css; from gen import inst
B,S=bgrun(TAGS[0],128,Tend=7.8)
for T in (4.51,5.19):
    for M,d in ((48,12),(64,24),(96,48),(128,64)):
        sc.DEG=d; K=kit(B,S,T,M); P0=hmap(B,S,T,M,eps=(1,1,0))[0]; print('T %.2f M %d deg %d'%(T,M,d),test(K['o'],K['P'],P0,K['h'],-state(B,S,K['T']+HE,M)[1],HE),flush=True)
for k2 in (.5761319757,.6968790018,.7655895725,.8093510178):
    for M,d in ((48,12),(64,32),(96,60)): sc.DEG=d; o,h,L,_=css(k2,M); print('k2 %.4f M %d deg %d instantaneous margin at c=0.50, 0.55:'%(k2,M,d),[tuple(round(float(v),4) for v in inst(o,h,gramw(o,W),c,1)) for c in (.5,.55)],flush=True)
