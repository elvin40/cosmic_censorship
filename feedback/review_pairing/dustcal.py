from hf import *
for k in BG:
    for x in (.9,.99):
        for w0 in (.02,.1):
            for N in (400,800):
                v=lin(N);h=BG[k](v);h=h*thr(v,h)*x;fa=grad(v,h,0*v)[2]*N;f0=(1/(1-v[:-1])-1);w=np.exp(-2*((v[:-1]-w0)/(w0/4))**2);print(k,x,w0,N,'dust averaged over packet: ratio %.4f'%((fa[:-1]*w).sum()/(f0*w).sum()),flush=True)
