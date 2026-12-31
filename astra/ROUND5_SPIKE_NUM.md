# 54.5 Resolving the spike scale

**NUMERICAL.** [Script](code/spike5.js) and [saved rows](code/spike5.jsonl). I sampled the local formulas in §54.2 with $A=\tau-\log(2\cosh(\tau/2))$, $B=\theta$, $t=e^{-\tau}$. I used $U=e^AB$ and the inverted and Ernst transformed velocity component $1+A_\tau(1-U^2)/(1+U^2)$. This checks the size of the change with sampling scale. It is a local calculation in double precision. There is no periodic evolution in this experiment.

| $t$ | $\theta=0$ | $\theta=t$ | $\theta=\sqrt{t}$ | $\theta=0.05$ |
|---|---:|---:|---:|---:|
| $10^{-2}$ |1.509901|1.500001|1.005074|1.309168|
| $10^{-4}$ |1.500100|1.500000|1.000050|0.538377|
| $10^{-8}$ |1.500000|1.500000|1.000000|0.500004|

**HEURISTIC.** Smooth uniform convergence on a fixed angular interval would be a poor hypothesis in the original variables. Shrinking the chart at the causal rate samples only the inner part of the spike along a possible exit with limiting angle zero.
