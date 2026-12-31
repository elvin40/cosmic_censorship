"""check of the limit theorem: direct 2c1c3/c2^2-1 at label (y,1.3V) of the full D=4 solution against S/T1'^2 from the exact lapse data? here: dependence on b and V for the datum opt best -> limit"""
from opt import *;import opt
r=min((json.loads(l) for l in open('opt.jsonl')),key=lambda r:r['chk'][1][0]);z=np.array(r['z'])
for N in (961,1921):
  for b,LV in ((.05,3.),(.05,5.),(.05,8.),(.02,8.),(.01,8.),(.01,10.),(.001,14.)):
    opt.B_,opt.LV_=b,LV;print(N,b,LV,val(z,r['LR'],N,1),flush=True)
