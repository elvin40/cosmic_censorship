import sys; sys.argv=['x']; from other import *
for K in (1/3,.5761319757,.69688,.76559,.80935):
    for kd,ls in (('test',range(1,7)),('axial',range(2,7)),('polar',range(2,8))):
        s=[]
        for l in ls:
            r=[]
            for M in (32,44): w=np.linalg.eigvals(Bg(css(K,M),M).A(Bg(css(K,M),M).at(0.),kd,l)); r.append(w.real.max())
            s.append('%d: %+.4f/%+.4f'%(l,*r))
        print('K %.4f %s'%(K,kd),'  '.join(s),flush=True)
