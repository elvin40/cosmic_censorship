"""Loss of the amplitude response on C: loss=2 zeta dzeta/q, compared with 2a (criterion L), 1+a (rate 0), and the unradiated fraction. usage loss.py NAME m [ne k]"""
import sys,resource; from lib import *
nm,m=sys.argv[1],int(sys.argv[2]); b=load(nm,m,tuple(map(int,sys.argv[3:]))); H,ts,a,ze,q,z,E,hs,sg=(b[k] for k in('H','ts','a','ze','q','z','E','hs','sg'))
dt=H/m; print(nm,'nx',b['nx'],'H %.4f kappa %.4f <zeta^2> %.4f f in [%.3f,%.3f]'%(H,b['kap'],np.trapezoid(ze**2,ts)/H,b['f'].min(),b['f'].max()))
M=np.eye(b['nx'])
for e in E: M=e@M
w=np.linalg.eigvals(sg*M); r=np.sort(np.log(abs(w))/H)[::-1]; print('  largest rate %.4f ; 1+kappa %.4f ; 1-kappa %.4f'%(r[0],1+b['kap'],1-b['kap']))
qh=np.einsum('ij,ij->i',q,hs); zh=np.einsum('ij,ij->i',z,hs); qD=np.einsum('ij,ij->i',q,b['D'])
chk=np.gradient(qh,ts,edge_order=2)-((1+a)*qh-2*ze*zh-qD); print('  q_h in [%.3f,%.3f]; q_D in [%.3f,%.3f]; |q_h\'-((1+a)q_h-2 zeta dzeta_h-q_D)| <= %.1e'%(qh.min(),qh.max(),qD.min(),qD.max(),abs(chk[2:-2]).max()))
print('  at insertion: loss-2a in [%.3f,%.3f], loss-(1+a) in [%.3f,%.3f]'%((2*ze*zh/qh-2*a).min(),(2*ze*zh/qh-2*a).max(),(2*ze*zh/qh-1-a).min(),(2*ze*zh/qh-1-a).max()))
np8=4; nP=8; out=[]
for j0 in range(0,m,m//nP):
    d=hs[j0]-hs[j0,0]; S=0.; A=0.; v=[]
    for i in range(np8*m+1):
        k=(j0+i)%m; g=sg**((j0+i)//m); Q=q[k]@d*g; Z=z[k]@d*g; v.append((Q,2*ze[k]*Z/Q-2*a[k],2*ze[k]*Z/Q-1-a[k],S+np.log(abs(Q)),S+np.log(abs(Q))-A))
        c=max(1.,abs(d).max()/1e3); d=E[k]@d/c; S+=np.log(c); A+=dt*(1+(a[k]+a[(k+1)%m])/2)
    v=np.array(v); n=len(v); l=v[:,3]; lateslice=slice(2*m,None)
    out.append((j0/m,(v[:,0]>0).all(),v[:,1].max(),(v[:,1]>0).mean(),v[2*m:,1].max(),v[:,2].max(),v[2*m:,2].max(),(l[-1]-l[2*m])/(2*H),np.exp(v[-1,4]-v[0,4])))
print('  phase  q>0  max(loss-2a) share>0  late max(loss-2a)  max(loss-1-a)  late   late rate  unradiated fraction at 4H')
for o in out: print('  %.2f  %s  %+.3f %.2f  %+.3f  %+.3f  %+.3f  %.4f  %.3e'%o)
print('  rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
