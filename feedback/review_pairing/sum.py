import json,numpy as np,collections
J=lambda f:[json.loads(l) for l in open(f)]
R=sorted(J('misc_L.jsonl'),key=lambda r:r[3][3]);print('L: n',len(R),'below 0 at both N (step holds >2%% of points):',[(r[0],r[1],r[2],[round(x,3) for x in r[3]]) for r in R if r[3][0]<0 and r[3][3]<0 and r[3][5]>.02][:12]);print('  between 0 and 1:',[(r[0],r[1],r[2],[round(x,3) for x in r[3]]) for r in R if 0<=r[3][3]<.99 and r[3][0]<.99][:8])
S=J('special.jsonl');E=[s for s in S if isinstance(s[1],str)];S=[s for s in S if not isinstance(s[1],str)];print('special',len(S),'errors',len(E))
for N in (320,640):
    T=[(o,s[0]) for s in S for o in s[1] if s[0][2]==N and o[3]<8]
    print(N,len(T),'min eig',min(T,key=lambda t:t[0][1]),'max conc',sorted(T,key=lambda t:-t[0][2])[:3],'min dust',min(T,key=lambda t:t[0][4]),'min (eig-1)/K %.3f'%min((t[0][1]-1)/t[0][3] for t in T),'neg eig',sum(t[0][1]<0 for t in T))
H=J('hsearch.jsonl');print('hsearch',len(H))
for t in('dust','eig','conc'):
    for x in (.5,.9,.99,.999):
        h=[r for r in H if r['t']==t and r['x']==x];q=lambda r:r['re'][0];print(t,x,'min re(320,16): %.4g'%min(q(r)[0] for r in h),'min eig/ratio %.4f'%min(q(r)[1] for r in h),'max conc %.3f'%max(q(r)[3] for r in h) if t!='dust' else '')
C=J('confirm.jsonl');M=[(m,c[:3]) for c in C for m in c[4]];print('red pairs',len(C),'min T %.5f'%min(c[3] for c in C),'midpoints',len(M),'collapse',sum(m[0][1] for m in M),'min gap',min(M,key=lambda m:m[0][2]),'min conc',sorted(M,key=lambda m:m[0][3])[:3],'T<1',sum(c[3]<1 for c in C))
c=J('csearch.jsonl');print('csearch min',min(min(r['re']) for r in c),len(c));w=J('weakd2.jsonl');print('weak dust min',min(r['re'][1][0] for r in w if r['t']=='dust'))
