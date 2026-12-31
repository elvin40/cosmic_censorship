"""Test 8. Instantaneous form in the comoving frame, same norm, with and without the quotient by time translation: on smooth self-similar interiors translation has finite norm and rate 1-a."""
import sc; from sc import *; from axes import gramw; from main_cone import W; from circ import css; from gen import inst,Lc,hu_
for k2 in (1/3,.5761319757,.6968790018,.7655895725,.8093510178):
    for M in (48,72):
        o,h,L,_=css(k2,M); N=gramw(o,W); u=hu_(o,h); print('k2 %.4f M %d comoving rates'%(k2,M),np.round(np.sort(np.linalg.eigvals(Lc(o,h)).real)[::-1][:4],3),'cos(axis,translation) %.3f'%(h@N@u/np.sqrt((h@N@h)*(u@N@u))))
        for q in (0,1): print('   quotient %d (c, margin, s):'%q,[(c,)+tuple(round(float(v),3) for v in inst(o,h,N,c,q)) for c in (.3,.4,.5,.6,.7,.8,.9)])
