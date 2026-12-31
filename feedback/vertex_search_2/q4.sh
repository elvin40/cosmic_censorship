while pgrep -f allgrp2.sh > /dev/null; do sleep 3; done
timeout 700 ../.venv/bin/python pinscan.py group 500 > pinscan_group.log 2>&1
