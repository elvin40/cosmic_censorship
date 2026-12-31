"""(J6): the shift V is not in the cone with either sign: sign changes of m[V] on [x_i,1] at t0, and max |rho_V-rho*| where m[V]/m[V](1)>0. Also (J5) for the comparison functions alone and the theta zero data."""
from ratio2 import *
for a in sys.argv[1].split(','):
    nm,g=a.split(':'); o=R(nm,float(g),nx=400); F=o.F; k=o.mask[0]; mV,tV=F['mV'][0][k],F['tV'][0][k]; sc=np.sum(mV[1:]*mV[:-1]<0); r=tV/mV; print(nm,'x_i %s rho_c'%g,'| sign changes of m[V] on [x_i,1] at t0: %d | max |rho_V-rho*| %.2f, min %.2f'%(sc,abs(r-o.rho[0][k]).max(),abs(r-o.rho[0][k]).min()),flush=True)
