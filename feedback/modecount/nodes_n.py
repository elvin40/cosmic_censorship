import numpy as np
def N(Z,nu): return (np.sqrt(Z*Z-nu*nu)-nu*np.arccos(nu/Z))/np.pi+.25
