"""D K=(d_y+d_v)K on the exact solution, labels near the singular ray V=1, from the stored runs zl<n>_<q>_<N>.npz of zline.py. eta=1-y, zeta=v-1. N=0 would need V'*(-1)*DK >= growing bound, so DK>0 at all labels. args: file eta-list"""
import sys,numpy as np
f=sys.argv[1]; z=np.load(f); v=z['v']; K=z['K'][0]; c=len(K); y=v[::2][:c]
print(f)
for e in map(float,sys.argv[2].split(',')):
    j=np.argmin(abs(1-y-e)); n=int(min(z['act'][j-2:j+3])); s=slice(2*j+2,n); Kv=np.gradient(K[j,:n],v[:n])[s]; Ky=np.gradient(K[j-2:j+3,s],y[j-2:j+3],axis=0)[2]; w=v[s]; e=1-y[j]; D=e*(Ky+Kv)
    q=(w-1)/e; inn=(q<0)
    print(' eta %.4f  center S %.3f | v<V: min S %.3f at (v-V)/eta %.2f |'%(e,D[0]+0,np.nanmin(D[inn]),q[inn][np.nanargmin(D[inn])]),' v>V, zeta/eta: eta*K_y, eta*K_v, S:',' '.join('%.1f: %.3f %.3f %.3f;'%(a,*[np.interp(a,q,g) for g in (e*Ky,e*Kv,D)]) for a in (.1,.3,1,2,4,8) if a<q[-1]),flush=True)
