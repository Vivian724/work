#!/bin/zsh
# 一次跑完：加框 → 组 Word → 转 PDF（只放在 Word 暂存夹，用来检查版面）→ 量每页排到哪
cd /private/tmp/claude-501/s/276223593716/scratchpad
python3 prep_images.py >/dev/null && python3 build_report.py 20261203 >/dev/null && find pg -name '*.jpg' -delete && ./topdf.sh && python3 fill.py ok wow
