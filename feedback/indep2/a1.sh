nohup .venv/bin/python gap.py "$(.venv/bin/python -c "
import json
print(json.dumps([[i,round(-2.6259+1.6*(i-4.2)-.05,5),round(-2.6259+1.6*(i-4.2)+.06,5),1e-7,1e-12,'MID'] for i in (4.16,4.18,4.2,4.21,4.22,4.23,4.24,4.26)]))")" > gap2.log 2>&1
