while tasklist | grep -q cost2.exe; do sleep 2; done
python -X utf8 -B j7.py > j7.log 2>&1
python -X utf8 -B j3.py > j3.log 2>&1
