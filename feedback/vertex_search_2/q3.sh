while pgrep -f allecho.sh > /dev/null; do sleep 3; done
timeout 700 ../.venv/bin/python kasecho.py > kasecho.log 2>&1
timeout 1150 ../.venv/bin/python pinscan.py echo 900 > pinscan_echo.log 2>&1
