from coef import *
np.set_printoptions(precision=3,suppress=True,linewidth=200)
N=int(sys.argv[1])
for D in map(float,sys.argv[3].split(',')):
    for x in map(float,sys.argv[2].split(',')):
        r=one(N,x,.3,D,np.arange(4.5,9.1,.25))
        if r is None: print('D',D,'x',x,'singular',flush=True);continue
        a,b=r[3].min(0),r[3].max(0);print('D %g x %g'%(D,x),'c',r[1],'K',r[2],'mid',(a+b)/2,'osc/mid',(b-a)/(b+a),'cerr %.0e'%r[4],flush=True)
