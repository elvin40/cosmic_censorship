"""reported state: Newton from lead/sol/second_echoing.npz. args K0 xm [H]"""
from refdata import *
K0=int(sys.argv[1]); xm=float(sys.argv[2]); H0=float(sys.argv[3]) if len(sys.argv)>3 else 3.85
h,x,_,XL=load_lead(); ln=np.load('sol/lines_lead.npz')['ln']; s=Two(K0,ln=ln,xm=xm); u=from_h(s,h,x,H0,XL); print('initial residual %.3e'%np.linalg.norm(s.res(u)))
u,tr,ok=s.newton(u,it=30,save='sol/it_%d_%.2f.npz'%(K0,xm)); print(ok,{k:float('%.8g'%v) for k,v in s.info(u).items()})
