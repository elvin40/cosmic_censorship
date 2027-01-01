"""Checks for M1_ATTACK.md. Standard library + numpy. Runs in seconds."""
import numpy as np
rng = np.random.default_rng(1)

# 1. Section 5: four tetrahedral lost directions, h(w) = max_j v_j.w, v_j near -w_j.
W = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
def cos2(h_vertices, w):            # cos^2(alpha) at direction w: active vertex v, cos = v.w/|v|
    s = h_vertices@w; v = h_vertices[np.argmax(s)]
    return (v@w/np.linalg.norm(v))**2, np.sort(s)[-1]-np.sort(s)[-2]
worst = []
for eps in (1e-1, 1e-2, 1e-3):
    V = -W + eps*rng.normal(size=(4,3))          # generic shift: kinks leave the lost directions
    r = [cos2(V, w) for w in W]
    assert min(g for _, g in r) > 0              # lost direction is not a kink
    assert min((V@u).max() for u in rng.normal(size=(20000,3))) > 0   # 0 is interior
    worst.append(1/max(c for c, _ in r))
print("gain 1/cos^2 for shifts 0.1, 0.01, 0.001:", np.round(worst, 3), "(limit 9)")
assert abs(worst[-1]-9) < 0.1
# upper bound: min over theta0 of max_i w_i.theta0 is 1/3
T = rng.normal(size=(200000,3)); T /= np.linalg.norm(T, axis=1)[:,None]
m = (T@W.T).max(1).min(); print("min max w.theta0 =", round(m,4)); assert m >= 1/3-1e-12 and m < 0.35

# 2. Section 4.3: Osgood bound. dE/dl = E/(1+l) is the border: affine length log(1+l) diverges, E=(1+l)^1.1 converges.
l = np.logspace(0, 12, 200001)
len1 = np.trapezoid(1/(1+l), l); len2 = np.trapezoid((1+l)**-1.1, l)
print("affine length to l=1e12, exponent 1:", round(len1,2), " exponent 1.1:", round(len2,2), "(limit <10)")
assert len1 > 25 and len2 < 10

# 3. Section 4.3, Theorem 2: area count on a light cone in Minkowski space.
# Incoming cone from radius c, length A after r=c/2: ratio of area elements -> 1/4; short directions <= 4|S|/c^2.
c, A = 1e4, 50.
j = ((c/2-A)/c)**2; print("area ratio:", round(j,4)); assert abs(j-.25) < .01
print("all checks passed")
