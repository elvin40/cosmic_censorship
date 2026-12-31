#!/bin/bash
# one process at a time; each argument = one quoted argument list of track.py
for a in "$@"; do f="tr_${a// /_}.log"; echo "== $a"; ( time ../.venv/bin/python track.py $a ) > "$f" 2>&1; cut -c1-1000 "$f" | grep -v "^user\|^sys\|^$"; done
