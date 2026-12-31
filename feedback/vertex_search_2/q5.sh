while pgrep -f q3.sh > /dev/null; do sleep 3; done
timeout 600 ../.venv/bin/python kaslin.py > kaslin.log 2>&1
timeout 600 ../.venv/bin/python kasker.py > kasker.log 2>&1
