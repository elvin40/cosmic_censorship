"""Check from the center: march (march.py) from the central field of a converged state, compared with the state on all nodes. usage: marchcheck.py states nt"""
from march import *
nt=int(sys.argv[2])
for f in sys.argv[1].split(','):
    s,h,H=load(D0+'/st/'+f); c,H=cen(D0+'/st/'+f,K=128); c=tail(c,60,105,230); d=M8(230,nt,cfl=.8); t0=time.time(); o,i=field(d,c,H,s.sig(),s.x,8); e=abs(o.reshape(h.shape)-h); q=s.cone(h,H); print('%s P %.9f kappa march %.12f state %.12f | max |march-state| %.1e, for x>0.9 %.1e, rms %.1e | %.0fs rss %d'%(f,2*H,i['am'],q['am'],e.max(),e[:,:,s.x>.9].max(),np.sqrt((e**2).mean()),time.time()-t0,rss()),flush=True)
