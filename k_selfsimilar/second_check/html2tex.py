import re, sys, html
s = open(sys.argv[1], encoding='utf8').read()
s = re.sub(r'<math[^>]*?alttext="([^"]*)"[^>]*>.*?</math>', lambda m: ' $' + m.group(1) + '$ ', s, flags=re.S)
s = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', s, flags=re.S)
s = re.sub(r'</(p|div|h\d|tr|li|section)>', '\n', s)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s)
s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n\s*\n+', '\n', s)
open(sys.argv[2], 'w', encoding='utf8').write(s)
