from ct import *
for N in (201,401):
    v=np.linspace(0,2.5,N);f=.5*np.exp(-((v-1.3)/.4)**2);kc=-4.;x=hof(v,f)[None];K=np.zeros(N);C=np.cosh(2*(f-.2));X=hof(v,C)[None]
    d=v[1]-v[0]
    for i in range(int(.4*N)):
        def rate(i,x,X):
            w=[np.zeros(N) for _ in range(3)];p=np.zeros((1,N));t=np.zeros((1,N));geo(v,x*1e-9,K,i,N,w[0],p,t,w[1],w[2]);p*=1e9;t*=1e9
            Z=np.zeros(N);nu=np.zeros(N);zz(p[0],w[1],w[0],1.,i,N,Z,nu);s=np.zeros(N);o=np.zeros(N);lin(v,X[0],K,i,N,w[0],w[2],s,o);P=X[0]-s;r=np.zeros(N);r[i+1:]=-kc*P[i+1:]*t[0,i+1:]*Z[i+1:]/w[0][i+1:];return r[None],P,p[0]
        a,P,p=rate(i,x,X)
        if i==int(.4*N)-1: j=np.array([i+5,i+N//10,N-1-N//4]);print(N,'n',P[j],'cosh',np.cosh(2*(p[j]-.2)))
        b=rate(i+1,x,X+d*a)[0];X[:,i+1:]+=d*(a+b)[:,i+1:]/2
