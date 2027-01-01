#!/bin/bash
p=../.venv/bin/python
( $p attack.py 1 300 > logs/attack_1_300.log; $p attack.py 3 340 > logs/attack_3_340.log;  $p attack.py 3 480 > logs/attack_3_480.log ) 2>&1 &
( $p attack.py 5 440 > logs/attack_5_440.log; $p attack.py 5 600 > logs/attack_5_600.log ) 2>&1 &
( $p attack.py 32 340 > logs/attack_32_340.log; $p attack.py 32 480 > logs/attack_32_480.log ) 2>&1 &
wait
