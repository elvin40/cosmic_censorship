"""Start field from a central field by march.py. usage: seed8.py out meshstate ne k eps N q K nt thin (H states... | from:STATE)   central field: extrapolation from converged states, or that of a state"""
from march import *; import centerx
def seed(out,c,H,ms,ne,k,eps,N,q,K,nt,thin,cfl=.8,floor=.35):
    sm,hm,_=load(D0+'/st/'+ms); cm=cen(D0+'/st/'+ms,K=2)[0]; c=c*np.exp(1j*np.arange(1,2*len(c),2)*np.angle(cm[0]/c[0])); n=Sol(ne,k,eps,N,q,sm.sb,sm.br) if 'KEEP' in os.environ else Sol(ne,k,eps,N,q,mesh(sm,hm,N,floor),xmesh(sm,hm,ne,k,eps)); d=M8(K,nt,cfl=cfl); o,i=field(d,c[:K],H,n.sig(),n.x,thin); h=o.reshape(N,q+1,n.nx); n.save(D0+'/st/'+out,h,H); return n,h,i
if __name__=='__main__':
    a=sys.argv; out,ms=a[1:3]; ne,k,eps,N,q,K,nt,thin=int(a[3]),int(a[4]),float(a[5]),*(int(v) for v in a[6:11]); t=time.time()
    if a[11].startswith('from:'): c,H=cen(D0+'/st/'+a[11][5:],K=128); c=tail(c,60,105,K)
    else: H=float(a[11]); c=centerx.predict([D0+'/st/'+f for f in a[12:]],H,128); c=tail(c,60,105,K)
    n,h,i=seed(out,c,H,ms,ne,k,eps,N,q,K,nt,thin); print(out,'P',2*H,i,'last coefficient of the central field %.1e'%abs(c[-1]),'%.0fs rss %d'%(time.time()-t,rss())); report(out,n,h,H)
