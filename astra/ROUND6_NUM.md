# 66.0 Numerical checks

**NUMERICAL.** [Plain JavaScript](code/check6.js) and [saved rows](code/check6.jsonl), evaluated in double precision in V8, one row at a time. The checks use exact formulas, without a PDE evolution. For the regular polygon in 62.3 the two errors are the fractional discrepancies in the conformal factor from $1+1/R$ at $R=0.65$, on the axis and perpendicular to it. The final column is $u_{11}-u_{33}$ at $(0,6,0)$.

| $N$ | largest pole radius | axial error | equatorial error | Hessian splitting |
|---:|---:|---:|---:|---:|
|32|.13878|.009548|−.004452|2.463e−6|
|256|.08817|.002401|−.001168|6.352e−7|
|2048|.06451|.000934|−.000460|2.490e−7|
|16384|.05087|.000456|−.000226|1.221e−7|
|131072|.04198|.000256|−.000127|6.863e−8|

**NUMERICAL.** At $b=10^{-14}$ in 60 the twist is about $4\cdot10^{-7}$, yet the terms in $t^4+b$ become equal at $t\simeq0.000316$. The logarithmic coefficient in 61 is $0.9867536610$. The margin below one is small. These calculations cannot certify an explicit end count for the stability theorem or a sharp concentration threshold.
