"""For fixed j: bisect in i, keep the half with the larger change of u*. Small final gap = no jump."""
from look import *
def C(i,j,N,tols=(1e-13,)): q=crit(pt(i,j),N=N,tols=tols,A0=2.3); o=q['o']; e=extrema(o[2],o[3]); return q['us'],q['A'],[(round(float(o[2][k]),5),round(float(o[3][k]),2),round(float(o[4][max(0,k-20):k+20].max()),2)) for k in e][2:9]
def J(a):
    j,N,n=a; g=np.linspace(1.92,1.98,9); v=[C(i,j,N) for i in g]; k=int(np.argmax(np.abs(np.diff([q[0] for q in v])))); lo,hi,L,H=g[k],g[k+1],v[k],v[k+1]
    for _ in range(n):
        m=(lo+hi)/2; q=C(m,j,N)
        if abs(q[0]-L[0])<abs(q[0]-H[0]): lo,L=m,q
        else: hi,H=m,q
    return j,N,lo,hi,L,H
if __name__=='__main__':
    a=[float(x) for x in sys.argv[1:]]; js=np.linspace(a[0],a[1],int(a[2]))
    with get_context('fork').Pool(14) as P:
        for r in P.imap(J,[(j,int(a[3]),int(a[4])) for j in js]): print('j %.6f N %d i %.10f %.10f'%r[:4],'gap %.4f'%(r[5][0]-r[4][0]),'\n   L us %.5f A %.9f'%r[4][:2],r[4][2],'\n   H us %.5f A %.9f'%r[5][:2],r[5][2],flush=True)
