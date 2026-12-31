# beam.py at larger n (24 points per wavelength), and the fate at fixed dust density F.
import numpy as np, warnings; warnings.filterwarnings("ignore")
from beam import thr, run
P=10.035
for n in (1600,3200):
    A=thr(n,24); Q=1/A**2
    print(n,"A*=%.4f 1/A*^2=%.3f F*=%.4f slope %.3f"%(A,Q,A*A/2,(Q-P)/np.log(2)),flush=True); P=Q
for F in (.12,.09,.07,.06):
    print("F=%.2f"%F,[(n,"collapse" if run((2*F)**.5,n,24)[0] else "regular") for n in (12.5,25,50,100,200,400)],flush=True)
