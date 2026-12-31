"""Q2: range of f=theta^2-zeta^2 on C, theta, zeta for the drift solutions stored in stable_naked/rising. usage: flux.py (from any directory)"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../stable_naked'); sys.path[:0]=['.','../rising']
from ext import *
for n,fn in (('(2,1)','../rising/st/ref_E_28.json'),('(3,1)','sol/D3_4.json'),('(4,1)','sol/D4_12.json'),('(3,2)','sol/D2_34.json')):
    u=np.array(json.load(open(fn))[-1]['u']); K=(len(u)-2)//2
    for nt in (3*K,4*K):
        nt+=nt%2; s=G(K,nt,False); q=s.cone(s.march(u[:,None],[s.lines(u)[1]])[0][...,0],np.exp(u[-1]),u[-2]); print(n,'nt',nt)
        th=q['th0']; a=q['a']; dt=q['dt']; Do=s.Dd/np.exp(u[-1])/dt[:,None]; z2=a-Do@np.log1p(a); ze=-q['dp']
        print('   check zeta^2 (two formulas) %.1e; f in [%.4f, %.4f]; theta in [%.3f,%.3f] zeta in [%.3f,%.3f] a in [%.3f,%.3f]; fraction of t with f<0 %.3f; max |zeta/theta| %.3f'%(abs(z2-ze**2).max(),(th**2-ze**2).min(),(th**2-ze**2).max(),th.min(),th.max(),ze.min(),ze.max(),a.min(),a.max(),np.mean((th**2<ze**2)),abs(ze/th).max()),flush=True)
