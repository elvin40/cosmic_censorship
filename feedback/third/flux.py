"""mass flux equation on C as a test of dn.py: a from the marched metric against a from the ODE, for lines closer to C"""
from cross import *
def run(c,H,nm):
    K=len(c)//2; d=DN(K,160,ymatch=.25,oC=8); L=d.march(c[:,None],np.array([H]),[60 if nm!='third' else 75],keep=True); XC=L[-1][1][0,:,0]
    for y in (3e-3,1e-3,3e-4,1e-4,3e-5):
        Y=next(l[1] for l in L if (1-l[1][0,:,0]/XC).max()<y)[...,0]; q=d.cone(Y,H); b=Y[4]+(Y[3]-Y[4])*(q['XC']-Y[0])/Y[0]; print(nm,'y %.0e'%y,'max difference of a %.2e'%abs(Y[3]/b-1-q['a']).max(),flush=True)
sg,O,H,e=center_tau('sol/P3a_K56.npz'); K=32; w=np.pi*np.arange(1,2*K,2); run(np.r_[2/512*np.cos(np.outer(w,sg))@O,2/512*np.sin(np.outer(w,sg))@O],H,'third')
c,H,_=from_two(DN(32,160),'sol/second_K64.npz'); run(c,H,'second')
