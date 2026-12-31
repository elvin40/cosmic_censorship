import sys; sys.path.insert(0,'<repo>/feedback/examples')
from thrmap import *; from multiprocessing import get_context
def pt(i,j,n=8.):
    x,y=np.array([i,j])/n*np.sqrt(2); r2=min(x*x+y*y,2.); z=1-r2/2; w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); return w/np.linalg.norm(w)
def J(a):
    q=crit(pt(*a)); o=q['o']; T=-np.log(np.maximum(q['us']-o[2],1e-300)); e=extrema(o[2],o[3]); return a,'st %d A %.10f R %.3f us %.5f uend %.5f'%(q['stage'],q['A'],q['R'],q['us'],o[1]),[(round(float(T[j]),2),round(float(o[3][j]),2),round(float(o[4][max(0,j-20):j+20].max()),2)) for j in e][-9:],len(T)
if __name__=='__main__':
    L=[(-4,-1),(-4,0),(-4,1),(-4,2),(-5,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3)]
    if len(sys.argv)>1: L=eval(sys.argv[1])
    with get_context('fork').Pool(8) as P:
        for r in P.imap(J,L): print(*r)
