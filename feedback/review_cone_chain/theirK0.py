"""The chain's own kernel norm ||K_0(t0)|| (kern.py, unchanged) with more core nodes at t0 (n0 in resp.py; the only change is this number)."""
import sys,os,re; sys.dont_write_bytecode=True; os.environ['LAB']='6'; R=os.path.dirname(os.path.abspath(__file__))+'/../core_response'; sys.path[:0]=[R]
import types,base; base.D=os.path.dirname(os.path.abspath(__file__)); os.makedirs(base.D+'/data',exist_ok=True); base.state.D=base.D
nm,ref=sys.argv[1],float(sys.argv[2]); src=open(R+'/resp.py').read()
for n0 in (100,200,400,800):
    s=src.replace('n0=max(100,int(n/3))','n0=%d'%n0); assert s!=src; m=types.ModuleType('resp'); m.__file__=R+'/resp.py'; exec(compile(s,'resp',"exec"),m.__dict__); sys.modules['resp']=m; sys.modules.pop('kern',None); sys.modules.pop('margins',None); import margins as K
    o=K.G(nm,3.,ref,0,gam=6.); q=K.KR(o); r=K.widths(o,q,.05,beta=.5); do,dc=K.defect(o,.5,.05); k=abs(q.Kc[:,:q.N0]).sum(1); print(nm,'n',o.n,'n0',n0,'x_1/x_i %.1e'%(o.X[0,0]/o.xi[0]),'||K_0(t)|| at steps 0,1,2,5,10,20:',' '.join('%.3f'%k[j] for j in (0,1,2,5,10,20)),'| (K3) %.4f (K2) %.4f rate %.3f'%(r['out']+do,r['cor']+dc,r['rate']),flush=True)
