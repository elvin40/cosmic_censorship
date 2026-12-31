"""sign of theta relative to the drift where the exterior march ends (NAKED_MODE.md 4.3, Conjecture A: (-1)^N)"""
from ext import *
for n,f,N in (('P=3.940','../rising/st/ref_E_28.json',2),('P=4.580','sol/D3_4.json',3),('P=5.153','sol/D4_12.json',4),('P=9.227','sol/D2_34.json',4)):
    u=np.array(json.load(open(f))[-1]['u']); K=(len(u)-2)//2
    for nt,e0 in ((3*K,.01),(4*K,.01)):
        s=G(K,nt,False); w,L=ext(s,u,e0,rtol=1e-8,n1=12); sg=np.sign(u[-2]); q0=s.cone(s.march(u[:,None],[s.lines(u)[1]])[0][...,0],np.exp(u[-1]),u[-2])['th0']*sg; l,y=L[-1]; th=(y[0]-y[1])*sg; print(n,'N',N,w,'| theta*sign(kappa) on C: %.2f to %.2f, mean %.3f | at the end of the march: %.2f to %.2f, mean %.2f, fraction positive %.2f'%(q0.min(),q0.max(),q0.mean(),th.min(),th.max(),th.mean(),(th>0).mean()),flush=True)
