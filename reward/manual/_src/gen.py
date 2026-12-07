# Build reward/manual/Feature_Config_Guide.html (Chinese + English in one file)
import os, glob
from PIL import Image
M = '/Users/vivian_pm/Desktop/work/reward/manual/'
W = {os.path.basename(f)[:-4]: Image.open(f).size[0] for f in glob.glob(M + 'img/*.png')}

CSS = r'''
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#f5f6f8;color:#1f2937;font:20px/1.85 -apple-system,"PingFang SC","Microsoft YaHei","Segoe UI",sans-serif}
.wrap{max-width:1280px;margin:0 auto;padding:24px 32px 96px}
p{margin:10px 0}ul{margin:10px 0;padding-left:30px}li{margin:6px 0}b.k{color:#b91c1c}
.lede{font-size:21px;color:#374151;margin:0 0 18px}.note{color:#4b5563;font-size:18px}
.card{background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:28px 36px 30px;margin:0 0 28px;overflow:hidden;scroll-margin-top:76px}
.card>h2{font-size:30px;line-height:1.4;margin:0 0 18px}
.card>h2.ch{margin:-28px -36px 24px;background:#1e3a5f;color:#fff;padding:16px 36px;display:flex;align-items:center;gap:16px}
h2.ch i{flex:none;font-style:normal;width:44px;height:44px;border-radius:8px;background:#f59e0b;color:#1f2937;font-size:25px;line-height:44px;text-align:center}
h3{font-size:24px;line-height:1.5;margin:0 0 12px;border-left:6px solid #2563eb;padding-left:14px}
h3.sec{font-size:27px;color:#1e3a5f;border-left:0;padding:28px 0 0;margin:40px 0 16px;border-top:2px solid #e5e7eb;scroll-margin-top:76px}
table{width:100%;border-collapse:collapse;font-size:19px;margin:14px 0}
th,td{border:1px solid #e5e7eb;padding:12px 16px;text-align:left;vertical-align:top}th{background:#f3f4f6;font-weight:700}
.path{display:inline-block;background:#eff6ff;border:1px solid #bfdbfe;border-radius:6px;padding:3px 14px;font-size:19px;color:#1e40af;font-weight:600}
.fpath{margin:0 0 10px;font-size:18px;color:#4b5563}
.tip{background:#fff7ed;border:1px solid #fed7aa;border-left:6px solid #f59e0b;border-radius:8px;padding:14px 20px;margin:16px 0}
.ok{background:#f0fdf4;border:1px solid #bbf7d0;border-left:6px solid #22c55e;border-radius:8px;padding:14px 20px;margin:16px 0}
.old{background:#eff6ff;border:1px solid #bfdbfe;border-left:6px solid #2563eb;border-radius:8px;padding:14px 20px;margin:16px 0}.old table{background:#fff}
.n{flex:none;display:inline-block;width:32px;height:32px;border-radius:50%;background:#dc2626;color:#fff;font-weight:700;font-size:18px;line-height:32px;text-align:center}
.n.b{background:#2563eb}
ul.lg{list-style:none;padding:0;margin:10px 0}ul.lg li{display:flex;gap:14px;align-items:flex-start;margin:12px 0}ul.lg li>.n{margin-top:3px}
.st{font-size:23px;font-weight:700;margin:0 0 10px}.st b{display:inline-block;background:#2563eb;color:#fff;border-radius:6px;padding:0 14px;margin-right:12px;font-size:19px;font-weight:700}
.fig{margin:28px 0 34px}
.fig__img{background:#f3f4f6;border:1px solid #e5e7eb;border-radius:8px;padding:14px;text-align:center}
.fig__img img{display:inline-block;width:100%;height:auto;vertical-align:top;background:#fff}
.fig__txt{margin-top:14px}
.side{display:inline-block;font-size:17px;font-weight:700;border-radius:999px;padding:0 14px;margin:0 0 8px}
.side.f{background:#fef3c7;color:#92400e}.side.b{background:#dbeafe;color:#1e40af}
table.lgt{margin:0 0 10px}table.lgt th{width:30%;background:#f8fafc}table.lgt th .n{margin-right:10px;vertical-align:1px}
ul.chg{margin:0;padding-left:24px}ul.chg li{margin:0 0 6px;line-height:1.6}ul.chg li:last-child{margin:0}table.aff td:first-child{font-weight:700}table.aff td:nth-child(2):not(:last-child){color:#1e40af}table.aff tr.grp td{background:#1e3a5f;color:#fff;font-weight:700}
.langbar{position:sticky;top:0;z-index:9;background:#f5f6f8;padding:12px 0;margin:0 0 12px;display:flex;justify-content:flex-end;align-items:center}
.langbar:before{content:'语言 Language';margin-right:12px;font-size:17px;color:#4b5563;font-weight:600}
.langbar button{font:inherit;font-size:18px;font-weight:700;padding:6px 28px;border:1px solid #2563eb;background:#fff;color:#2563eb;cursor:pointer}
.langbar button:first-child{border-radius:8px 0 0 8px}.langbar button:last-child{border-radius:0 8px 8px 0;border-left:0}
.langbar button.on{background:#2563eb;color:#fff}
body.en .lang-cn,body:not(.en) .lang-en{display:none}
.cover{text-align:center;padding:64px 20px 52px;border-bottom:1px solid #e5e7eb;margin-bottom:28px}
.cover__tag{display:inline-block;padding:4px 22px;border-radius:999px;background:#e0e7ff;color:#1e3a5f;font-weight:700;font-size:19px}
.cover h1{font-size:50px;line-height:1.3;margin:26px 0 10px;color:#1e3a5f}
.cover__sub{font-size:25px;font-weight:700;letter-spacing:2px;color:#d97706;margin-bottom:26px}
.cover__for{display:inline-block;background:#1e3a5f;color:#fff;border-radius:8px;padding:8px 28px;font-size:20px}
.cover p{max-width:860px;margin:26px auto 0;color:#4b5563}
.contents h2{border-left:6px solid #1e3a5f;padding-left:14px}
ul.ctoc{list-style:none;padding:0;margin:0}ul.ctoc>li{margin:0;padding:12px 0;border-top:1px solid #eef0f3}
ul.ctoc a{color:#1f2937;text-decoration:none;font-size:21px}ul.ctoc a:hover{color:#2563eb}
ul.ctoc>li>a b{display:inline-block;width:34px;height:34px;line-height:34px;text-align:center;border-radius:6px;background:#f59e0b;color:#1f2937;margin-right:14px;font-size:19px}
ul.ctoc ul{list-style:none;margin:6px 0 0;padding-left:50px}ul.ctoc ul li{margin:2px 0}ul.ctoc ul a{font-size:19px;color:#4b5563}
@media print{.langbar{display:none}body{background:#fff}.fig,.tip,.ok,tr{break-inside:avoid}.card{border:0}.contents{break-after:page}}
'''

