cd "$(dirname "$0")"
for s in s2A s3A d21A d31A d32A d51A d61A s4C s2B s3B s5B; do f=logs/realaxis_$s.log; grep -q adjoint $f 2>/dev/null || ../.venv/bin/python realaxis.py $s > $f 2>&1; done
