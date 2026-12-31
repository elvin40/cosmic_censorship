"""Margins M(c,T): author's `inst(numbers(...))` against cones.margins, same phases; and a scan over s to test the scalar optimizer."""
import sys; sys.dont_write_bytecode=True
import cones as C, numpy as np
sys.path.insert(0,'../amplitude_cone')
import ac
from ac import YQ,numbers,inst,Ops as O2
cs=(.45,.55,.65,.72)
if __name__=='__main__':
    B,St=C.bgrun('200_0.35_3.0',128,Tend=7.8)
    for T in (4.0,4.43,4.86,5.0,5.29,5.44):
        for M,dg in ((48,16),(64,24),(96,36)):
            h=C.state(B,St,T,M)[1]; a=inst(numbers(O2(M),h,YQ*(1-YQ),dg),cs); b=C.margins((h,M,dg,C.y*(1-C.y),cs)); print('T %.2f M %d'%(T,M),'author',' '.join('%+.3f(s %.2f)'%(q[0],q[2]) for q in a),'| mine',' '.join('%+.3f(s %.2f)'%q for q in b),flush=True)
