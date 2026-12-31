"""One-cone inequality: Delta(y)=E_y(chi(y)) - lambda(y,V) Flat_y(chi(y)); E_y = -d lambda(Y,V) with the source of chi switched on from cone y only. Test: Delta(y_a)-Delta(y_b) >= 0 as a form in f."""
import sys;from two import *;import two,inspect
src=inspect.getsource(two.resp).replace('def resp(v,h0,F,store=True,muth=.995)','def respon(v,h0,F,i1,muth=.995)').replace("store else np.zeros((m,1,N))","True else np.zeros((m,1,N))").replace('store','True').replace('t1[p]*t1[q]','(t1[p]*t1[q] if i>=i1 else z)').replace('t2[p]*t2[q]','(t2[p]*t2[q] if i>=i1 else z)').replace('    for i in range(N-1):\n','    X1=X.copy();K1=K.copy()\n    for i in range(N-1):\n        if i==i1: X1=X.copy();K1=K.copy()\n').replace('return i+1,KK,kk','return i+1,KK,kk,X1,K1').replace('return 0,KK,kk','return 0,KK,kk,X1,K1')
src=src.replace('cache=True,','').replace('kk=np.zeros((m,N,N)) if True else np.zeros((m,1,N))','kk=np.zeros((m,N,N))')
exec(src)
def Delta(v,h,F,i1):
    c,KK,kk,X,K1=respon(v,h,F,i1);assert c==0
    n=len(F);r=np.zeros(len(v)-i1);l=np.exp(-K1[i1:]);r[1:]=np.cumsum((l[1:]+l[:-1])/2*np.diff(v[i1:]))
    _,_,k0=resp(r,0*r,X[:,i1:]);return KK,kk,k0,K1
if __name__=='__main__':
    N=int(sys.argv[1]);v=np.linspace(0,3,N);n=10;F=np.array([np.cos(np.pi*q*v/3) for q in range(1,n+1)]);m=N//40
    for nm in ('one','two','core','ker','lin','sq','steps','packet'):
        f=FAM[nm](v);s0=thr(v,f)
        for x in (.1,.5,.9,.99):
            h=f*s0*x;D=[Delta(v,h,F,i) for i in range(0,N*3//4,m*6//2)];out=[]
            for a in range(len(D)-1):
                ib=(a+1)*(m*3);w=9
                for Y in range(ib+m,N,N//12):
                    for V in range(Y,N,N//12):
                        def DD(q): KK,kk,k0,K1=D[q];i=q*m*3;return np.exp(-KK[Y,V])*mat(kk[:,Y,V],n)-np.exp(-K1[V])*mat(k0[:,Y-i,V-i],n)
                        def E(q): KK,kk,k0,K1=D[q];return np.exp(-KK[Y,V])*mat(kk[:,Y,V],n)
                        M=DD(a)-DD(a+1);e=np.linalg.eigvalsh(M);w=min(w,e[0]/np.abs(np.linalg.eigvalsh(E(a)-E(a+1))).max())
                out.append('%.1e'%w)
            print(nm,x,'step rate min eig/norm by cone:',*out,flush=True)
