import re,sys
for f in sys.argv[1:]:
    L=open(f).read().split('\n'); t=[l for l in L if l.startswith('eps')]; R=[l for l in t if 'real, sign' in l.split('|')[0]]
    if not R: print(f,'no data',L[-3:]); continue
    g=lambda k:[float(re.search(k+r' ([-+\d.]+)',l).group(1)) for l in R]; r,q,s,gp,e=map(g,('rate','min q','slope','gap','eps')); i=q.index(min(q)); j=gp.index(min(gp))
    print(f,'eps values %d complex %d warnings %d'%(len(t),len(t)-len(R),sum('warn' in l for l in L)),'rate 0+: %.4f min for eps>0 %.4f, max %.4f at %.3f, end %.4f'%(r[1],min(r[1:]),max(r),e[r.index(max(r))],r[-1]),'slope at 0 %.3f at 1 %.3f'%(s[0],s[-1]),'min q %.3f at %.3f'%(q[i],e[i]),'min gap %.3f at %.3f'%(gp[j],e[j]),L[-2],'| last:',t[-1].split('|')[1][:90])