def build(L):
    en = L == 'en'
    T = lambda zh, e: e if en else zh
    pre = 'en-' if en else ''
    P = 'en' if en else 'cn'
    def img(name):
        f = name if name.startswith('f_') else P + '_' + name
        mw = min(1180, round(W[f] / 1.42))
        if name in ('f_all','f_card','f_hero','f_small','f_cat'): mw = min(mw, 470 if name in ('f_all','f_card') else 430)
        return '<div class="fig__img"><a href="img/%s.png" target="_blank" title="%s"><img src="img/%s.png" alt="" style="max-width:%dpx"></a></div>' % (f, T('点图看大图', 'Click to enlarge'), f, mw)
    def rows(rs):
        if not rs: return ''
        h = '<table class="lgt">'
        for n, a, b_ in rs:
            h += '<tr><th><span class="n">%s</span>%s</th><td>%s</td></tr>' % (n, a, b_)
        return h + '</table>'
    def fig(title, path, name, rs=None, extra='', front=False, step=None):
        h = '<div class="fig">'
        h += '<span class="side %s">%s</span>' % ('f' if front else 'b', T('前台效果', 'Front end: what members see') if front else T('后台操作', 'Backend: how to set it'))
        if step: h += '<div class="st"><b>%s</b>%s</div>' % (step, title)
        elif title: h += '<h3>%s</h3>' % title
        if path: h += '<p class="fpath">%s<span class="path">%s</span></p>' % (T('路径：', 'Path: '), path)
        h += img(name) + '<div class="fig__txt">' + rows(rs) + extra + '</div></div>'
        return h
    def card(i, title, body):
        return '<div class="card" id="%ss%d"><h2 class="ch"><i>%d</i>%s</h2>%s</div>' % (pre, i, i, title, body)
    def sec(i, title):
        return '<h3 class="sec" id="%ss%s">%s</h3>' % (pre, i, title)
    S = lambda n: T('步骤 %d' % n, 'Step %d' % n)

    # ---- names (English = exactly what the backend shows) ----
    MAT = T('活动配置 › 活动图素材管理', 'Activity Configuration › Activity Picture Material Management')
    P_LIST = MAT + T(' › 奖励页列表', ' › Rewards page list')
    P_HERO = MAT + T(' › 大精选', ' › Large Feature')
    CAT = T('活动配置 › 活动类别管理', 'Activity Configuration › Activity Category Management')
    P_CAT = CAT + T(' › 活动类别', ' › Activity category')
    P_TAG = CAT + T(' › 标签', ' › Tag')
    P_V2 = T('活动配置（新） › 活动列表 › 编辑 › 步骤 2「活动图片」', 'Activity Configuration V2 › Activity List › Edit › step 2 "Activity Image"')
    P_GC = T('专项活动 › 游戏挑战赛 › 「活动配置」页签', 'Special Activity › Game Challenge › "Activity Config" tab')
    FRONT = T('前台 › Rewards（奖励页）', 'Front end › Rewards')

    out = []
    # cover + contents
    toc = [(1, T('认识新版奖励页', 'The new Rewards page'), []),
           (2, T('活动卡：让活动出现在奖励页', 'Activity card: put an activity on the Rewards page'),
            [('2-1', T('2.1 专项活动（举例：游戏挑战赛）', '2.1 Special Activity (example: Game Challenge)')),
             ('2-2', T('2.2 活动配置（新）（举例：预约活动）', '2.2 Activity Configuration V2 (example: Reservation Event)')),
             ('2-3', T('2.3 素材', '2.3 Material'))]),
           (3, T('奖励页列表：排序、标签、小精选', 'Rewards page list: order, Tag, Small feature'),
            [('3-1', T('3.1 调排序', '3.1 Change the order')), ('3-2', T('3.2 挂标签', '3.2 Set a tag')), ('3-3', T('3.3 开小精选', '3.3 Turn on Small feature'))]),
           (4, T('大精选', 'Large Feature'), []), (5, T('活动类别', 'Activity category'), []), (6, T('标签清单', 'Tag list'), []),
           (7, T('图片尺寸', 'Image sizes'), []), (8, T('常见问题', 'Common problems'), [])]
    th = ''
    for i, t, subs in toc:
        th += '<li><a href="#%ss%d"><b>%d</b>%s</a>' % (pre, i, i, t)
        if subs: th += '<ul>' + ''.join('<li><a href="#%ss%s">%s</a></li>' % (pre, k, v) for k, v in subs) + '</ul>'
        th += '</li>'
    out.append('<div class="cover"><span class="cover__tag">%s</span><h1>%s</h1><div class="cover__sub">%s</div><div class="cover__for">%s</div><p>%s</p></div>' % (
        T('后台操作手册', 'Back Office Manual'), T('奖励中心改版', 'Rewards Center Revamp'), T('后台配置教学手册', 'Backend Configuration Guide'),
        T('对象：后台配置人员', 'For: backend configuration staff'),
        T('本手册说明奖励中心改版后的后台配置方式。各功能依「前台效果 → 后台操作」编排，图中编号对应图下说明。',
          'This guide explains how to configure the revamped Rewards Center in the backend. Each feature shows the front-end result first, then the backend steps. The numbers on each picture match the notes under it.')))
    out.append('<div class="card contents"><h2>%s</h2><ul class="ctoc">%s</ul></div>' % (T('目录', 'Contents'), th))

    # three things
    out.append('<div class="card"><h2>%s</h2><ul class="lg">%s</ul></div>' % (T('先记住三件事', 'Three things to remember'), ''.join(
        '<li><span class="n b">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate([
            T('<b>活动卡是一整张图。</b>文字、日期都做在图里，系统只在图上加标签和按钮。所以每个活动都要传一张「奖励列表图」。',
              '<b>An activity card is one whole image.</b> The text and dates are part of the image. The system only adds a tag and a button on top. So every activity needs a "Rewards list image".'),
            T('<b>图片在各活动自己的设定页传。</b>活动的状态、时间、图片，都回活动自己的页面改。',
              '<b>Upload images on each activity\'s own settings page.</b> Status, time and images are all changed on the activity\'s own page.'),
            T('<b>排序、标签、小精选集中在「奖励页列表」管。</b>大精选在它旁边的「大精选」页签。',
              '<b>Order, Tag and Small feature are managed in "Rewards page list".</b> Large Feature is the tab next to it.')]))))

    # 1 overview
    out.append(card(1, T('认识新版奖励页', 'The new Rewards page'),
        '<p class="lede">%s</p>' % T('新版奖励页由上到下分四块。每一块在后台不同的地方设。', 'The new Rewards page has four blocks from top to bottom. Each block is set in a different place in the backend.') +
        fig(T('前台四块，各在后台哪里设', 'Four blocks and where to set each one'), FRONT, 'f_all', [
            (1, T('大精选', 'Large Feature'), T('最上面的大图。在「活动图素材管理 › 大精选」设（第 4 节）。', 'The big image at the top. Set it in "Activity Picture Material Management › Large Feature" (Section 4).')),
            (2, T('小精选', 'Small feature'), T('大图下面的小格子，最多 4 个。在「奖励页列表」打开「小精选」开关（第 3.3 节）。', 'The small boxes under the big image. Maximum 4. Turn on the "Small feature" switch in "Rewards page list" (Section 3.3).')),
            (3, T('活动类别', 'Activity category'), T('一排可以点的分类。在「活动类别管理」设（第 5 节）。', 'The row of categories members can click. Set it in "Activity Category Management" (Section 5).')),
            (4, T('活动卡', 'Activity cards'), T('一张卡＝一个活动。图在各活动自己的设定页传（第 2 节）；排序、标签在「奖励页列表」设（第 3 节）。', 'One card = one activity. Upload the image on the activity\'s own settings page (Section 2). Set order and tag in "Rewards page list" (Section 3).'))],
            '<p class="note">%s</p>' % T('图是 H5（手机）版。PC 版同样这四块，由上到下排。', 'The picture shows the H5 (mobile) version. PC has the same four blocks from top to bottom.'), front=True)))

    # 2 activity card
    b2 = '<p class="lede">%s</p>' % T('想让一个活动出现在奖励页，就要让它有一张「活动卡」。', 'To show an activity on the Rewards page, it needs an "activity card".')
    b2 += fig(T('活动卡长这样', 'What an activity card looks like'), FRONT, 'f_card', [
        ('A', T('左上角标签', 'Tag at the top left'), T('在「奖励页列表」按「标签」钮选的那一个（第 3.2 节）。没选就不显示。', 'The tag you select with the "Tag" button in "Rewards page list" (Section 3.2). No tag selected = nothing shown.')),
        ('B', T('金色礼物钮', 'Gold gift button'), T('不用设。会员在这个活动有奖可领时，系统自动显示，并把这张卡排到最前。', 'No setup needed. The system shows it when the member has a reward to claim in this activity, and moves the card to the front.')),
        ('C', T('蓝色箭头钮', 'Blue arrow button'), T('不用设。没有可领的奖时显示这个。', 'No setup needed. Shown when there is nothing to claim.'))],
        '<p>%s</p>' % T('卡片中间整张图，就是你传的<b>「奖励列表图」</b>。', 'The whole picture in the middle of the card is the <b>"Rewards list image"</b> you upload.'), front=True)
    b2 += '<div class="ok"><b>%s</b><ul>%s</ul></div>' % (T('活动卡出现的四个条件，缺一个就不显示：', 'An activity card shows only when all four conditions are met:'), ''.join('<li>%s</li>' % x for x in [
        T('活动状态是开启。', 'The activity status is on.'),
        T('现在在显示时间内。有设显示时间就只看显示时间；没设就看活动时间；都没设就一直显示。', 'The current time is inside the display time. If a display time is set, only the display time is checked. If not, the activity time is checked. If neither is set, the card always shows.'),
        T('有传奖励列表图。', 'The Rewards list image is uploaded.'),
        T('活动配置（新）的活动，还要「奖励页列表设置」是开启。', 'For Activity Configuration V2 activities, "Rewards page list settings" must also be Open.')]))
    b2 += '<h3>%s</h3><p>%s</p>' % (T('先找到你的活动', 'Find your activity first'), T('活动分三种，配置的位置不一样。在下表找到你的活动，照「后台路径」进去。', 'There are three types of activity, and each is set in a different place. Find your activity in the table below and follow the "Backend path".'))
    SA = T('专项活动 › ', 'Special Activity › ')
    def ul(x):
        if not isinstance(x, list): x = x.strip().replace('. ', '.\n').replace('。', '\n').split('\n')
        x = [i.strip().rstrip('.') for i in x]
        return '<ul class="chg">' + ''.join('<li>%s</li>' % i.strip() for i in x if i.strip()) + '</ul>'
    base = T(['「奖励列表图」', '「排序」', '「活动类型」'], ['"Rewards list image"', '"Sort"', '"type of activity"'])
    flt = T('「首页浮窗设置」（要当小精选才需要）', '"Homepage floating window settings" (only needed for Small feature)')
    nosort = T('这页没有排序栏位，顺序到「奖励页列表」的「奖励页排序」改（3.1）', 'This page has no sort field. Change "Rewards page order" in "Rewards page list" (3.1)')
    acts = [
        (T('充值活动', 'Recharge Activity'), SA + T('充值活动 › 「活动配置」页签', 'Recharge Activity › "Activity Configuration" tab'), base),
        (T('消费活动', 'Consumption Activity'), SA + T('消费活动 › 「优惠活动」页签 › 创建活动／修改', 'Consumption Activity › "Promotions" tab › Create activity / Edit'), T(['PC：「奖励列表图」', 'H5：「奖励列表图（APP旧版本）」「奖励列表图（新版本）」', '「排序」', '「活动类型」'], ['PC: "Rewards list image"', 'H5: "Rewards list image（Legacy app）" and "Rewards list image（New version）"', '"Sort"', '"type of activity"'])),
        (T('盈利活动', 'Rebate'), SA + T('盈利活动 › 「活动列表」页签 › 创建活动／修改', 'Rebate › "Activity List" tab › Create activity / Edit'), base),
        (T('每日首充活动', 'Daily Recharge Activity'), SA + T('每日首充活动 › 「活动列表」页签 › 新增／编辑', 'Daily Recharge Activity › "Activity List" tab › Add / Edit'), base),
        (T('每日存款活动', 'Daily Deposit Activity'), SA + T('每日存款活动 › 「活动列表」页签 › 新增／编辑', 'Daily Deposit Activity › "Activity List" tab › Add / Edit'), base + [flt]),
        (T('新用户首充活动', 'Newbie First Deposit Activity'), SA + T('新用户首充活动 › 「活动配置」页签', 'Newbie First Deposit Activity › "Activity Configuration" tab'), base),
        (T('游戏挑战赛', 'Game Challenge'), P_GC, T(['奖励列表图：「PC」「移动端（APP旧版本）」「移动端（新版本）」', '「排序」', '「活动类别」'], ['Rewards list image: "PC", "Mobile（Legacy app）", "Mobile（New version）"', '"Sort Order"', '"Activity category"'])),
        (T('Okbet排行榜', 'Okbet Leaderboard'), SA + T('Okbet排行榜 › 「活动列表」页签 › 新增活动／编辑', 'Okbet Leaderboard › "Activity List" tab › New event / Edit'), T(['「奖励列表图」', '「排序」', '「活动类别」'], ['"Rewards list image"', '"Sort"', '"Activity category"']) + [flt]),
        (T('大奖池活动', 'Jackpot Activity'), SA + T('大奖池活动 › 活动配置 › 「当前活动配置」页签', 'Jackpot Activity › Activity Config › "Current Config" tab'), T(['「奖励列表图」（PC、H5）', '「活动类别」'], ['"Rewards list image" (PC, H5)', '"Activity category"']) + [nosort]),
        (T('vip返水加码活动', 'VIP Cashback Boost Promotion'), SA + T('vip返水加码活动 › 「优惠活动」页签 › 创建活动／修改', 'VIP Cashback Boost Promotion › "Promotions" tab › Create activity / Edit'), T(['「排序」', '「奖励列表图」（PC、H5）', '「活动类别」', '三个栏位都在编辑表单的「奖励配置」下面'], ['"Sort"', '"Rewards list image" (PC, H5)', '"Activity category"', 'All three fields are under "Reward configuration" in the edit form'])),
        (T('每日特别返水', 'Daily Special'), SA + T('每日特别返水 › 「活动配置」页签', 'Daily Special › "Activity Configuration" tab'), T(['「奖励列表图」（PC、H5）', '「活动类别」'], ['"Rewards list image" (PC, H5)', '"Activity category"']) + [nosort])]
    v2x = ul(T(['「奖励页列表设置」选开启', '三张图：「PC」「H5（APP旧版本）」「H5（新版本）」', '「排序」', '「活动类别」'], ['Set "Rewards page list settings" to Open', 'Three images: "PC", "H5（Legacy app）", "H5（New version）"', '"Sort"', '"Activity category"']))
    t = '<table class="aff"><tr><th style="width:18%%">%s</th><th style="width:32%%">%s</th><th>%s</th></tr>' % (T('活动', 'Activity'), T('后台路径', 'Backend path'), T('这一页要设的栏位', 'Fields to set on this page'))
    t += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('专项活动（各活动自己的设定页，做法见 2.1）', 'Special Activity (each activity\'s own settings page, see 2.1)')
    t += ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (a[0], a[1], ul(a[2])) for a in acts)
    t += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('活动配置（新）（编辑活动的步骤 2，做法见 2.2）', 'Activity Configuration V2 (step 2 of Edit Activity, see 2.2)')
    t += '<tr><td>%s</td><td rowspan="3">%s</td><td>%s</td></tr>' % (T('预约活动', 'Reservation Event'), P_V2, v2x)
    t += '<tr><td>%s</td><td>%s</td></tr>' % (T('每日挑战活动', 'Daily Challenge'), ul(T('同预约活动。', 'Same as Reservation Event.')))
    t += '<tr><td>%s</td><td>%s</td></tr>' % (T('周卡活动', 'Weekly Card Event'), ul(T(['同预约活动', 'H5 只有「H5（新版本）」一张'], ['Same as Reservation Event', 'H5 has only one image: "H5（New version）"'])))
    t += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('素材（不属于上面两种的活动，做法见 2.3）', 'Material (activities that are not in the two types above, see 2.3)')
    t += '<tr><td>%s</td><td rowspan="2">%s</td><td>%s</td></tr>' % (T('PC 素材', 'PC material'), P_LIST, ul(T(['「标题」', '「奖励列表图」', '「排序」', '「活动类型」'], ['"Title"', '"Rewards list image"', '"Sort"', '"type of activity"'])))
    t += '<tr><td>%s</td><td>%s</td></tr>' % (T('H5 素材', 'H5 material'), ul(T(['「标题」', '「奖励列表图（APP旧版本）」「奖励列表图（新版本）」', '「排序」', '「活动类型」'], ['"Title"', '"Rewards list image（Legacy app）" and "Rewards list image（New version）"', '"Sort"', '"type of activity"'])))
    t += '</table><p class="note">%s</p>' % T('表里没写到的栏位，照原本的方式填。', 'Fill in the fields that are not in the table the same way as before.')
    b2 += t
    # production in-use activities (spec overview: 上生产要留意)
    b2 += '<h3>%s</h3><p>%s</p>' % (T('上生产前要做的事', 'What to do before going live'),
        T('旧版 App 的奖励页没有改版，图的版型跟新版不一样。所以下面这些活动的 H5 奖励列表图分成两张，画面上都是「APP旧版本」在前、「新版本」在后。<b>「APP旧版本」</b>就是原本那个栏位改了名称，旧版 App 正在用的图已经在里面。<b>「新版本」</b>是新增的上传区，给新版奖励页（H5、新版 App）用。',
          'The Rewards page in the old App is not changed, and it uses a different image layout. So for the activities below, the H5 Rewards list image is split into two. On every screen, "Legacy app" comes first and "New version" comes after it. <b>"Legacy app"</b> is the original field with a new name, and the image the old App is using is already in it. <b>"New version"</b> is a new upload field for the new Rewards page (H5 and the new App).'))
    nv, lg = T('（新版本）', '（New version）'), T('（APP旧版本）', '（Legacy app）')
    def two_(n): return ul(['「%s%s」' % (n, lg), '「%s%s」' % (n, nv)] if not en else ['"%s%s"' % (n, lg), '"%s%s"' % (n, nv)])
    p = '<table class="aff"><tr><th style="width:26%%">%s</th><th style="width:40%%">%s</th><th>%s</th></tr>' % (T('活动', 'Activity'), T('图在哪里配', 'Where to set the images'), T('H5 的两张图叫什么', 'Names of the two H5 images'))
    p += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('专项活动（图在活动自己的设定页配，做法见 2.1）', 'Special Activity (set the images on the activity\'s own settings page, see 2.1)')
    p += '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (T('消费活动', 'Consumption Activity'), acts[1][1], two_(T('奖励列表图', 'Rewards list image')))
    p += '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (T('游戏挑战赛', 'Game Challenge'), P_GC, two_(T('移动端', 'Mobile')))
    p += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('活动配置（新）（图在编辑活动的步骤 2 配，做法见 2.2）', 'Activity Configuration V2 (set the images in step 2 of Edit Activity, see 2.2)')
    p += '<tr><td>%s</td><td rowspan="2">%s</td><td rowspan="2">%s</td></tr>' % (T('每日挑战活动', 'Daily Challenge'), P_V2, two_('H5'))
    p += '<tr><td>%s</td></tr>' % T('预约活动', 'Reservation Event')
    p += '<tr class="grp"><td colspan="3">%s</td></tr>' % T('H5 素材（其余正在用的活动都是素材，做法见 2.3）', 'H5 material (all other activities in use are materials, see 2.3)')
    mats = T(['邀请好友活动（新）', '大奖池活动（golden draw）', 'OKGames百家乐联赛第一季', '圣诞节线下活动', 'okbet排行榜', 'colorgame翻倍活动'],
             ['Invite Friends (new)', 'Jackpot Activity (golden draw)', 'OKGames Baccarat League Season 1', 'Christmas offline event', 'okbet Leaderboard', 'colorgame multiplier event'])
    p += '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (ul(mats), P_LIST + T(' › H5版活动素材', ' › H5 activity materials'), two_(T('奖励列表图', 'Rewards list image')))
    p += '</table>'
    b2 += p
    b2 += '<div class="tip"><b>%s</b><ul>%s</ul></div>' % (T('上生产前请照这三点做：', 'Before going live, do these three things:'), ''.join('<li>%s</li>' % x for x in [
        T('<b>把上面每个活动的「新版本」那张传好。</b>没传，新版奖励页不显示这张卡。', '<b>Upload the "New version" image for every activity above.</b> Without it, the card does not show on the new Rewards page.'),
        T('<b>「APP旧版本」那张不要动。</b>旧版 App 的奖励页要照原本的样子显示。这张没有图，旧版 App 的奖励页就不显示这张卡。', '<b>Do not change the "Legacy app" image.</b> The Rewards page in the old App must look the same as before. Without this image, the card does not show in the old App.'),
        T('其他活动没有「APP旧版本」，H5 只有一张图。', 'Other activities have no "Legacy app" image. Their H5 has only one image.')]))
    # 2.1
    b2 += sec('2-1', T('2.1 专项活动：在活动自己的设定页传图', '2.1 Special Activity: upload the image on the activity\'s own settings page'))
    b2 += '<p>%s</p>' % T('<b>举例：游戏挑战赛</b>（生产环境正在用）。其他专项活动做法一样，都是进该活动自己的设定页；各活动的路径看上面的表。', '<b>Example: Game Challenge</b> (in use on production). Other Special Activities work the same way: open the activity\'s own settings page. See the table above for each path.')
    b2 += fig(T('确认时间、状态，选活动类别，填排序', 'Check the time and status, select the category, set the order'), P_GC, 'gc_top', [
        (1, T('展示时间', 'Display Time'), T('在这段时间内，活动卡才会出现。', 'The card shows only during this time.')),
        (2, T('活动状态', 'Activity Status'), T('要选「开启」。', 'Select "Open".')),
        (3, T('活动类别', 'Activity category'), T('勾这个活动要出现在哪些类别，可以勾多个。没勾就只出现在「ALL」。', 'Tick the categories this activity belongs to. You can tick more than one. If none is ticked, the activity only shows under "ALL".')),
        (4, T('排序', 'Sort Order'), T('数字越大，卡片越前面。在「奖励页列表」改「奖励页排序」，改的也是这个值。', 'A higher number puts the card nearer the front. Changing "Rewards page order" in "Rewards page list" changes this same value.'))], step=S(1))
    b2 += fig(T('传三张奖励列表图，保存', 'Upload the three Rewards list images, then save'), P_GC, 'gc_img', [
        (1, 'PC', T('PC 版奖励页用。建议 1368×560。', 'For the PC Rewards page. Recommended 1368×560.')),
        (2, T('移动端（APP旧版本）', 'Mobile（Legacy app）'), T('原本的栏位改了名称。旧版 App 用这张，图照旧不用动。', 'The original field with a new name. The old App uses this image. Leave it as it is.')),
        (3, T('移动端（新版本）', 'Mobile（New version）'), T('新增的栏位。新版奖励页（H5、新版 App）用这张。建议 1100×600。', 'A new field. The new Rewards page (H5 and the new App) uses this image. Recommended 1100×600.'))],
        '<p>%s</p>' % T('没传图，活动卡不会出现：新版奖励页看「移动端（新版本）」那张，旧版 App 看「移动端（APP旧版本）」那张。传完拉到最下面按<b>「保存」</b>。', 'Without the image, the card does not show: the new Rewards page checks "Mobile（New version）", and the old App checks "Mobile（Legacy app）". After uploading, scroll to the bottom and click <b>"Save"</b>.'), step=S(2))
    b2 += '<div class="tip">%s</div>' % T('<b>留意：</b>充值活动、消费活动、盈利活动、每日首充活动的「排序」同时管首页，改了首页的顺序也会跟着变。其他活动的「排序」只排奖励页。', '<b>Note:</b> For Recharge Activity, Consumption Activity, Rebate and Daily Recharge Activity, "Sort" also controls the homepage. If you change it, the order on the homepage changes too. For other activities, "Sort" only orders the Rewards page.')
    # 2.2
    b2 += sec('2-2', T('2.2 活动配置（新）：在步骤 2 开「奖励页列表设置」', '2.2 Activity Configuration V2: turn on "Rewards page list settings" in step 2'))
    b2 += '<p>%s</p>' % T('<b>举例：预约活动</b>（生产环境正在用）。每日挑战活动、周卡活动在同一个位置配，做法一样。', '<b>Example: Reservation Event</b> (in use on production). Daily Challenge and Weekly Card Event are set in the same place, in the same way.')
    b2 += fig(T('进到步骤 2「活动图片」', 'Go to step 2 "Activity Image"'), P_V2, 'v2nav', [
        (1, T('活动图片', 'Activity Image'), T('在活动列表按该活动的「编辑」，再点左边的步骤 2。然后往下拉到最下面，找到「奖励页列表设置」。', 'In Activity List, click "Edit" on the activity, then click step 2 on the left. Scroll down to the bottom and find "Rewards page list settings".'))], step=S(1))
    b2 += fig(T('开启、传图、填排序', 'Turn it on, upload images, set the order'), P_V2, 'v2list', [
        (1, T('开启／关闭', 'Open / Closed'), T('选<b>「开启」</b>。这个开关一改就生效，不用等保存。选「关闭」，这个活动就不进奖励页，小精选、大精选也不会出现。', 'Select <b>"Open"</b>. This switch takes effect at once, without saving. If you select "Closed", the activity is not on the Rewards page, and it does not show in Small feature or Large Feature either.')),
        (2, T('三张图', 'Three images'), T('「PC」、「H5（APP旧版本）」（给旧版 App）、「H5（新版本）」（给新版奖励页）。开启后都必填。', '"PC", "H5（Legacy app）" (for the old App) and "H5（New version）" (for the new Rewards page). All are required when the switch is Open.')),
        (3, T('排序、活动类别', 'Sort, Activity category'), T('排序数字越大越前面。活动类别可以选多个。上面「首页浮窗设置」里也有一个排序，那个只管首页。', 'A higher sort number appears first. You can select more than one category. "Homepage Floating Window" above has its own sort, which only controls the homepage.'))], step=S(2))
    # 2.3
    b2 += sec('2-3', T('2.3 素材：在奖励页列表新增', '2.3 Material: add it in Rewards page list'))
    b2 += '<p>%s</p>' % T('不属于专项活动、也不属于活动配置（新）的活动，用「素材」放上奖励页。生产环境大部分的活动卡都是素材。', 'If an activity is not a Special Activity and not in Activity Configuration V2, use a "material" to put it on the Rewards page. Most activity cards on production are materials.')
    b2 += '<div class="old">%s</div>' % T('<b>素材配置是原本就有的功能，操作方式没有变。</b>只有名称换了：原「优惠活动」页签现在叫「奖励页列表」，原「标题图片」现在叫「奖励列表图」。H5 素材多一张「奖励列表图（新版本）」。其余照原本的方式配置。',
        '<b>Material setup is an existing feature. The way you use it has not changed.</b> Only names were changed: the old promotions tab is now "Rewards page list", and the old title image is now "Rewards list image". An H5 material has one more image, "Rewards list image（New version）". Everything else works as before.')
    b2 += fig(T('选端别，按新增', 'Choose PC or H5, then click Add'), P_LIST, 'mat_btn', [
        (1, T('PC版活动素材／H5版活动素材', 'PC activity materials / H5 activity materials'), T('先点要新增的那一端。PC、H5 是两笔资料，要各建一次。', 'Click the one you want to add to. PC and H5 are two separate records, so create one for each.')),
        (2, T('新增H5素材', 'Add H5 material'), T('按右上的新增钮。在 PC 页签，这颗钮是「新增PC素材」。', 'Click the Add button at the top right. On the PC tab, this button is "Add PC material".'))], step=S(1))
    b2 += fig(T('填标题、图、排序', 'Fill in the title, images and sort'), P_LIST + T(' › 新增H5素材', ' › Add H5 material'), 'mat_top', [
        (1, T('标题', 'Title'), T('活动名称。', 'The name of the activity.')),
        (2, T('奖励列表图（APP旧版本）', 'Rewards list image（Legacy app）'), T('原本的栏位改了名称。旧版 App 用这张，图照旧不用动。', 'The original field with a new name. The old App uses this image. Leave it as it is.')),
        (3, T('奖励列表图（新版本）', 'Rewards list image（New version）'), T('新增的栏位。新版奖励页的活动卡用这张。建议 1100×600。', 'A new field. The activity card on the new Rewards page uses this image. Recommended 1100×600.')),
        (4, T('排序', 'Sort'), T('数字越大越前面。和「奖励页列表」的「奖励页排序」是同一个值。', 'A higher number appears first. It is the same value as "Rewards page order" in "Rewards page list".'))],
        '<p class="note">%s</p>' % T('这四个都是必填。往下的「首页浮窗排序」「币种」「语系」也是必填，照原本的填法。<br>PC 素材只有一张「奖励列表图」，建议 1368×560。', 'These four are required. Further down, "Floating Window Sort", "Currency" and "Language" are also required. Fill them in the same way as before.<br>A PC material has only one "Rewards list image". Recommended 1368×560.'), step=S(2))
    b2 += fig(T('勾活动类型，确定', 'Tick "type of activity", then submit'), P_LIST + T(' › 新增H5素材', ' › Add H5 material'), 'mat_type', [
        (1, T('活动类型', 'type of activity'), T('决定这张卡出现在哪些类别，可以勾多个。', 'This decides which categories the card shows under. You can tick more than one.'))],
        '<p>%s</p>' % T('其余栏位（跳转方式、内容、时间、币种、语系等）照原本的填法。填完拉到最下面按「确定」。', 'Fill in the other fields (jump method, content, time, currency, language and so on) the same way as before. Then scroll to the bottom and click "Submit".'), step=S(3))
    out.append(card(2, T('活动卡：让活动出现在奖励页', 'Activity card: put an activity on the Rewards page'), b2))

    # 3 list
    b3 = '<p><span class="path">%s</span></p><p class="lede">%s</p>' % (P_LIST, T('这一页列出会进奖励页的全部活动。PC、H5 各一张表，用页签切换。表很宽，后面的栏位要往右拉。', 'This page lists every activity that goes to the Rewards page. PC and H5 each have a table; switch with the tabs. The table is wide, so scroll right to see the last columns.'))
    b3 += '<div class="old">%s</div>' % T('<b>这一页就是原本的素材列表。</b>素材的新增、编辑、删除、状态开关都照原本的用法。这次多的是：把其他活动也列进来，加上「来源」「标签」「小精选」三栏，以及可以直接在格子里改「奖励页排序」。H5 页签的图分成「奖励列表图（APP旧版本）」「奖励列表图（新版本）」两栏。', '<b>This page is the existing material list.</b> Adding, editing, deleting and switching a material on or off all work as before. What is new: other activities are now listed here too, three columns are added (Source, Tag, Small feature), and the order can be changed directly in the table. On the H5 tab the image is in two columns: "Rewards list image（Legacy app）" and "Rewards list image（New version）".')
    b3 += fig(T('表的左半', 'Left half of the table'), P_LIST, 'list_l', [
        (1, T('来源筛选', 'Source filter'), T('选一种来源，按「搜索」，只看那一种活动。', 'Select a source and click "Search" to see only that type of activity.')),
        (2, T('来源', 'Source'), T('这张卡从哪来。「活动图素材管理」＝素材；其他是活动名称。', 'Where the card comes from. "Activity image material" = a material. The others are activity names.')),
        (3, T('奖励页排序', 'Rewards page order'), T('可以直接改，见 3.1。', 'Can be changed here. See 3.1.')),
        (4, T('操作', 'Operation'), T('素材是「编辑、删除、标签」；其他活动是「前往设定、标签」。「前往设定」会跳到该活动的设定页。', 'A material has "Edit, Delete, Tag". Other activities have "Go to settings, Tag". "Go to settings" opens that activity\'s settings page.'))])
    b3 += fig(T('表的右半（往右拉）', 'Right half of the table (scroll right)'), P_LIST, 'list_r', [
        (5, T('标签', 'Tag'), T('这个活动挂的标签，见 3.2。', 'The tag on this activity. See 3.2.')),
        (6, T('小精选', 'Small feature'), T('开关＋首页浮窗图预览，见 3.3。', 'A switch with a preview of the homepage floating image. See 3.3.')),
        (7, T('状态', 'Status'), T('素材可以直接开关。其他活动只显示「开启」，要关请按「前往设定」回活动页关。', 'A material can be switched on or off here. Other activities only show "Enable". To turn one off, click "Go to settings" and do it on the activity page.'))],
        '<div class="tip">%s</div>' % T('<b>找不到某个活动？</b>专项活动、活动配置（新）的活动，只有状态开启的才会列在这里。先回活动页把它开启。', '<b>Cannot find an activity?</b> Special Activity and Activity Configuration V2 activities are listed here only when their status is on. Turn the activity on in its own page first.'))
    b3 += sec('3-1', T('3.1 调排序', '3.1 Change the order'))
    b3 += '<p>%s</p>' % T('排序决定活动卡在前台的先后。', 'The order decides which activity card comes first on the front end.')
    b3 += fig('', P_LIST, 'sort', [(1, T('奖励页排序', 'Rewards page order'), T('在格子里改数字，再点一下格子外面，就保存了。', 'Change the number in the box, then click outside the box. It is saved.'))],
        '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in [
            T('数字越大越前面，前台照这个数字排。', 'A higher number appears first. The front end follows this number.'),
            T('「奖励页排序」和活动设定页的「排序」是同一个值，两边改哪边都行。', '"Rewards page order" is the same value as "Sort" on the activity settings page. You can change it in either place.'),
            T('大奖池活动、每日特别返水的设定页没有排序栏位，只能在这里改。', 'Jackpot Activity and Daily Special have no sort field on their settings pages. Change their order here.'),
            T('已登录的会员，有奖可领的卡会自动排到最前，其余才照排序。', 'For logged-in members, cards with a reward to claim are moved to the front automatically. The rest follow this order.')]))
    b3 += sec('3-2', T('3.2 挂标签', '3.2 Set a tag'))
    b3 += fig(T('标签显示在活动卡左上角', 'The tag shows at the top left of the card'), FRONT, 'f_card', [('A', T('标签', 'Tag'), T('一张卡最多一个标签。', 'One card has at most one tag.'))], front=True)
    b3 += fig(T('按「标签」', 'Click "Tag"'), P_LIST, 'tag_btn', [(1, T('标签', 'Tag'), T('在要设定的那一列，按操作栏最右边的「标签」。', 'On the row you want, click "Tag" at the far right of the Operation column.'))], step=S(1))
    b3 += fig(T('选一个，确定', 'Select one, then confirm'), P_LIST + T(' › 操作栏「标签」', ' › "Tag" in the Operation column'), 'tag_dlg', [
        (1, T('标签', 'Tag'), T('下拉选一个。一个活动只能选一个；选「无」就是不显示。', 'Select one from the list. One activity can have only one tag. "None" means no tag is shown.')),
        (2, T('确定', 'Confirm'), T('按下后，列表的标签栏、前台活动卡左上角会跟着变。', 'After you click it, the Tag column in the list and the top-left corner of the card on the front end are updated.')),
        (3, T('前往标签管理', 'Go to tag management'), T('清单里没有要的标签，点这里去新增（第 6 节）。', 'If the tag you need is not in the list, click here to add it (Section 6).'))], step=S(2))
    b3 += sec('3-3', T('3.3 开小精选', '3.3 Turn on Small feature'))
    b3 += fig(T('小精选在大图下面', 'Small feature is under the big image'), FRONT, 'f_small', None,
        '<p>%s</p>' % T('每一格是一个活动，最多 4 格。格子里的图＝该活动的<b>首页浮窗图</b>。', 'Each box is one activity. Maximum 4 boxes. The picture in a box is that activity\'s <b>homepage floating image</b>.'), front=True)
    b3 += fig(T('在「小精选」栏开关', 'Use the switch in the "Small feature" column'), P_LIST, 'pick', [
        (1, T('蓝色＝已开启', 'Blue = on'), T('点一下开或关。开关下面的小图，就是前台会显示的图。', 'Click to turn it on or off. The small picture under the switch is what the front end will show.')),
        (2, T('灰色、点不动', 'Grey and cannot be clicked'), T('这个活动还没传首页浮窗图。按「前往设定」（素材按「编辑」）去传。', 'This activity has no homepage floating image yet. Click "Go to settings" (for a material, click "Edit") and upload it.')),
        (3, '「—」' if not en else '"—"', T('这个活动没有首页浮窗设置，不能当小精选。', 'This activity has no homepage floating window settings, so it cannot be a Small feature.'))],
        '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in [
            T('<b class="k">最多开 4 个。</b>要开第 5 个时，系统会请你先关一个。', '<b class="k">Maximum 4.</b> When you try to turn on a 5th one, the system asks you to turn one off first.'),
            T('PC、H5 是同一个开关，一边开另一边也开。', 'PC and H5 share the same switch. Turning it on in one tab turns it on in the other.'),
            T('前台的顺序照排序，数字大的在前。', 'The order on the front end follows the sort number. A higher number appears first.'),
            T('要换小精选的图：回活动设定页换首页浮窗图。', 'To change the Small feature image, change the homepage floating image on the activity settings page.'),
            T('素材的小精选只看 H5 那一笔，PC 表的素材显示「—」。', 'For materials, Small feature only uses the H5 record. Materials in the PC table show "—".')]))
    out.append(card(3, T('奖励页列表：排序、标签、小精选', 'Rewards page list: order, Tag, Small feature'), b3))

    # 4 large feature
    b4 = '<p><span class="path">%s</span></p><p class="lede">%s</p>' % (P_HERO, T('奖励页最上面的大图。目前只能关联「每日挑战活动」，而且一次只能配一笔。', 'The big image at the top of the Rewards page. For now it can only be linked to "Daily Challenge", and only one record at a time.'))
    b4 += fig(T('大精选在奖励页最上面', 'Large Feature is at the top of the Rewards page'), FRONT, 'f_hero', None, '<p>%s</p>' % T('会员点这张大图，会进到关联的那个活动。', 'When a member clicks this image, the linked activity opens.'), front=True)
    b4 += fig(T('按「新增大精选」', 'Click "Add Large Feature"'), P_HERO, 'hero_list', [
        (1, T('新增大精选', 'Add Large Feature'), T('按下后开弹窗。', 'Opens the dialog.')),
        (2, T('状态', 'Status'), T('开关。新增完要回来这里打开（步骤 3）。', 'A switch. After adding, come back here and turn it on (step 3).'))], step=S(1))
    b4 += fig(T('由上到下填，按确定', 'Fill in from top to bottom, then confirm'), P_HERO + T(' › 新增大精选', ' › Add Large Feature'), 'hero_dlg', [
        (1, T('PC 大精选图', 'PC large feature image'), T('必填，建议 2400×640。', 'Required. Recommended 2400×640.')),
        (2, T('H5 大精选图', 'H5 large feature image'), T('必填，建议 1100×672。', 'Required. Recommended 1100×672.')),
        (3, T('关联活动', 'Linked activity'), T('选「每日挑战活动」。', 'Select "Daily Challenge".')),
        (4, T('活动名称', 'Event name'), T('选要放的那一个活动。只会列出状态开启的活动。', 'Select the activity to show. Only activities that are on are listed.')),
        (5, T('排序', 'Sort order'), T('数字大的在前。', 'A higher number appears first.'))], step=S(2))
    b4 += '<div class="tip">%s</div>' % T('<b>步骤 3：回到列表，把「状态」开关打开。</b>新增的一笔预设是关闭的，不开前台不会出现。', '<b>Step 3: go back to the list and turn on the "Status" switch.</b> A new record is off by default. It does not show on the front end until you turn it on.')
    b4 += '<h3>%s</h3><p>%s</p><ul>%s</ul>' % (T('前台什么时候会显示', 'When it shows on the front end'), T('下面四项都成立才显示，少一项这一块就不出现：', 'It shows only when all four are true. If one is missing, this block is hidden:'), ''.join('<li>%s</li>' % x for x in [
        T('大精选列表的「状态」是开。', '"Status" in the Large Feature list is on.'), T('关联的每日挑战活动本身是开启的。', 'The linked Daily Challenge activity is on.'),
        T('该活动在显示时间内。', 'That activity is inside its display time.'), T('该活动步骤 2 的「奖励页列表设置」是开启。', '"Rewards page list settings" in step 2 of that activity is Open.')]))
    b4 += '<table><tr><th style="width:36%%">%s</th><th>%s</th></tr>%s</table>' % (T('想做的事', 'What you want to do'), T('怎么做', 'How'), ''.join('<tr><td>%s</td><td>%s</td></tr>' % x for x in [
        (T('换成另一个每日挑战活动', 'Change to another Daily Challenge activity'), T('按那一笔的「编辑」，改「活动名称」就好，图可以不动。', 'Click "Edit" on the record and change "Event name". The images can stay.')),
        (T('「关联活动」选不了', '"Linked activity" cannot be selected'), T('已经有一笔每日挑战活动了。编辑原本那笔，或先删掉再新增。', 'There is already one Daily Challenge record. Edit that record, or delete it and add a new one.')),
        (T('暂时不显示大精选', 'Hide Large Feature for now'), T('关掉「状态」。只是前台这一块不显示，不影响活动本身，它的活动卡照常出现。', 'Turn off "Status". Only this block is hidden. The activity itself is not affected and its card still shows.'))]))
    out.append(card(4, T('大精选', 'Large Feature'), b4))

    # 5 category
    b5 = '<p><span class="path">%s</span></p><p class="lede">%s</p>' % (P_CAT, T('前台那一排类别就是这份清单。「ALL」固定在第一个，不用设。', 'The row of categories on the front end comes from this list. "ALL" is always first and needs no setup.'))
    b5 += fig(T('活动类别在活动卡上面', 'Activity categories are above the activity cards'), FRONT, 'f_cat', None, '<p>%s</p>' % T('会员点一个类别，下面只显示属于这个类别的活动卡。有传图示的类别，图示会显示在名称前面。', 'When a member clicks a category, only the cards in that category are shown. If a category has an icon, the icon shows before its name.'), front=True)
    b5 += fig(T('类别清单', 'The category list'), P_CAT, 'cat_list', [
        (1, T('四张图示', 'Four icons'), T('日间／夜间 × 未选中／选中。都不是必填。没传的显示「—」。', 'Day / Night × unselected / selected. None is required. "—" means not uploaded.')),
        (2, T('是否开启', 'Whether To Open'), T('开启才出现在前台。全部关掉，前台整排不显示。', 'Only categories that are on show on the front end. If all are off, the whole row is hidden.')),
        (3, T('名称旁的「＋」', '"+" next to the name'), T('设各语言的翻译。前台照会员的语言显示。', 'Set the translation for each language. The front end shows the member\'s language.')),
        (4, T('删除', 'Delete'), T('开启中的是灰的、不能删。先关掉「是否开启」才能删。', 'It is grey for a category that is on. Turn off "Whether To Open" first, then delete.'))],
        '<p>%s</p>' % T('<b>排序</b>：数字大的在前，前台同一个顺序。', '<b>Sort</b>: a higher number appears first. The front end uses the same order.'))
    b5 += fig(T('传图示', 'Upload icons'), P_CAT + T(' › 编辑', ' › Edit'), 'cat_dlg', [
        (1, T('日间图示（未选中）', 'Day icon (unselected)'), T('日间模式、没点选这个类别时显示。', 'Shown in day mode when this category is not selected.')),
        (2, T('日间图示（选中）', 'Day icon (selected)'), T('日间模式、点选这个类别时显示。', 'Shown in day mode when this category is selected.')),
        (3, T('夜间图示（未选中）', 'Night icon (unselected)'), T('夜间模式、没点选这个类别时显示。', 'Shown in night mode when this category is not selected.')),
        (4, T('夜间图示（选中）', 'Night icon (selected)'), T('夜间模式、点选这个类别时显示。', 'Shown in night mode when this category is selected.')),
        (5, T('尺寸与格式', 'Size and formats'), T('尺寸 48×48。图片格式：png、bmp、jpg、gif、webp；大小建议 2MB 内。', 'Dimensions: 48×48. Formats: png, bmp, jpg, gif, webp. Recommended size: up to 2 MB.'))],
        '<p>%s</p><div class="tip">%s</div>' % (T('按<b>「选择文件」</b>上传，传好的图会显示在按钮下面。四张都不是必填。传完按「确定」。', 'Click <b>"Choose file"</b> to upload. The uploaded icon shows under the button. None of the four is required. Then click "Submit".'), T('<b>传哪张才显示哪张。</b>哪个状态没上传图示，前台该状态就只显示名称。例如只传了「日间图示（选中）」，前台只有在日间、点选这个类别时才有图示。四张不会互相代用。', '<b>Only the icon you upload is shown.</b> For any state without an uploaded icon, members see only the category name. For example, if you only upload "Day icon (selected)", the icon shows only in day mode when this category is selected. The four icons do not replace each other.')))
    b5 += '<h3>%s</h3><p>%s</p>' % (T('活动要出现在哪个类别', 'Which category an activity shows under'), T('在活动自己的设定页选「活动类别」（有些页叫「活动类型」），可以选多个。没选的活动只出现在「ALL」。（见 2.1 步骤 1 的图）', 'On the activity\'s own settings page, select "Activity category" (on some pages it is called "type of activity"). You can select more than one. An activity with no category only shows under "ALL". (See the picture in 2.1, step 1.)'))
    out.append(card(5, T('活动类别', 'Activity category'), b5))

    # 6 tags
    b6 = '<p><span class="path">%s</span></p><p class="lede">%s</p>' % (P_TAG, T('这里管有哪些标签可以选。哪个活动挂哪个标签，在奖励页列表设（3.2）。', 'This page manages which tags are available. Which tag an activity uses is set in Rewards page list (3.2).'))
    b6 += fig(T('标签清单', 'The tag list'), P_TAG, 'tag_list', [
        (1, T('新增标签', 'Add tag'), T('开弹窗填名称。', 'Opens a dialog to enter the name.')),
        (2, T('名称旁的「＋」', '"+" next to the name'), T('设各语言的翻译。', 'Set the translation for each language.')),
        (3, T('使用中', 'In use'), T('有几个活动正在用这个标签。', 'How many activities are using this tag.')),
        (4, T('编辑、删除', 'Edit, Delete'), T('改名后，用到它的活动会一起改。', 'When a tag is renamed, the activities using it are updated too.'))])
    b6 += fig(T('新增标签', 'Add tag'), P_TAG + T(' › 新增标签', ' › Add tag'), 'tag_new', [(1, T('标签名称', 'Tag name'), T('最多 20 字，不能和已有的重复（不分大小写）。填完按「确定」。', 'Maximum 20 characters. It cannot be the same as an existing tag (not case-sensitive). Then click "Confirm".'))])
    b6 += fig(T('设翻译', 'Set translations'), P_TAG + T(' › 标签名称旁的「＋」', ' › "+" next to the tag name'), 'tag_i18n', [
        (1, T('各语言', 'Each language'), T('填上要显示的文字。没填的语言，前台就显示标签名称。', 'Enter the text to show. If a language is left empty, the front end shows the tag name.')),
        (2, T('确定', 'Confirm'), T('按下保存。', 'Click to save.'))])
    b6 += '<div class="tip">%s</div>' % T('<b>删除要小心：</b>确认后就删。正在用它的活动，标签会变成「无」，前台角标跟着消失。删之前先看「使用中」有几个活动。', '<b>Be careful when deleting:</b> The tag is deleted after you confirm. Activities using it change to "None", and the tag disappears from their cards on the front end. Check the "In use" number before you delete.')
    out.append(card(6, T('标签清单', 'Tag list'), b6))

    # 7 sizes
    out.append(card(7, T('图片尺寸', 'Image sizes'), '<table><tr><th style="width:30%%">%s</th><th style="width:22%%">PC</th><th style="width:22%%">H5</th><th>%s</th></tr>%s</table><p>%s</p>' % (
        T('图片', 'Image'), T('在哪传', 'Where to upload'), ''.join([
            '<tr><td>%s</td><td>1368×560</td><td>1100×600</td><td>%s</td></tr>' % (T('奖励列表图（活动卡）', 'Rewards list image (activity card)'), T('各活动设定页、素材弹窗', 'Activity settings pages, material dialog')),
            '<tr><td>%s</td><td>2400×640</td><td>1100×672</td><td>%s</td></tr>' % (T('大精选图', 'Large feature image'), T('大精选页签', 'Large Feature tab')),
            '<tr><td>%s</td><td colspan="2">%s</td><td>%s</td></tr>' % (T('小精选', 'Small feature'), T('用该活动的首页浮窗图，照原本的尺寸', 'Uses the activity\'s homepage floating image, same size as before'), T('各活动设定页', 'Activity settings pages')),
            '<tr><td>%s</td><td colspan="2">48×48</td><td>%s</td></tr>' % (T('类别图示', 'Category icon'), T('活动类别管理', 'Activity Category Management'))]),
        T('可以传的格式和档案大小上限，照各上传区旁边的提示。', 'For the file formats and size limit, follow the hint next to each upload area.'))))

    # 8 FAQ
    faq = [
        (T('活动卡没出现在前台', 'The activity card does not show on the front end'), T('活动状态有没有开；现在是不是在显示时间内；奖励列表图有没有传；活动配置（新）的「奖励页列表设置」有没有开。', 'Is the activity status on? Is it inside the display time? Is the Rewards list image uploaded? For Activity Configuration V2, is "Rewards page list settings" Open?')),
        (T('活动不在奖励页列表里', 'The activity is not in Rewards page list'), T('专项活动、活动配置（新）的活动要状态开启才会列出来。', 'Special Activity and Activity Configuration V2 activities are listed only when their status is on.')),
        (T('活动只出现在 ALL，类别里找不到', 'The activity only shows under ALL, not under a category'), T('活动设定页没选活动类别；或那个类别的「是否开启」是关的。', 'No activity category is selected on the activity settings page, or "Whether To Open" of that category is off.')),
        (T('小精选开关是灰的', 'The Small feature switch is grey'), T('该活动还没传首页浮窗图。', 'The activity has no homepage floating image yet.')),
        (T('小精选开不了第 5 个', 'Cannot turn on a 5th Small feature'), T('最多 4 个，先关一个。', 'The maximum is 4. Turn one off first.')),
        (T('小精选前台只有 2、3 格', 'The front end shows only 2 or 3 Small features'), T('正常。开了小精选，但活动卡本身不会显示的（例如不在显示时间内、活动关了），小精选也不会出现。有几个显示几个。', 'This is normal. If an activity card does not show (for example it is outside its display time, or the activity is off), its Small feature does not show either. Only the ones that can show are shown.')),
        (T('大精选新增了，前台没出现', 'Large Feature was added but does not show'), T('列表「状态」有没有开；关联活动有没有开、在不在显示时间内、「奖励页列表设置」有没有开。', 'Is "Status" on in the list? Is the linked activity on, inside its display time, and is its "Rewards page list settings" Open?')),
        (T('改了排序，首页的顺序也变了', 'The homepage order changed after I changed the order'), T('充值活动、消费活动、盈利活动、每日首充活动的「排序」同时管首页，这是原本就有的。', 'For Recharge Activity, Consumption Activity, Rebate and Daily Recharge Activity, "Sort" also controls the homepage. This is how it worked before.')),
        (T('卡片没有礼物钮', 'The card has no gift button'), T('礼物钮是系统算的，会员有奖可领才出现。下面这些目前算不出，固定是蓝色箭头：充值活动、每日首充活动、每日存款活动、新用户首充活动、周卡活动、Okbet排行榜、大奖池活动、vip返水加码活动、每日特别返水、自动派发的消费活动和盈利活动、没设「待领取提示关联」的素材。', 'The gift button is worked out by the system and shows only when the member has a reward to claim. For the activities below, the system cannot work it out yet, so they always show the blue arrow: Recharge Activity, Daily Recharge Activity, Daily Deposit Activity, Newbie First Deposit Activity, Weekly Card Event, Okbet Leaderboard, Jackpot Activity, VIP Cashback Boost Promotion, Daily Special, Consumption Activity and Rebate with automatic distribution, and materials with no "Pending Claim Link".')),
        (T('每日首充活动新建后，前台没有马上出现', 'A new Daily Recharge Activity does not show at once'), T('每日首充活动新建后，最长要等 1 天才出现在前台。它的「显示时间」没有作用。', 'A new Daily Recharge Activity can take up to 1 day to show on the front end. Its "Show time" has no effect.')),
        (T('标签不见了', 'A tag is gone'), T('标签可能被删了。回标签清单确认，再到奖励页列表重新挂。', 'The tag may have been deleted. Check the tag list, then set the tag again in Rewards page list.'))]
    out.append(card(8, T('常见问题', 'Common problems'), '<table><tr><th style="width:36%%">%s</th><th>%s</th></tr>%s</table>' % (T('遇到的情况', 'Problem'), T('先检查', 'Check this first'), ''.join('<tr><td>%s</td><td>%s</td></tr>' % x for x in faq))))
    return '\n'.join(out)

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>奖励中心改版 · 后台配置教学手册 / Rewards Center Revamp · Backend Configuration Guide</title>
<style>''' + CSS + '''</style>
</head>
<body>
<div class="wrap">
<div class="langbar"><button id="b-cn" onclick="setLang('cn')">中文</button><button id="b-en" onclick="setLang('en')">English</button></div>
<div class="lang-cn">
''' + build('cn') + '''
</div>
<div class="lang-en">
''' + build('en') + '''
</div>
</div>
<script>
function setLang(l){document.body.classList.toggle('en',l==='en');document.getElementById('b-cn').classList.toggle('on',l!=='en');document.getElementById('b-en').classList.toggle('on',l==='en');document.documentElement.lang=l==='en'?'en':'zh-CN';try{localStorage.setItem('manualLang',l)}catch(e){}}
var q=(location.search.match(/lang=(en|cn)/)||[])[1];var s=null;try{s=localStorage.getItem('manualLang')}catch(e){}
setLang(q||s||'cn');
</script>
</body>
</html>
'''
open(M + 'Feature_Config_Guide.html', 'w').write(html)
import re
used = set(re.findall(r'img/([a-z0-9_]+)\.png', html))
print(len(html), 'bytes; images used', len(used), 'unused', sorted(set(W) - used), 'missing', sorted(used - set(W)))
