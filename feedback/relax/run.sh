export NUMBA_CACHE_DIR=/tmp/relax_cache PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
cd "$(dirname "$0")"; for N in 1601 3201; do for f in "$@"; do
[ $(df -g . | awk 'NR==2{print $4}') -lt 3 ] && exit 1
../.venv/bin/python scan.py $f $N; done; done
