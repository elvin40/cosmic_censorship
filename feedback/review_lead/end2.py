"""datum at the SECOND end of the jump curve against the boundary value profile sec48.npz: best label of C, phase, field shift"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
import json; from fix import *; from scipy.interpolate import CubicSpline
d=min(map(json.loads,open('other_end4.jsonl')),key=lambda d:abs(d['j']-.9656)); N=1500; r=fgrid(N); r=r[r<6.6]; n=len(r)
z=np.load('../sec48.npz'); x,h,H=z['x'],z['h'],float(z['H']); F=np.r_[h,-h]; m=len(F); k=np.fft.fftfreq(m,1/m); xg=np.linspace(0,1,101); cs=np.fft.fft(CubicSpline(x,F,axis=1)(xg),axis=0)/m; ph=np.exp(1j*np.pi*np.outer(np.linspace(0,2*H,600,endpoint=False)/H,k)); L=np.real(ph@cs)
p0=np.load('../ex/sol/threshold.npz'); import importlib; sys.path.insert(0,'../ex'); import dss; p=dss.Prob(64,96); K=p0['u'][:p.n].reshape(64,96)@p.o.ev(xg).T; K=np.r_[K,-K]
for s in ('lo','hi'):
    c=pt(d[s]['i'],d['j']); q=tune(c,r,d[s]['A']*(1-1e-6),d[s]['A']*(1+1e-6)); us=(d['lo']['us']+d['hi']['us'])/2; print(s,pr(q)[:200]); T=np.array([3.5,4.5,5.5,6.,6.5,7.,7.5]); O=run(r,data(c,q['lo'],r),us-np.exp(-T),.9,False)[4]
    B=None
    for v in np.arange(3.4,4.7,.02):
        kc=np.interp(v,r,np.arange(1,n+1)); e=[]
        for S in O:
            a=np.isfinite(S[0]);R,y=S[0][a],S[1][a];j=kc-(n-len(R))
            if j<8: e.append((9,9,9)); continue
            rC=np.interp(j,np.arange(1,len(R)+1),R); g=np.polyfit(R[2:9],y[2:9],2)[2]; Y=CubicSpline(np.r_[0,R[3:]],np.r_[g,y[3:]])(xg*rC); w=(Y-L); w=w.std(1); wk=(Y-K).std(1); e.append((w.min(),np.argmin(w)*2*H/600,wk.min()))
        sc=np.mean([a[0] for a in e[1:]]); 
        if B is None or sc<B[0]: B=(sc,v,e)
    print('   C label %.2f'%B[1],'(T, rms to second solution, phase, rms to known solution at its best phase):',[(float(t),round(float(a[0]),4),round(float(a[1]),3),round(float(a[2]),3)) for t,a in zip(T,B[2])])
