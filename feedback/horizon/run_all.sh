P=../.venv/bin/python
while read c; do echo "## $c"; $P echo_b.py $c 2>&1 | grep -vE "^  z"; done <<'Q'
64 36 -5 22 .004 2 flat
64 36 -5 22 .004 2 axial
128 48 -5 22 .002 2 axial
128 48 -6 22 .002 2 axial
128 48 -4.5 24 .002 2 axial
192 60 -5 24 .0013 2 axial
64 36 -5 22 .004 3 axial
128 48 -5 22 .002 3 axial
64 36 -5 22 .004 2 test
128 48 -5 22 .002 2 test
64 36 -5 22 .004 1 test
128 48 -5 22 .002 1 test
Q
