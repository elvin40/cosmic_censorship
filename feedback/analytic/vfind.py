"""Where is the first singular ray at the discrete threshold? compares ray of the largest arrival K just below, and first missing ray just above."""
import numpy as np,sys,ser,ev_lines as EL,dn
for k in ('control','rand1','pair','rand2'):
    R,f=EL.L()[k];v=np.linspace(0,R,801)
    for it in range(7):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);a=dn.run(v,h*t);b=dn.run(v,h*t*(1+3e-14));c=v[np.nanargmax(a[2])];print(k,it,'s* %.10f argmax K below %.6f K %.2f | stop above %.6f code %d cells within .01: %d'%(t,c,np.nanmax(a[2]),v[b[1]-1],b[0],(abs(v-c)<.01).sum()));v=dn.grid(R,500,c,max(10.**-(2+.5*it),1e-4),.75)
