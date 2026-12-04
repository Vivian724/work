# 从「有黏住设定」那一版的 PDF，找出每一页是从哪一段开始，存成 breaks_*.json
# 定稿模式就照这份清单直接换页，不再靠 Word 的「与下段同页」
import json, subprocess, re, sys
D = '/Users/vivian_pm/Library/Containers/com.microsoft.Word/Data/Documents'
strip = lambda t: re.sub(r'\s+', '', t)
for key, name in (('ok', 'OK BET'), ('wow', 'WOWGames')):
    lines = subprocess.run(['swift', 'firstlines.swift', f'{D}/{name}_Version report_20261203.pdf'], capture_output=True, text=True).stdout.splitlines()
    firsts = [l.split('\t')[1] for l in lines]
    if len(sys.argv) > 1:      # 检查模式：只印出每页第一行
        json.dump(firsts, open(f'out/{key}_firsts_{sys.argv[1]}.json', 'w'), ensure_ascii=False); print(key, len(firsts), 'pages'); continue
    items = [strip(t) for t in json.load(open(f'out/{key}_items.json'))]
    br, pos = [], 0
    for pg, f in enumerate(firsts[1:], 2):
        f = strip(f)
        hit = next((i for i in range(pos, len(items)) if f and items[i].startswith(f)), None)
        if hit is None:
            # 这一页从某段的中间开始：改成整段移到新的一页（不把一段话拆在两页）
            hit = next((i for i in range(pos, len(items)) if f and f in items[i]), None)
            if hit is None: print(key, '第', pg, '页找不到对应段落：', f[:20]); continue
            print(key, '第', pg, '页：整段移到新页 →', items[hit][:20])
            kinds = json.load(open(f'out/{key}_kinds.json'))
            # 上一段如果是这一段的小标题（如「3. xxx：」），连小标题一起移，不让它孤零零留在上一页
            while hit - 1 >= pos and (kinds[hit-1], kinds[hit]) in (('1', '2'), ('lbl', '1'), ('p', 'lbl'), ('h', 'p')):
                hit -= 1
        br.append(hit); pos = hit + 1
    json.dump(br, open(f'breaks_{key}.json', 'w')); print(key, len(firsts), 'pages', len(br), 'breaks')
