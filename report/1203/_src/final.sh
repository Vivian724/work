#!/bin/zsh
# 定稿流程：①用「黏住」设定排版并自动调图宽 → ②记下每页从哪段开始 → ③改用直接换页重建（Word 里不会有小黑点）→ ④核对版面没变
cd /private/tmp/claude-501/s/276223593716/scratchpad
unset CLEAN
for i in 1 2 3 4; do ./run.sh; python3 autofit.py > af.log; grep -q "changed 0" af.log && break; done
./run.sh && python3 breaks.py && python3 breaks.py A
export CLEAN=1; ./run.sh && python3 breaks.py B
python3 - <<'PY'
import json
for k in ('ok','wow'):
    a=json.load(open(f'out/{k}_firsts_A.json')); b=json.load(open(f'out/{k}_firsts_B.json'))
    print(k, len(a), len(b), '版面一致' if a==b else '版面不一致！')
PY
