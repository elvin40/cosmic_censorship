"""Third grid C for solutions 1, 2, (2,1): start from the B states, Newton iteration in double-double. Resumes. usage: gridc.py name"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../cone_long_period']; from ddsolve import *
nm=sys.argv[1]; src,(ne,k,eps,N,q),sg=dict(s1C=(D+'/st/s1B',(15,16,.04,75,6),-1.),s2C=(D0+'/st/s2B',(16,15,.02,80,6),-1.),d21C=(D0+'/st/d21B',(15,16,.04,75,6),1.))[nm]; f=D+'/st/'+nm; z=np.load(src+'.npz'); s0,h0,H=load(src); sb=mesh(s0,h0,N)
if os.path.exists(f+'.npz') and bool(np.load(f+'.npz')['ok']): n=Sol(ne,k,eps,N,q,np.load(f+'.npz')['sb']); _,h,H=load(f); report(nm,n,h,H,sg); sys.exit()
n=DDSol(ne,k,eps,N,q,sb); h=s0.interp_to(h0,n); c0=[float(z['c0']),float(z['c0l'])] if sg>0 else None
h,H,ok=n.newton(np.stack([h,0*h],-1),[H,0.],sg,c0,out=f,it=15); print('converged',ok); report(nm,n,h[...,0],H[0],sg)
