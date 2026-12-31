cd "$(dirname "$0")"
# test of (H3) (core_reflection/halfmap.py, unchanged) on the resolved backgrounds. widths; constants of CORE_REFLECTION Section 5
for w in "WD=.05 NG=130" "WD=.035 NG=200" "WD=.02 NG=340" "WD=.012 NG=560"; do for k in s2B s3B s4B d32B d51B d61B; do echo "$w|$k"; done; done | xargs -P 6 -I{} sh -c 'a="{}"; IFS="|"; set -- $a; unset IFS; env $1 ../.venv/bin/python hm.py "$2" .6,.65,.7 1.35 2.1 " -1,1.5,12" 2>&1 | grep -E "true|Error" | sed "s/^/$1 | /"' > hm.log
