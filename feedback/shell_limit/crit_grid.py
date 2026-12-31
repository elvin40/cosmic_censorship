import numpy as np
def mix(R,N,e0,c,eps,f=.5):
    a=lambda v:np.arcsinh(v/e0)/np.arcsinh(R/e0);b0=np.arcsinh(c/eps);bn=np.arcsinh((R-c)/eps)+b0
    s=lambda v:(1-f)*a(v)+f*(np.arcsinh((v-c)/eps)+b0)/bn;x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(110):
        m=(lo+hi)/2;q=s(m)<x;lo=np.where(q,m,lo);hi=np.where(q,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/((1-f)/np.hypot(v,e0)/np.arcsinh(R/e0)+f/np.hypot(v-c,eps)/bn)/(N-1)
