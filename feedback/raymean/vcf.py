import numpy as np
F={'pulse':(lambda v:v*np.exp(-((v-1.2)/.35)**2),4.5,3.004369,1.12844595),'pair':(lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2),5.2,4.050103,1.20094092)}
