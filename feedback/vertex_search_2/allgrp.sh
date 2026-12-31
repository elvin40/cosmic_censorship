P=../.venv/bin/python
for g in Oh O Td Th T; do $P finite.py g_$g $g 8 0 600 150; done
for g in D3d D4h D2d D4; do $P finite.py g_$g $g 6 0 600 150; done
for g in D2h D2 D3 C4v C3v C2v; do $P finite.py g_$g $g 6 0 800 260; done
