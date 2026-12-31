import re,sys,html
t=open(sys.argv[1]).read()
t=re.sub(r'<(script|style).*?</\1>',' ',t,flags=re.S)
t=re.sub(r'<math[^>]*alttext="([^"]*)".*?</math>',lambda m:'$'+m.group(1)+'$',t,flags=re.S)
t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))).replace('\\displaystyle','')
n=int(sys.argv[3])
for m in list(re.finditer(sys.argv[2],t))[:int(sys.argv[4])]:
    print('>>',m.start(),t[max(0,m.start()-60):m.start()+n],'\n')
