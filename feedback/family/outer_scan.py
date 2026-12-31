# outer trapped enclosures only (theta_out<0) close to c*(eps)
import json,sys,os,numpy as np
import trap,trap_scan
from trap import *
fn='outer_scan.json'; res=json.load(open(fn)) if os.path.exists(fn) else {}
st=np.array(json.load(open('trap_scan_2_5.json'))['2.0,0.75']['p'])
for ep,fs in ((2.,(.8,.9,.97,.995)),(5.,(.05,.3,.6,.8,.9,.97)),(1.,(.5,.8,.95)),(.6,(.5,.9)),(.3,(.5,.8))):
    p=st.copy()
    for f in fs:
        key=f'{ep},{f}'
        if key in res: p=np.array(res[key]['p']); continue
        cc=f*trap_scan.cstar(ep); b=search(ep,cc,p,both=False,it=2500); fine=cost(b[1],ep,cc,grids(121,120,80)); 
        if fine<0: p=b[1]
        res[key]=dict(eps=ep,c=cc,fine=fine,p=b[1].tolist()); json.dump(res,open(fn,'w'),indent=1); print(ep,f,'c',round(cc,4),'k',round(cones(ep,cc)[0],3),'outer: coarse',round(b[0],4),'fine',round(fine,4),flush=True)
