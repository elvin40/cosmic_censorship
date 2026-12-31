"""Nonlinear outcome of (1+eps)h started at 12 phases inside r<=1.4 r_C: +1 mu>0.9, -1 dispersal, 0 undecided at T=16; and linear excitation of the growing mode by h: l(h)/(|l||h|), sign fixed by the outcome."""
from cones import *
def out(a):
    B,s,e=a; o=B.o; R=1.4*float(B.rc(-np.log(B.us-s[0]))); h=o.ev(s[2],o.x*min(1,R/s[1])); return march(B,h*(1+e),min(R,s[1]),s[0],16.,store=0,trim=False)[0]
if __name__=='__main__':
    B,St=bgrun(TAGS[0],64,Tend=6.2) if os.path.exists(HH+'/../delay_direction/bg_%s_64.npz'%TAGS[0]) else bgrun(TAGS[0],96,Tend=6.2)
    EP=[-.3,-.1,-1e-2,-1e-3,1e-3,1e-2,.1,.3]; Ts=4.0+np.arange(12)*HE/12; S0=[St[int(np.argmin([abs(-np.log(B.us-s[0])-T) for s in St]))] for T in Ts]; print('eps',EP,flush=True)
    with get_context('fork').Pool(8) as p:
        for i,r in enumerate(p.imap(out,[(B,s,e) for s in S0 for e in EP],1)): print(('\nT %.2f '%Ts[i//len(EP)] if i%len(EP)==0 else ''),r,end='',flush=True)
    print()
