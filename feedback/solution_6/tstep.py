"""new step against the step of cone_long_period on s3B-size data"""
import importlib.util,sys; from ddsolve import *; import ddsolve
sp=importlib.util.spec_from_file_location('old',D0+'/../cone_long_period/ddsolve.py'); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
z=np.load(D0+'/st/s3B.npz'); s0,h,H=load(D0+'/st/s3B'); rng=np.random.default_rng(0); hh=np.stack([h+1e-6*np.sin(5*s0.x)[None,None],z['hl']],-1); ex=rng.normal(size=(1,s0.N,s0.q,s0.nx)); R=[]
for m in (old,ddsolve):
    n=m.DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br,th=6); t=time.time(); r=n.step(hh,[H,0.],-1.,None,ex); print('%.1fs'%(time.time()-t),r[1],r[2],r[3][0][1],rss()); R.append(r)
print('relative difference of the steps %.1e, of the response to random data %.1e'%(abs(R[0][0]-R[1][0]).max()/abs(R[0][0]).max(),abs(R[0][3][0][0]-R[1][3][0][0]).max()/abs(R[0][3][0][0]).max()))
assert abs(R[0][0]-R[1][0]).max()<1e-5*abs(R[0][0]).max()
