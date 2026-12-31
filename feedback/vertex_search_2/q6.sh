timeout 420 ../.venv/bin/python pinscan.py group 300 > pinscan_group.log 2>&1
timeout 420 ../.venv/bin/python finite.py g4_Ci Ci 4 0 800 300
timeout 300 ../.venv/bin/python finite.py g4_C2 C2 4 0 800 240
