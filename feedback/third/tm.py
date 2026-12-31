from modesm import *; import time
z=np.load('sol/P3c_K32.npz')
for K,rt,pt in ((20,1e-9,1e-6),(24,1e-9,1e-6),(32,1e-9,1e-6),(24,1e-8,1e-5)):
    s=Lin(K,mp=z['mp'],ln=z['ln'],xm=.3,rtol=rt); s.ptol=pt; u=Two(int(z['K'])).resample(z['u'],K); t=time.time(); m=[smin(s,mat(s,u,q)) for q in (.2323190,1.9)]; print(K,rt,pt,'smin at 1-<a>, 1.9:',m,'%.0fs per matrix'%((time.time()-t)/2),flush=True)
