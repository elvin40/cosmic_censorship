# flow-based chain (J3) of the earlier review on amplitude-changed solution 5, for comparison; exact trust-region constants
export CACHE=${CACHE:-/tmp/rpa_cache} OMP_NUM_THREADS=2; for a in .97 1.03; do AMP=$a ../.venv/bin/python ../review_quadratic_chain/j3.py 5C 400; done > logs/j3_amp.log 2>&1
