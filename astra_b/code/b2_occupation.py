"""NUMERICAL. Discretize the periodic speed and the phase count in B2_OCCUPATION."""
from math import pi,sin,sqrt,fsum
from pathlib import Path

def rows(n):
    m=2**n
    # Midpoint quadrature split into equally spaced grids of different phases.
    def weight(t):
        return 1/sqrt(m**-2+sin(pi*t)**2)
    count=32
    integral=fsum(weight((i+.5)/(m*count)) for i in range(count*m))/(m*count)
    vals=[]
    for off in range(count):
        p=sorted((1/n+(1-1/n)*weight((j+(off+.5)/count)/m)/integral for j in range(m)),reverse=True)
        weak=max(v*(j+1)/m for j,v in enumerate(p))
        vals.append((fsum(p)/m,weak,1/(fsum(1/v for v in p)/m)))
    return f"NUMERICAL,{n},{m},{fsum(v[0] for v in vals)/count:.10f},{max(v[1] for v in vals):.8g},{max(v[2] for v in vals):.8g}\n"
with Path(__file__).with_suffix(".csv").open("w") as out:
    out.write("label,N,phase_cells,mean_speed,max_weak_l1,max_harmonic_speed\n")
    for n in [4,6,8,10,12,14,16]:
        out.write(rows(n))
        out.flush()
