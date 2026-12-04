# -*- coding: utf-8 -*-
# 这支脚本做的事：把「文字内容＋加好框的截图」组成 Word 档（.docx）。
# Word 档其实是一个压缩包，里面最重要的是 word/document.xml（内文）和 word/media/（图片）。
# 做法：拿上周 WOWGames 报告当骨架（字体、页面设定都沿用），只换掉内文和图片。
# 用法：python3 build_report.py 20261203
import os, re, sys, shutil, zipfile
from xml.sax.saxutils import escape
from PIL import Image

DATE = sys.argv[1] if len(sys.argv) > 1 else '20261203'
BASE = '/private/tmp/claude-501/s/276223593716/scratchpad'
SKEL = f'{BASE}/prev_wow'          # 上周报告解开后的资料夹（骨架）
SHOTS = f'{BASE}/shots'            # 加好框的截图
OUTDIR = f'{BASE}/out'
os.makedirs(OUTDIR, exist_ok=True)

FULL = 5731510                     # 页面可用宽度（Word 的单位 EMU，约 15.9 公分）
# 前台图不占满整页宽，各自指定宽度；没列的（后台图）一律满宽
WIDTH = {
    'fe_rewards': 1750000, 'fe_pm': 3200000, 'fe_playground': 3400000, 'fe_blindbox': 3500000,
    'fe_deposit': 3900000, 'fe_security': 3000000, 'fe_topbar': 5700000, 'fe_sports': 1700000,
    'fe_passcode': 2300000, 'fe_logingift': 1250000, 'menu_v2': 3700000,
}

# ───────────────────────── 内容 ─────────────────────────
# 每一行是一个段落：
#   ('h', 标题)            ◆ 需求标题
#   ('p', 文字)            一句摘要
#   ('lbl', 'BE：')        BE／FE 小标
#   ('1', 文字)            第一层条列（1. 2. 3.）
#   ('2', 文字)            第二层条列（(1) (2)）
#   ('img', 路径, 图名)     黄底路径＋下面一张图
#   ('red', 文字)          红字备注

ALERT = [
    ('h', '新增告警群組,當充提數據斷流時發送群組通知'),
    ('p', '新增 Telegram 告警机器人，监控充值与提款的数据；数据突然下跌时自动推送告警到群组，方便运营第一时间发现出入款渠道是否异常或维护。'),
    ('lbl', 'BE：'),
    ('1', '1. 监控范围：充值与提款的数据变化。'),
    ('1', '2. 告警条件：数据相比前 5 分钟下跌超过 70% 时，推送告警消息到 Telegram 群组。'),
    ('1', '3. 统计方式：依渠道分开统计与告警。'),
    ('2', '例：Maya、GCash 各自与自己 5 分钟前的数据比较，避免单一渠道维护时没有被发现。'),
    ('red', '备注：本功能仅在生产环境启用。'),
]

INVITE = [
    ('h', '代理邀请码列表 · 新增按日统计'),
    ('p', '新增邀请码的「点击次数」统计：用户每次打开邀请链接或扫二维码都会记录；后台「数据报表」新增「邀请码统计报表」，可查看每个邀请码每天的会员类型、点击次数与注册人数。'),
    ('lbl', 'BE：'),
    ('1', '1. 「数据报表」新增「邀请码统计报表」：'),
    ('2', '(1) 可依代理账号、邀请码与统计时间查询。'),
    ('2', '(2) 列表栏位：邀请码、所属代理、统计时间、会员类型、点击次数、每日注册人数、创建时间。'),
    ('2', '(3) 数据为每个邀请码每天一行。'),
    ('1', '2. 点击次数：用户每打开一次邀请链接，或扫一次二维码进入落地页，计 1 次，按天累加到该邀请码。'),
    ('1', '3. 空数据：'),
    ('2', '(1) 某天点击次数与注册人数都为 0 时，不产生该天的数据，列表不显示。'),
    ('2', '(2) 只要有一项不为 0 就正常显示，为 0 的栏位显示 0。'),
    ('img', 'Backend: 数据报表>邀请码统计报表', 'invite_report'),
    ('1', '4. 代理邀请码列表：可筛选该代理底下不同的邀请码；「复制连接」与「二维码」依各邀请码对应。'),
    ('img', 'Backend: 用户管理>代理>更多>邀请码>代理邀请码列表', 'invite_list'),
    ('lbl', 'FE：'),
    ('1', '1. 用户打开带邀请码的链接（含扫二维码）进入落地页时，记录一次点击；PC 与 H5 相同。'),
]

REWARDS = [
    ('h', 'OKBet_獎勵中心改版'),
    ('p', 'Rewards 页改版，重排为顶栏、大精选、小精选、活动类别、活动卡五个区块；后台在既有页面新增对应的配置。'),
    ('lbl', 'FE：'),
    ('1', '1. 顶栏：与首页个人栏相同（见「顶部视觉统一」），分已登录／未登录两版；原页面的 My points、My voucher、任务中心入口移除。'),
    ('img', 'Frontend: Rewards', 'fe_rewards'),
    ('1', '2. 大精选：显示后台「大精选」页签配置的 banner 图，以及关联的每日挑战活动的关卡卡片；点击 banner 进入该活动的活动详情页。'),
    ('2', '(1) 关卡卡片可左右滑动，一张卡一个关卡；卡片内容、奖励与每日重置照每日挑战活动既有。'),
    ('2', '(2) 已登录：有可领取的奖励时，第一张为 Claim All 卡；其后为尚未领取的关卡（Lv 由小到大），已领取的关卡排最后。'),
    ('2', '(3) 未登录：依后台配置的最高 VIP 等级显示，进度从 0 开始，关卡依 Lv 由大到小排列。'),
    ('1', '3. 小精选：一排最多 4 格，显示后台开启「小精选」的活动，图使用该活动的首页浮窗图；有可领取的奖励时，格子右上角显示红点。'),
    ('2', '(1) 依奖励页排序排列，数字越大越前面；不足 4 个时整排置中，一个都没有时整排不显示。'),
    ('2', '(2) 点击后进入该活动的活动详情页。'),
    ('2', '(3) 小精选同样要符合活动卡的显示条件，不在显示期的活动不显示。'),
    ('1', '4. 活动类别：ALL 加上后台开启的类别，点击后筛选下方的活动卡；页面往下滚动时固定在顶部；类别全部关闭时整排不显示，列表显示全部活动；活动没有勾选类别时只出现在 ALL。'),
    ('1', '5. 活动卡：整张使用后台上传的奖励列表图，叠加标签与按钮；有可领取的奖励时显示礼物按钮。'),
    ('2', '(1) 排序：依后台「奖励页排序」，数字越大越前面；已登录时，有可领取奖励的活动卡排在最前。'),
    ('2', '(2) 显示条件：活动状态开启、已上传奖励列表图，且在显示时间内才显示；未设显示时间时看活动时间，两者都未设则一直显示。'),
    ('2', '(3) 标签显示在活动卡左上角，一个活动最多 1 个；点击活动卡进入该活动既有的活动详情页，领取在详情页进行。'),
    ('2', '(4) 礼物按钮目前适用：手动领取的负盈利活动与消费活动、游戏挑战赛、每日挑战活动、预约活动，以及设有「每日特别返水」或「每日返水加码」关联的素材；其余活动显示箭头按钮。'),
    ('2', '(5) 没有任何活动时显示「No promotions」。'),
    ('2', '(6) 本期活动卡不显示倒数。'),
    ('1', '6. 角标与红点：'),
    ('2', '(1) 底部 Rewards 的数字为有礼物按钮的活动卡张数，同一个活动只算 1 次，不再计入任务中心。'),
    ('2', '(2) 有可领取的奖励时，侧边栏 Rewards 图标右上角显示红点（没有数字）。'),
    ('2', '(3) 未登录时不显示数字与红点。'),
    ('1', '7. PC 版逻辑与 H5 相同，样式依设计稿；PC 不做新的顶栏，沿用站内既有的顶部导航；PC 没有底部导航，数字显示在顶部导航的 Rewards 上；活动卡为两栏。'),
    ('2', '(1) 原 PC 奖励页的个人卡（头像、My points、My voucher、VIP Perks）、Hot Events 与快捷入口（Points Mall、Task center、Daily Rebate 1.5%、Sign-In Rewards、Invite Your Friends）移除。'),
    ('lbl', 'BE：'),
    ('1', '1. 奖励页列表（原「活动图素材管理>优惠活动」）：列出全部来源的活动，分为「PC版活动素材」「H5版活动素材」两个页签。'),
    ('2', '(1) 来源：活动图素材（不分开关都列出）、专项活动与活动配置（新）（只列出状态开启的活动）。'),
    ('2', '(2) 可在列表集中管理奖励页排序、标签与小精选开关；排序与各活动设定页连动。充值活动、消费活动、盈利活动、每日首充活动的排序同时用于首页，在此修改后首页的顺序也会跟着变。'),
    ('2', '(3) 活动图素材可在列表直接开关状态；其他来源的状态只显示文字，需点击「前往设定」到该活动的设定页修改；只有活动图素材可以在列表删除。新增「来源」筛选。'),
    ('img', 'Backend: 活动配置>活动图素材管理>奖励页列表Tab>PC版活动素材', 'reward_list_pc'),
    ('2', '(4) 小精选最多开启 4 个；未上传首页浮窗图的活动无法开启小精选，没有首页浮窗设置的活动（列表显示「-」）不能设为小精选；PC、H5 两个页签共用同一个开关。'),
    ('img', 'Backend: 活动配置>活动图素材管理>奖励页列表Tab>H5版活动素材', 'reward_list_h5'),
    ('2', '(5) H5 素材的奖励列表图分为两张：「新版本」（1100×600，新版奖励页使用）与「APP旧版本」（旧版 App 使用，必填）。'),
    ('1', '2. 大精选：新增「大精选」页签，每笔设定 PC／H5 大精选图、关联活动、活动名称与排序；目前只开放每日挑战活动，且只能配置一笔。'),
    ('2', '(1) PC 大精选图（建议尺寸 2400×640）与 H5 大精选图（建议尺寸 1100×672）皆必填。'),
    ('2', '(2) 新增后状态预设关闭，需在列表开启；大精选的开关与关联活动都开启、活动在显示期内且「奖励页列表设置」开启，前台才显示。'),
    ('img', 'Backend: 活动配置>活动图素材管理>大精选Tab', 'featured_big'),
    ('1', '3. 活动类别管理：'),
    ('2', '(1) 类别新增图示（日间／夜间、未选中／选中，共 4 张，建议尺寸 48×48）；有上传的状态前台才显示图示，未上传则只显示名称。'),
    ('2', '(2) 新增「标签」页签，管理活动卡可使用的标签，上线时预设 30 个；标签名称最多 20 字、不可重复（不分大小写）；删除标签后，使用该标签的活动改为没有标签。'),
    ('2', '(3) 开启中的类别不能删除，需先关闭「是否开启」。'),
    ('img', 'Backend: 活动配置>活动类别管理', 'act_category'),
    ('1', '4. 各活动设定页：'),
    ('2', '(1) 专项活动：列表图统一改名为「奖励列表图」（大奖池活动、vip返水加码活动、每日特别返水原本没有，为新增）；原本没有活动类型的页面（游戏挑战赛、Okbet排行榜、大奖池活动、vip返水加码活动、每日特别返水）新增「活动类别」；每日存款活动、Okbet排行榜新增「首页浮窗设置」。'),
    ('2', '(2) 活动配置（新）：「活动列表设置」改名为「奖励页列表设置」，活动状态与「奖励页列表设置」都开启的活动才进入奖励页，「奖励页列表设置」关闭时小精选、大精选也不显示；新增「活动类别」。'),
    ('2', '(3) 消费活动、游戏挑战赛、预约活动、每日挑战活动的 H5 奖励列表图，同样分为「新版本」与「APP旧版本」两张（游戏挑战赛的栏位名为「移动端（新版本）」「移动端（APP旧版本）」）；「APP旧版本」在预约活动、每日挑战活动为必填，在消费活动、游戏挑战赛为非必填。'),
    ('2', '(4) 奖励列表图建议尺寸：PC 1368×560、H5 1100×600；未上传奖励列表图的活动不进入奖励页。'),
    ('1', '5. 既有限制（不变）：每日返水加码本身不产生活动卡，需另建素材并设定「待领取提示关联」；每日首充活动的「显示时间」不生效，新建的活动最长需等 1 天才出现在前台。'),
    ('red', '备注：奖励中心于 12/3 上 UAT 环境，12/14 上生产；其中大精选、红点、「APP旧版本」上传图晚一周，于 12/10 上 UAT 环境。'),
]

POINTS = [
    ('h', 'OKBet_積分商城改版'),
    ('p', '积分商城首页改为「入口＋重点」的版型，新增商品页与 Playground；购买、任务、记录等既有逻辑沿用。'),
    ('lbl', 'FE：'),
    ('1', '1. 首页重排，由上到下为：顶栏、快捷入口（VIP Perks／Points History／My voucher）、Task List、Playground、Flash sale、Recommended。'),
    ('img', 'Frontend: Points Mall、Points Mall>商品页', 'fe_pm'),
    ('2', '(1) Recommended 显示后台「是否推荐」为「是」且状态开启的商品，依后台排序（数字越大越前面），售完的排最后。'),
    ('2', '(2) 任务、My voucher、VIP 由积分商城进入，内容沿用既有；原「积分历史」与「兑换记录」两页合并为 Points History 一页两个页签。'),
    ('2', '(3) 底部 Points Mall 图标显示数字，为任务中心可领取的奖励数（含奖励找回可找回的笔数）；Task List 区块右上角同时显示红点；未登录不显示。'),
    ('2', '(4) 未登录可浏览积分商城页；点击快捷入口、More、Playground、任务卡片会前往登录页；商品可开启购买弹窗，点击购买时才前往登录页。'),
    ('2', '(5) Task List 区块：显示 Task List 页「All」页签的前 3 项任务（任务组会展开成各子任务的卡片），可左右滑动；点击「More」进入 Task List 页；一项任务都没有时整块不显示。'),
    ('2', '(6) Flash sale：只调整版面（卡片缩小并横向滑动、倒数移到卡片右上、标题旁显示目前第几张／共几张），显示哪些商品、售完与购买照既有；一个商品都没有时整块不显示。'),
    ('2', '(7) Recommended 没有商品时，标题与「More」照常显示，只是不显示商品。'),
    ('2', '(8) 原积分商城页的跑马灯、「积分将于 xx 过期」提示、Ichiban Draw 横幅、盲盒弹窗入口，以及「推荐／我能购买／价格」三个排序按钮移除。'),
    ('1', '2. 新增商品页：由 Recommended 的「More」进入，须登录；页签为 ALL、I Can Buy 与各商品类别（依后台类别排序）。'),
    ('2', '(1) ALL：一个类别一个区块，商品横向滑动；点击类别的「More」切换到该类别页签。'),
    ('2', '(2) 页签右侧的「Price」按钮可切换价格由低到高／由高到低；未点击时依后台排序，售完的排最后。'),
    ('1', '3. 新增 Playground：地图形式的入口页，可进入 MysteryBox（盲盒）与 OKIchiban Draw（一番赏）；地图上另有两座「Coming Soon」岛，不可点击。'),
    ('2', '(1) 一番赏、盲盒商品只从 Playground 进入，不出现在 Flash sale、Recommended 与商品页。'),
    ('2', '(2) 后台没有配置该类型的商品、或没有任何一笔状态开启，即视为关闭：盲盒、一番赏都关闭时，Playground 入口不显示；只关闭其中一种时，该岛反灰、不可点击。'),
    ('2', '(3) 积分商城页的 Playground 卡片：点击横幅上的盲盒岛、一番赏岛，直接进入该游戏的列表页；点击「Play」或其他位置进入 Playground 地图。'),
    ('2', '(4) 一番赏、盲盒列表页改为地图风格：一番赏固定 6 个摊位、盲盒固定 4 个摊位，取后台状态开启且「排序」数字最大的前 6 笔（盲盒前 4 笔）依序对应（第 1 笔对应价值最高的摊位，依此类推）；摊位的图与名称固定，不显示后台的商品图片与商品名称。'),
    ('2', '(5) 后台开启的商品不足 6 笔（盲盒不足 4 笔）时，没有对应商品的摊位显示「售出」标签、不可点击。'),
    ('2', '(6) 点击摊位后进入的游戏页照既有，不调整。'),
    ('img', 'Frontend: Points Mall>Playground、Playground>MysteryBox', 'fe_playground'),
    ('1', '4. PC 版不另开商品页，商品区在积分商城页最下方，页签为 ALL、Recommend、I Can Buy 与各商品类别；PC 没有底部导航，左侧菜单 Points Mall 图标右上角显示红点（不带数字）。'),
    ('2', '(1) PC 的 ALL 为全部商品排在一起（不含一番赏、盲盒）；没有独立的 Recommend 区块，改为商品区的 Recommend 页签；Flash sale 不显示第几张／共几张，也没有「More」；其余规则与 H5 相同。'),
    ('lbl', 'BE：'),
    ('1', '1. 商品管理：'),
    ('2', '(1) 新增/编辑商品新增「是否推荐」（否／是），预设为「是」；上线时既有的一般商品带「是」，限时抢购、一番赏、盲盒商品带「否」。'),
    ('2', '(2) 列表新增「推荐」栏位与「是否推荐」筛选。'),
    ('2', '(3) 限时抢购与推荐只能二选一：「是否限时抢购」选「是」时，「是否推荐」自动变为「否」且不可选，旁边显示「限时抢购商品不进 Recommend」；「是否限时抢购」改回「否」后才能再选推荐；商品类型为一番赏、盲盒时，「是否推荐」固定为「否」。'),
    ('2', '(4) 商品状态开启时也可以修改排序。'),
    ('2', '(5) 一番赏、盲盒商品照既有方式配置（一套一笔）；一番赏至少配置 6 笔、盲盒至少 4 笔；商品图片、商品名称仍须照既有填写（旧版 App 仍在使用）。'),
    ('img', 'Backend: 积分商城>商品管理', 'product_list'),
    ('1', '2. 商品类别管理：排序统一为数字越大越前面，列表依同一方向显示（商品管理相同）。'),
    ('img', 'Backend: 积分商城>商品类别管理', 'category_list'),
    ('red', '备注：本需求于 12/14 上生产，UAT 环境先跑一周。'),
]

TRACK = [
    ('h', 'OKBet_積分商城新增埋點'),
    ('p', '配合积分商城改版，新增 9 个埋点，追踪用户在积分商城各入口与页面的使用情况；H5 与 PC 使用同一批事件。'),
    ('lbl', 'FE：'),
    ('1', '1. 新增埋点的位置：'),
    ('2', '(1) 积分商城页的快捷入口：VIP Perks、Points History、My voucher。'),
    ('2', '(2) 积分商城页的 Playground 入口。'),
    ('2', '(3) Playground 页：进入页面、点击 Mystery Box 或 OKIchiban Draw。'),
    ('2', '(4) OKIchiban Draw 页、MysteryBox 页：进入页面。'),
    ('2', '(5) Points History 页：页签 Points Details、Redemption。'),
    ('1', '2. 线上既有的埋点全部保留；只有原「积分记录」「兑换记录」两个埋点合并为一个新事件（以页签名称区分）。'),
    ('1', '3. 已登录与未登录的点击都会上报；进入页面每次上报一次（从其他页返回、重新整理、用网址直接打开也算一次）。'),
    ('1', '4. 点击后进入新页面时，会有点击事件与新页面的进页事件各一笔，属正常，不算重复。'),
    ('1', '5. 从快捷入口进入 Points History 时预设停在 Points Details，不会上报页签点击；积分记录与旧数据比较时，需把 Points History 快捷入口的点击数与 Points Details 页签的点击数相加。'),
    ('red', '备注：本需求于 12/14 上生产，UAT 环境先跑一周。'),
]

BLINDBOX = [
    ('h', '盲盒2.0优化'),
    ('p', '盲盒奖品数量由 9 个扩充到最多 15 个，新增 10 连抽与积分折扣；前台改为单抽／10 连抽两个按钮，并新增 All Prizes 页签。'),
    ('lbl', 'BE：'),
    ('1', '1. 盲盒奖品配置：'),
    ('2', '(1) 预设 9 个奖品，点击「+ 新增奖品」可增加到最多 15 个，达到 15 个后按钮置灰；奖品 1～9 不可删除，奖品 10 之后可删除，删除后后面的奖品编号自动前移。'),
    ('2', '(2) 所有奖品的中奖概率合计须等于 100% 才能保存；奖品名称、商品图片、中奖概率为必填。'),
    ('2', '(3) 商品类型为盲盒时，不再配置「单个会员限购数」（栏位置灰）。'),
    ('img', 'Backend: 积分商城>商品管理>新增/编辑商品（商品类型：盲盒）', 'blindbox_top'),
    ('1', '2. 积分折扣比例：折扣可选择套用在「单抽」或「10连抽」其中一种。'),
    ('2', '(1) 套用折扣的抽法：实际扣费＝原价×（1－折扣%），不是整数时向上取整；前台该按钮右上角显示「SAVE X%」。'),
    ('2', '(2) 另一种抽法照原价扣费；10 连抽的原价为购买价格×10。'),
    ('2', '(3) 折扣填写 1～99 的整数；填 0 或不填表示不打折，前台不显示「SAVE」角标。'),
    ('2', '例：购买价格 10 积分，10 连抽折扣 10%，则 10 连抽扣 90 积分、单抽扣 10 积分。'),
    ('img', 'Backend: 积分商城>商品管理>新增/编辑商品（商品类型：盲盒）>奖品与折扣', 'blindbox_cfg'),
    ('1', '3. 盲盒抽奖记录：'),
    ('2', '(1) 「抽奖价格」显示抽奖方式与实际扣费，例：单抽（100积分）、10连抽（900积分）；依抽奖当时的价格与折扣记录，之后修改价格或折扣不影响已有的记录。'),
    ('2', '(2) 一次 10 连抽为一笔记录；「盲盒奖品」逐行列出奖品，相同的奖品合并并显示数量（例：*2）。'),
    ('img', 'Backend: 积分商城>商品兑换记录>盲盒抽奖记录Tab', 'blindbox_record'),
    ('1', '4. 商品兑换记录：同一次 10 连抽的相同奖品合并为 1 行，「购买数量」为合并后的数量，「购买价格」为单件折扣价（实际扣费÷抽数），「总价」为单件折扣价×购买数量；话费、流量、Pisoluck 不合并，抽中几个就产生几行。同一次抽奖产生的多行共用一个主订单号，以 -A、-B、-C… 后缀区分。'),
    ('lbl', 'FE：'),
    ('1', '1. 抽奖主页（Lucky Star）：'),
    ('img', 'Frontend: Points Mall>Playground>MysteryBox', 'fe_blindbox'),
    ('2', '(1) 「DRAW」改为「DRAW x1」「DRAW x10」两个按钮，价格显示在按钮内。'),
    ('2', '(2) 积分不足时提示「Not enough points」，不扣积分。'),
    ('2', '(3) 10 连抽为 10 次独立抽奖，不设保底；只播放一次跑马灯，结果在同一个弹窗显示。'),
    ('2', '(4) 10 连抽的结果依中奖概率由低到高排列，相同的奖品合并显示数量（例：*2），中奖概率最低的奖品标示「BEST」；概率相同时依后台奖品序号由小到大。'),
    ('2', '(5) 中奖弹窗依奖品类型显示领取指引：实物为「Please “Contact CS”」；话费、流量、Pisoluck 为「Please go to “Exchange Record”」；优惠券、Free Spins 等其他虚拟奖品为「Please go to “My voucher”」；现金、积分不显示指引。'),
    ('2', '(6) 从点击抽奖到中奖弹窗关闭之前，两个抽奖按钮与顶部页签都不可点击。'),
    ('1', '2. 跑马灯：'),
    ('2', '(1) 跑马灯每次约 4 秒；奖品超过 9 个时，跑马灯过程中格子会替换显示其他奖品，中奖的奖品固定停在中间大格。'),
    ('2', '(2) 奖品正好 9 个时不替换，停在中奖奖品所在的格子。'),
    ('2', '(3) 10 连抽时，跑马灯停在 10 个结果中中奖概率最低的奖品（即弹窗标示 BEST 的奖品）。'),
    ('1', '3. 新增「All Prizes」页签：列出全部奖品的图片与名称，依中奖概率由低到高排列，不显示概率。'),
    ('1', '4. 兑换记录（Exchange record）：10 连抽的相同奖品合并为 1 笔并显示数量（例：x2）；每笔显示的积分为单件折扣价（实际扣费÷抽数）。'),
]

TOPBAR = [
    ('h', '顶部视觉统一'),
    ('p', 'Rewards、Points Mall、Tourney 三个页面的顶部改为与首页相同的样式，并移除 Invite；H5、App、PC 皆适用。'),
    ('lbl', 'FE：'),
    ('1', '1. 以下页面的顶部改为与首页相同的样式：'),
    ('2', '(1) Rewards'),
    ('2', '(2) Points Mall'),
    ('2', '(3) Tourney'),
    ('1', '2. 原本顶部的「Invite」移除。'),
    ('img', 'Frontend: Rewards、Points Mall、Tourney', 'fe_topbar'),
]

SECURITY = [
    ('h', 'Account Security 新增安全等级提示'),
    ('p', '账户安全页新增满分 100 分的安全评分，分为低、中、高三个等级，并引导用户完成尚未设置的项目；H5、App、PC 皆适用。'),
    ('lbl', 'FE：'),
    ('1', '1. 评分规则：共 4 个计分项，每完成一项得 25 分。'),
    ('2', '(1) Password：已设置登录密码。'),
    ('2', '(2) Fund Password：已设置资金密码。'),
    ('2', '(3) Mobile Number：已绑定手机号并通过短信验证。'),
    ('2', '(4) Authorization Login：绑定 Google、Facebook、Telegram 任一个即算完成，绑定多个不再加分。'),
    ('2', '(5) Password Toggle Settings 不计分。'),
    ('1', '2. 等级：'),
    ('2', '(1) LOW（红色）：0～49 分，标题为「Your account is at risk」。'),
    ('2', '(2) MEDIUM（黄色）：50～75 分，标题为「Almost there」。'),
    ('2', '(3) HIGH（绿色）：100 分，标题为「Your account is well protected」。'),
    ('1', '3. 页面显示：'),
    ('2', '(1) 评分卡：显示分数、等级与标题；副标题提示还差几项，例：Complete 1 more item to reach High；LOW 等级时前面加上「+X pts to reach Medium.」；满分时显示「All security items are completed.」。'),
    ('2', '(2) 分段进度条：共 4 段，对应 4 个计分项。'),
    ('2', '(3) 下一步引导条：显示第一个未完成的项目（顺序为 Password、Fund Password、Mobile Number、Authorization Login），点击「Go」进入该项的设置流程；满分时不显示。'),
    ('2', '(4) 设置列表：已完成的项目显示绿色对勾，Password、Fund Password、Mobile Number 的按钮为「Change」，Authorization Login 显示已绑定账号的图标与箭头；未完成的项目显示空心圆、「+25」与蓝色按钮（Password、Fund Password 为「Set Up」，Mobile Number、Authorization Login 为「Bind」）；Password Toggle Settings 只显示箭头。'),
    ('1', '4. Authorization Login 页：列出 Google、Facebook、Telegram；未绑定显示「Link」，已绑定显示「Linked」。'),
    ('img', 'Frontend: My>Account Security', 'fe_security'),
]

PASSCODE = [
    ('h', 'OKBet_Passcode 弹窗新增引导文案'),
    ('p', '任务中心的 Passcode 弹窗新增引导文案，告知用户取得 Passcode 的渠道；文案与链接由后台配置；PC、H5、App 皆适用。'),
    ('lbl', 'BE：'),
    ('1', '1. 任务条件为「Brand Daily Passcode」时，新增两个栏位：'),
    ('2', '(1) 链接文案：最多 20 字。'),
    ('2', '(2) 跳转链接：填写链接，无其他限制。'),
    ('2', '(3) 两栏皆非必填，但须同时填写或同时留空。'),
    ('img', 'Backend: 活动配置>任务中心管理>新增/编辑任务', 'passcode_be'),
    ('lbl', 'FE：'),
    ('1', '1. Passcode 输入框下方新增「Follow us on {链接文案} to get code」。'),
    ('2', '(1) 英文为固定文案，只有 {链接文案} 显示后台配置的文字，点击后以新窗口开启后台配置的跳转链接。'),
    ('2', '(2) 后台未配置时不显示。'),
    ('img', 'Frontend: Task Center>Passcode弹窗', 'fe_passcode'),
    ('red', '备注：上图为需求单的示意图，非测试环境实际画面。'),
]

LOGINGIFT = [
    ('h', 'OKBet登录有礼活动'),
    ('p', '新增「登录有礼活动」：活动开启期间，指定代理线的用户通过 App 登录即自动获得奖励，并在 App 首页弹出奖励弹窗。'),
    ('lbl', 'BE：'),
    ('1', '1. 专项活动新增「登录有礼活动」，参考「注册送礼活动」，含活动列表与活动报表。'),
    ('img', 'Backend: 专项活动>登录有礼活动>活动列表Tab', 'lg_list'),
    ('1', '2. 新增/编辑活动：'),
    ('2', '(1) 可设定活动名称、活动状态、奖励类型、指定代理线、同 IP 每天可领取次数。'),
    ('2', '(2) 奖励类型为单选：礼金、积分、免费旋转、免费投注、优惠券、大奖池抽奖券，依所选类型填写对应的栏位（礼金：金额与流水倍数；积分：数量；免费旋转、免费投注：配置与数量；优惠券：配置；大奖池抽奖券：数量）；免费旋转、免费投注、优惠券的下拉只显示已开启的配置。'),
    ('2', '(3) 指定代理线可填写多个代理号，用逗号分隔；留空表示全部代理线都可参与。'),
    ('2', '(4) 同 IP 每天可领取次数按 UTC+8 统计；留空或填 0 表示不限。'),
    ('2', '(5) 活动开启即生效、关闭即结束；编辑不需审核，保存后即时生效。'),
    ('2', '(6) 已选用的奖励配置被停用或变更时，系统不会自动处理，由运营人工管控；活动开启期间请避免下架该奖励配置。'),
    ('img', 'Backend: 专项活动>登录有礼活动>活动列表Tab>新增活动', 'lg_cfg'),
    ('1', '3. 发奖规则：'),
    ('2', '(1) 不区分新老用户或是否首次登录；同一用户在同一活动只获得一次奖励。'),
    ('2', '(2) 活动编辑后，即使奖励类型或内容有变化，已获得奖励的用户也不重复发奖、不再弹窗；尚未获奖的用户依修改后的配置发放。'),
    ('2', '(3) 奖励发放失败或结果异常时，不显示奖励弹窗，核实后由人工补发。'),
    ('1', '4. 活动报表：只显示发放成功的记录，可依活动名称、会员账号、奖励类型与发放时间查询并导出。'),
    ('img', 'Backend: 专项活动>登录有礼活动>活动报表Tab', 'lg_report'),
    ('lbl', 'FE：'),
    ('1', '1. 符合条件的用户通过 App 登录时，奖励自动发放到对应的账户，不需手动领取；PC、H5 登录不触发。'),
    ('2', '(1) 非指定代理线、活动关闭或不符合同 IP 次数与既有风控条件时，不发奖、不显示弹窗。'),
    ('1', '2. 发放成功后，在 App 首页显示奖励弹窗：'),
    ('img', 'Frontend: App首页>登录有礼弹窗', 'fe_logingift'),
    ('2', '(1) 标题为「App Login Rewards」，下方显示实际到账的奖励内容（金额、数量或优惠券名称）。'),
    ('2', '(2) 按钮为「I Got It」，点击按钮或关闭图标后关闭弹窗，不会重复发奖。'),
    ('2', '(3) 同一用户在同一活动只弹出一次。'),
    ('red', '备注：上图为原型示意图，实际以 App 画面为准。'),
]

EKYC = [
    ('h', 'eKYC新厂商阿里云接入'),
    ('p', 'eKYC 接入新厂商「阿里云」。为兼容新旧版本的 App，KYC 供应商分为 V1 与 V2 两个设定，V2 可选择阿里云。'),
    ('lbl', 'BE：'),
    ('1', '1. KYC配置的「EKYC相关参数」新增「KYC供应商选择V2（新版APP与H5）」：'),
    ('2', '(1) 选项在原有厂商之外，新增「阿里云」。'),
    ('2', '(2) 新版 App 与 H5 依 V2 的设定。'),
    ('img', 'Backend: 系统管理>系统参数管理>KYC配置Tab', 'ekyc_be'),
    ('lbl', 'FE：'),
    ('1', '1. V2 选择阿里云时，H5 与新版 App 的 eKYC 验证改由阿里云提供。'),
]

SPORTS = [
    ('h', '体育首页重要赛事卡调整'),
    ('p', '体育首页重要联赛的赛事卡片底图调整：PBA 改用独立底图，不再与 NBA 赛事套用相同的底图；JAPAN B LEAGUE 的底图同步调整；PC、H5、App 皆适用。'),
    ('lbl', 'FE：'),
    ('1', '1. 以下联赛的赛事卡片底图调整，不分日间／夜间都套用同一张：'),
    ('2', '(1) JAPAN B LEAGUE'),
    ('2', '(2) PBA'),
    ('img', 'Frontend: Sports>Featured>TOP MATCHES', 'fe_sports'),
]

NDRP = [
    ('h', '后台新增NDRP审核'),
    ('p', 'NDRP 命中后不再直接冻结账号，改为先进入后台「NDRP审核」由人员审核：通过则加入 NDRP白名单，拒绝则加入 NDRP名单配置并变更账号状态。'),
    ('lbl', 'BE：'),
    ('1', '1. 通用规则：'),
    ('2', '(1) 于 eKYC 提交时与每次登录时检查：先做名单比对（全名与生日和 NDRP名单配置相同即命中）；名单比对没有命中，才查询 NDRP API，API 回传命中即命中。'),
    ('2', '(2) 命中后只产生一笔待审核记录；账号状态不变、不加标签、不踢下线，待审核期间会员可正常使用平台。'),
    ('2', '(3) 以下情况不产生审核记录：会员已在 NDRP白名单、账号已是 ndrp冻结 或 NDRP提款、该会员已有未审核的记录。'),
    ('1', '2. 入口：「用户管理」新增「NDRP审核」，右侧数字为未审核笔数（待审核＋处理中）；顶部提示列新增「NDRP审核：N」。页面有 4 个页签：NDRP审核、NDRP审核历史、NDRP类别配置、NDRP审核统计。'),
    ('1', '3. NDRP审核（待审核列表）：'),
    ('2', '(1) 可依会员名与审核状态（待审核／处理中）查询，依提交时间由旧到新排列。'),
    ('2', '(2) 须先点击「锁定」才能审核；锁定后显示「加入白名单」（通过）、「加入黑名单」（拒绝）与「解锁」，只有锁定人可以审核或解锁；锁定不会因登出而自动解除。'),
    ('2', '(3) 审核弹窗：「NDRP 类别」必选、备注选填（最多 200 字）；拒绝时须另外选择账号状态（ndrp冻结／NDRP提款，预设 ndrp冻结）。'),
    ('2', '(4) 列表显示在线状态（在线时可「踢下线」）、账号、会员信息、命中信息、余额／存提款、提交时间、账号状态、锁定状态与操作人。'),
    ('img', 'Backend: 用户管理>NDRP审核>NDRP审核Tab', 'ndrp_list'),
    ('1', '4. 审核结果：'),
    ('2', '(1) 通过：会员写入 NDRP白名单，之后再命中不进入审核；账号状态不变。'),
    ('2', '(2) 拒绝：写入 NDRP名单配置，账号状态改为审核人员选择的状态，并写入会员状态变更记录（备注「NDRP审核拒绝」）；不踢下线。'),
    ('2', '(3) 账号状态改为 ndrp冻结 时，自动加上「KYC配置>NDRP名单自动冻结用户标签」所配置的标签（后台手动改为 ndrp冻结 时相同）；选择 NDRP提款 不加标签；该配置未设定标签时不加标签。'),
    ('2', '(4) 账号由 ndrp冻结 改为其他状态时，标签不会自动移除，需人工于编辑用户取消勾选；仍为 ndrp冻结 时即使取消勾选，保存后也会自动加回。'),
    ('2', '(5) NDRP白名单、NDRP名单配置两页的功能不变，审核写入的资料可照常修改、删除；会员移出白名单后再命中，会重新进入审核；删除 NDRP名单配置的记录不会变更任何会员状态；被拒绝的会员若改回正常、但仍在 NDRP名单配置中，下次登录命中会再产生审核。'),
    ('1', '5. NDRP审核历史：显示审核结果、审核后账号状态、NDRP 类别、备注、操作日期与操作人，依操作日期由新到旧排列；可导出（导出目前查询条件下的全部结果），不可修改或删除。审核结果旁可点击查看 NDRP白名单／NDRP名单配置；审核后账号状态与类别为审核当时的记录，之后修改不影响。'),
    ('img', 'Backend: 用户管理>NDRP审核>NDRP审核历史Tab', 'ndrp_history'),
    ('1', '6. NDRP类别配置：'),
    ('2', '(1) 预设类别：GEL Holder、Self Exclusion、Family Exclusion、AFP、PNP、Government Official。'),
    ('2', '(2) 可新增、编辑、停用／启用，不提供删除；名称不可重复（不分大小写，含已停用的类别）；审核弹窗的下拉依「排序」值由小到大。'),
    ('2', '(3) 停用的类别不出现在审核弹窗的下拉；不可停用最后一个启用中的类别。'),
    ('img', 'Backend: 用户管理>NDRP审核>NDRP类别配置Tab', 'ndrp_cat'),
    ('1', '7. NDRP审核统计：'),
    ('2', '(1) 依操作日期区间查询，预设为当月 1 日～今日；点击「重置」后为不限日期。'),
    ('2', '(2) 显示提交总人数、已审核人数、通过（已加白）、拒绝（已加黑）、通过比例、待审核、处理中（已锁定）、NDRP 白名单记录数、NDRP 黑名单记录数。'),
    ('2', '(3) 下方另有按 NDRP 类别、按操作人员、每日汇总与操作日志的统计，可导出操作日志。'),
    ('img', 'Backend: 用户管理>NDRP审核>NDRP审核统计Tab', 'ndrp_stat'),
    ('1', '8. 权限：「权限管理」的「用户管理」底下新增「NDRP审核」，含 13 项子权限，既有角色预设不勾选。'),
    ('2', '(1) 待审核笔数、待审核列表、锁定、解锁、审核通过、审核拒绝。'),
    ('2', '(2) 审核历史列表、导出历史、统计。'),
    ('2', '(3) NDRP审核类别管理：查看、新增、修改、启用/停用。'),
    ('2', '(4) 勾选任一项子权限即显示「NDRP审核」菜单；只勾按钮权限（如锁定）、未勾对应的列表权限（如待审核列表）时，看不到该页签，按钮权限也不生效。'),
    ('img', 'Backend: 系统管理>权限管理>编辑>用户管理>NDRP审核', 'ndrp_perm'),
    ('1', '9. 锁定、解锁、通过、拒绝，以及类别的新增、编辑、停用／启用，都会写入「日志管理>操作日志」。'),
    ('red', '备注：会员状态「NDRP提款」的定义、前台提示与操作限制，以及编辑用户的「NDRP提款」状态选项，为另一张需求（OKF-2890），排在 20261210 版本。'),
]

DEPOSIT_BE_COMMON = [
    ('1', '1. 银行字典表：'),
    ('2', '(1) 新增「充值银行分类」页签：可新增、编辑分类，状态为正常／停用，不提供删除。停用的分类不出现在银行分类下拉，已设定该分类的银行显示「分类名称（已停用）」；分类改回正常后恢复；已设定为停用分类的银行再次保存时，须改选可用的分类。'),
    ('img', 'Backend: 充值配置（新）>银行字典表>充值银行分类Tab', 'bank_cat'),
    ('2', '(2) 「充值」页签：「银行名称」改为「三方银行名称」；新增「银行分类」栏位，可把不同三方名称的银行归到同一个分类，每一笔由运营自行设定（既有资料上线后也由运营设定）；原「种类」改为「支付类型」（只读）。'),
    ('2', '(3) 「充值」页签新增「新增」：选择支付类型后，一次汇入该类型底下尚未在字典表的银行。'),
    ('2', '(4) 「充值」页签新增「删除」：银行已被「充值展示配置」或「充值展示配置（新）」的子渠道绑定时不可删除，需先到该页删除对应的子渠道（新页签也可改为更换商户）。'),
    ('img', 'Backend: 充值配置（新）>银行字典表>充值Tab', 'bank_dict'),
    ('1', '2. 在线商户配置（新）：'),
    ('2', '(1) 充值商户的列表与新增/编辑弹窗新增「充值方式」（非必填），标示商户归属的充值方式：GCash／Maya／GrabPay／Bank／QRPH／Transfer／Counter。既有商户于上线时由开发带入，无法判断的留空，需运营补填。'),
    ('img', 'Backend: 充值配置（新）>在线商户配置（新）>充值商户Tab', 'merchant_list'),
    ('2', '(2) 新增/编辑弹窗的「渠道类型」改名为「充值类型」。'),
    ('img', 'Backend: 充值配置（新）>在线商户配置（新）>充值商户Tab>新增/编辑', 'merchant_add'),
]

WOW_FIX = [   # WOWGames 看不到新页签、前台不读这些栏位，说法要对应调整
    ('银行已被「充值展示配置」或「充值展示配置（新）」的子渠道绑定时不可删除，需先到该页删除对应的子渠道（新页签也可改为更换商户）。', '银行已被「充值展示配置」的子渠道绑定时不可删除，需先到该页删除对应的子渠道。'),
    ('可把不同三方名称的银行归到同一个分类，每一笔由运营自行设定（既有资料上线后也由运营设定）；', '可把不同三方名称的银行归到同一个分类；'),
    ('既有商户于上线时由开发带入，无法判断的留空，需运营补填。', '既有商户于上线时由开发带入，无法判断的留空。'),
]


def wow_common():
    out = []
    for it in DEPOSIT_BE_COMMON:
        it = list(it)
        for a, b in WOW_FIX:
            it[1] = it[1].replace(a, b)
        out.append(tuple(it))
    return out


DEPOSIT_OK = [
    ('h', 'ok_bet充值改版'),
    ('p', '前台充值入口改为依「充值方式」展示（GCash／Maya／GrabPay／Bank／QRPH／Transfer／Counter／兑换码），会员先选充值方式、再选子渠道（或直接进入下一步），不再以商户作为入口；后台新增对应的配置页签与栏位。'),
    ('lbl', 'BE：'),
] + DEPOSIT_BE_COMMON + [
    ('1', '3. 充值展示配置（新）：「在线支付展示配置（新）」新增的页签，由运营自行建立入口与子渠道；旧页签的资料不转入，旧页签保留不动。'),
    ('2', '(1) 入口：一笔入口对应前台一个充值方式的按钮，设定充值方式、显示名、入口图示（日间／夜间，必填，建议尺寸 232×76）、分页归属、排序与前台是否显示；同一个充值方式可建立多笔入口。分页归属预设不勾选，「前台是否显示」预设为「是」。充值方式于新增时选择，编辑时不可修改。'),
    ('img', 'Backend: 充值配置（新）>在线支付展示配置（新）>充值展示配置（新）Tab>新增/编辑（入口）', 'disp_edit_top'),
    ('2', '(2) 子渠道：Bank、Transfer 须选择「银行分类＋商户」，其余充值方式只选择商户；每个子渠道可设定图示（必填）、状态（正常／维护／停用，预设正常）、分页归属（预设不勾选）与排序；银行分类下拉只列出银行字典表「充值」页签中已有银行使用的分类；同一个商户可重复绑定；至少要有一笔子渠道才能保存。'),
    ('img', 'Backend: 充值配置（新）>在线支付展示配置（新）>充值展示配置（新）Tab>新增/编辑（子渠道）', 'disp_edit'),
    ('2', '(3) 充值方式选「兑换码」时不需设定子渠道，会员点击入口后显示兑换功能。'),
    ('2', '(4) 商户下拉只列出充值方式、国家、币种与入口相同，且状态正常的商户（Bank、Transfer 另须有银行属于所选的银行分类）；未填「充值方式」的商户不会出现。'),
    ('2', '(5) 若直接在本页签配置新商户，须先到银行字典表用「新增」汇入该支付类型的银行，并设定银行分类。'),
    ('2', '(6) 前台是否显示：选「否」时，不论子渠道与商户的状态，前台都不显示该入口。'),
    ('2', '(7) 子渠道前台展示（预设「否」）：会员只看得到一个子渠道时，选「是」仍须点选该子渠道；选「否」则点击入口后直接使用该子渠道。看得到几个，以该会员实际可见的为准（依子渠道状态、商户状态、支付层级、VIP 等级等过滤后）。'),
    ('2', '(8) 保存时子渠道全部为停用：跳出提醒，确认后「前台是否显示」自动改为「否」；之后把子渠道改回正常或维护，不会自动改回「是」，需人工开启。'),
    ('2', '(9) 子渠道数／商户数：只统计正常或维护中的子渠道与商户，点击数字可查看明细；商户数为不重复的商户数；没有可计入的子渠道时显示 0／0，前台该入口不显示。'),
    ('2', '(10) 列表上方提示尚未绑定任何子渠道的正常商户（须已填「充值方式」，未填的商户不会被提示）。'),
    ('2', '(11) 子渠道的商户出现以下情况时，商户名称后显示对应的标签：已删除、方式不符（商户的充值方式、国家或币种与入口不同）、已不支援（商户已不支援该银行、银行被改到其他分类，或分类被停用）、已停用，前台不显示该子渠道；维护中（含预约维护时段）则前台显示维护、不可点击；同时符合多种情况时只显示一个标签。'),
    ('2', '(12) 删除商户：商户已绑定本页签的子渠道时会跳出提醒，确认删除后子渠道保留并标示「已删除」，前台不显示该子渠道；商户是旧页签「充值展示配置」的显示商户时不可删除（照现行）。'),
    ('2', '(13) 银行字典表中已被子渠道绑定的银行，调整或清空银行分类时会跳出提醒；调整后，已绑定的子渠道前台不再展示。'),
    ('2', '(14) 删除入口时，底下的子渠道设定一并删除，前台即不显示。'),
    ('2', '(15) 分页归属：入口与子渠道各自勾选；子渠道要显示在某个分页，入口也必须勾选该分页；入口未勾选任何分页时，各分页都不显示。'),
    ('img', 'Backend: 充值配置（新）>在线支付展示配置（新）>充值展示配置（新）Tab', 'disp_list'),
    ('1', '4. 充值展示配置（旧页签）：子渠道标示「商户已不支援」时，新增红色垃圾桶图示，可删除该子渠道。'),
    ('lbl', 'FE：'),
    ('1', '1. Payment Methods：依后台「充值展示配置（新）」的入口显示，一笔入口一个按钮，依排序排列。'),
    ('img', 'Frontend: Deposit', 'fe_deposit'),
    ('2', '(1) 入口底下的子渠道全部不可见时，入口不显示；没有正常、只有维护中的子渠道时，入口显示维护、不可点击。'),
    ('2', '(2) 分页底下没有任何入口时，该分页不显示。'),
    ('2', '(3) Bonus 标签：Payment Bank 显示对应商户的 %；Payment Methods 显示其底下 Payment Bank 中最高的 %。'),
    ('2', '(4) 会员没有任何一个入口可显示时，点击充值会被阻挡，提示沿用现行。'),
    ('1', '2. Payment Bank：会员可见的子渠道有 2 个以上时显示，一个子渠道一个按钮，点选后进入该商户的充值流程；维护中的子渠道显示维护、不可点击。'),
    ('2', '(1) 只有 1 个子渠道时，依后台「子渠道前台展示」决定是否显示。'),
    ('2', '(2) H5 的 Payment Bank 区块一次展开全部选项，不在区块内滑动；PC 维持不变。'),
    ('2', '(3) 后台「子渠道前台展示」选「否」、且该子渠道会跳转至其他页面时，点击 Payment Methods 的入口即直接跳转。'),
    ('1', '3. 预选：进入充值页时，预选第一个分页、第一个入口与第一个子渠道（没有子渠道则不预选）；PayCools-BankTrans 不做预选。'),
    ('red', '备注：'),
    ('redli', '1. 后端推上生产与生产测试环境；前端仅推至生产测试环境供运营测试，确认没问题后再推上生产；APP 不随周更，待运营测试确认没问题后单独出一包送审。'),
    ('redli', '2. 新版前端与新版 APP 上线前，前台仍读取旧的「充值展示配置」页签；上线后未更新的旧版 APP 也继续读取旧页签，旧页签仍需维护。'),
    ('redli', '3. 运营测试前，须先在生产后台完成「充值展示配置（新）」全部入口与子渠道的设定，并补齐商户的「充值方式」与银行字典表各笔的「银行分类」。'),
]

DEPOSIT_WOW = [
    ('h', 'ok_bet充值改版'),
    ('p', '配合充值改版，后台「银行字典表」与「在线商户配置（新）」新增栏位与功能；WOWGames 前台充值页维持现状。'),
    ('lbl', 'BE：'),
] + wow_common() + [
    ('1', '3. 充值展示配置：子渠道标示「商户已不支援」时，新增红色垃圾桶图示，可删除该子渠道。'),
    ('red', '备注：「充值展示配置（新）」页签与前台新版充值页仅 OKBet 使用；WOWGames 不显示该页签，前台充值页不变，仍读取「充值展示配置」页签；「充值方式」「银行分类」不影响 WOWGames 前台。'),
]

V2V1 = [
    ('h', 'okbet_充值配置V2自動配套至V1'),
    ('p', '充值与提款的配置改为只在「充值配置（新）」设定，设定完成后由系统自动套用到旧版配置，旧版不再人工设置。'),
    ('lbl', 'BE：'),
    ('1', '1. 一级菜单只保留「充值配置（新）」，旧版「充值配置」菜单隐藏。'),
    ('1', '2. 在「充值配置（新）」底下各配置页（含充值与提款）完成设定后，系统自动套用到旧版对应的配置。'),
    ('1', '3. 原「充值配置」的「支付层级配置」移到「充值配置（新）」的「银行字典表」下方。'),
    ('img', 'Backend: 充值配置（新）', 'menu_v2'),
    ('1', '4. 「在线商户配置（新）>充值商户>新增商户」弹窗的「商户#」栏位隐藏；保存后列表照常显示，编辑时不可修改。'),
    ('img', 'Backend: 充值配置（新）>在线商户配置（新）>充值商户Tab>新增商户', 'merchant_add_plain'),
    ('red', '备注：本需求与「ok_bet充值改版」同步上线；截图为测试环境，生产环境不会出现「支付层级配置（新）」。'),
]

REPORTS = {
    # OK BET：OKBet 专属的在前，「全部」的在后；两组各自照 JIRA 清单的顺序（优先级高到低、同级新单在前）
    'OK BET': [ALERT, INVITE, TRACK, TOPBAR, SPORTS, PASSCODE, EKYC, LOGINGIFT, BLINDBOX, SECURITY, POINTS, REWARDS,
               NDRP, V2V1, DEPOSIT_OK],
    # WOWGames：只放「全部」的 3 张
    'WOWGames': [NDRP, V2V1, DEPOSIT_WOW],
}

# ───────────────────────── 组 Word 的零件 ─────────────────────────

def run(text, rpr=''):
    return f'<w:r>{"<w:rPr>"+rpr+"</w:rPr>" if rpr else ""}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def para(ppr, inner):
    return f'<w:p><w:pPr>{ppr}</w:pPr>{inner}</w:p>'


CLEAN = os.environ.get('CLEAN') == '1'   # 定稿模式：不用「与下段同页」设定（Word 会显示小黑点），改成在算好的位置直接换页
KL = '' if CLEAN else '<w:keepLines/>'   # 排版阶段：一段话不拆在两页
KEEP = '' if CLEAN else '<w:keepNext/>'   # 「跟下一段同一页」：让路径、图片不会跟上面的文字分家


OVR = {}
BREAKS = set()   # 定稿模式下，哪几段要从新的一页开始
PB = '<w:r><w:br w:type="page"/></w:r>'
PAGE_EACH = True   # 每张需求从新的一页开始


def build_body(title, items, images):
    out = [para('<w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" w:color="31859C"/></w:pBdr><w:spacing w:after="240"/><w:jc w:val="center"/>',
                run(title, '<w:b/><w:bCs/><w:color w:val="31859C"/><w:sz w:val="32"/><w:szCs w:val="32"/>'))]
    n = len(items)
    for i, it in enumerate(items):
        kind = it[0]
        nxt = items[i + 1][0] if i + 1 < n else None
        if CLEAN and i in BREAKS:
            out[-1] = out[-1][:-len('</w:p>')] + PB + '</w:p>'
        if kind == 'h':
            pb = '<w:pageBreakBefore/>' if (PAGE_EACH and i > 0 and not CLEAN) else ''
            out.append(para(KEEP + pb + '<w:spacing w:before="360" w:after="120"/>',
                            run('◆ ' + it[1], '<w:b/><w:bCs/><w:color w:val="1F6B2C"/><w:sz w:val="24"/><w:szCs w:val="24"/>')))
        elif kind == 'p':
            out.append(para(KEEP + KL + '<w:spacing w:after="100"/>', run(it[1])))
        elif kind == 'lbl':
            out.append(para(KEEP + '<w:spacing w:before="120" w:after="100"/>', run(it[1])))
        elif kind == '1':
            # 第一层条列：后面还有内容（子项或图）就黏着下一段
            k = KEEP if nxt in ('2', 'img') else ''
            out.append(para(k + KL + '<w:spacing w:after="100"/><w:ind w:left="330" w:hanging="330"/>', run(it[1])))
        elif kind == '2':
            k = KEEP if nxt == 'img' else ''
            out.append(para(k + KL + '<w:spacing w:after="100"/><w:ind w:left="770" w:hanging="440"/>', run(it[1])))
        elif kind == 'redli':
            out.append(para(KL + '<w:spacing w:after="100"/><w:ind w:left="330" w:hanging="330"/>', run(it[1], '<w:color w:val="FF0000"/>')))
        elif kind == 'red':
            out.append(para((KEEP if nxt == 'redli' else '') + KL + '<w:spacing w:before="60" w:after="100"/>', run(it[1], '<w:color w:val="FF0000"/>')))
        elif kind == 'img':
            label, name = it[1], it[2]
            images.append(name)
            idx = len(images)
            ext = 'jpg' if name.startswith('fe_') else 'png'
            im = Image.open(f'{SHOTS}/{name}.png')
            cx = OVR.get(name, WIDTH.get(name, FULL))   # OVR＝自动排版算出来的个别图宽
            cy = int(cx * im.height / im.width)
            drawing = (
                f'<w:r><w:rPr><w:noProof/></w:rPr><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
                f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
                f'<wp:docPr id="{1000+idx}" name="图片 {idx}"/><wp:cNvGraphicFramePr>'
                f'<a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
                f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
                f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                f'<pic:nvPicPr><pic:cNvPr id="{1000+idx}" name="图片 {idx}"/><pic:cNvPicPr/></pic:nvPicPr>'
                f'<pic:blipFill><a:blip r:embed="rIdImg{idx}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
                f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
                f'</wp:inline></w:drawing></w:r>')
            # 黄底路径和图放在同一个段落（keepLines＝整段不拆页），所以路径一定跟图同一页
            out.append(para(('<w:widowControl/>' if CLEAN else '<w:keepLines/>') + '<w:spacing w:before="60" w:after="160" w:line="240" w:lineRule="auto"/>',
                            run(label, '<w:highlight w:val="yellow"/>') + '<w:r><w:br/></w:r>' + drawing))
    return ''.join(out)


def build(platform, sections):
    name = f'{platform}_Version report_{DATE}'
    work = f'{BASE}/build_{platform.replace(" ", "")}'
    shutil.rmtree(work, ignore_errors=True)
    shutil.copytree(SKEL, work)
    shutil.rmtree(f'{work}/word/media')
    os.makedirs(f'{work}/word/media')

    items = [x for sec in sections for x in sec]
    global OVR
    import json
    key = 'ok' if platform.startswith('OK') else 'wow'
    ovf = f'{BASE}/autofit_{key}.json'
    OVR = json.load(open(ovf)) if os.path.exists(ovf) else {}
    global BREAKS
    bf = f'{BASE}/breaks_{key}.json'
    BREAKS = set(json.load(open(bf))) if os.path.exists(bf) else set()
    json.dump([('◆ ' + x[1]) if x[0] == 'h' else x[1] for x in items], open(f'{OUTDIR}/{key}_items.json', 'w'), ensure_ascii=False)
    json.dump([x[0] for x in items], open(f'{OUTDIR}/{key}_kinds.json', 'w'))
    images = []
    body = build_body(name, items, images)
    json.dump([[n, OVR.get(n, WIDTH.get(n, FULL))] for n in images], open(f'{OUTDIR}/{key}_images.json', 'w'))

    # 内文：保留骨架的开头（一堆格式宣告）和结尾（纸张大小、边界），中间换成新内容
    doc = open(f'{SKEL}/word/document.xml', encoding='utf-8').read()
    head = doc[:doc.find('<w:body>') + len('<w:body>')]
    tail = doc[doc.rfind('<w:sectPr'):]
    open(f'{work}/word/document.xml', 'w', encoding='utf-8').write(head + body + tail)

    # 图片：后台图用 PNG（字清楚），前台图转 JPG（档案小很多）
    rels = open(f'{SKEL}/word/_rels/document.xml.rels', encoding='utf-8').read()
    rels = re.sub(r'<Relationship Id="rIdImg\d+"[^>]*/>', '', rels)
    add = ''
    for i, nm in enumerate(images, 1):
        if nm.startswith('fe_'):
            Image.open(f'{SHOTS}/{nm}.png').convert('RGB').save(f'{work}/word/media/image{i}.jpg', quality=90)
            ext = 'jpg'
        else:
            shutil.copy(f'{SHOTS}/{nm}.png', f'{work}/word/media/image{i}.png')
            ext = 'png'
        add += (f'<Relationship Id="rIdImg{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                f'Target="media/image{i}.{ext}"/>')
    open(f'{work}/word/_rels/document.xml.rels', 'w', encoding='utf-8').write(rels.replace('</Relationships>', add + '</Relationships>'))

    # 告诉 Word 这个档里有 JPG 图
    ct_path = f'{work}/[Content_Types].xml'
    ct = open(ct_path, encoding='utf-8').read()
    if 'Extension="jpg"' not in ct:
        ct = ct.replace('<Default Extension="png"', '<Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="png"')
    open(ct_path, 'w', encoding='utf-8').write(ct)

    # 打包成 .docx（[Content_Types].xml 要排第一个；_rels/.rels 不能漏，漏了 Word 会说档案坏掉）
    out = f'{OUTDIR}/{name}.docx'
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(ct_path, '[Content_Types].xml')
        for root, _, files in os.walk(work):
            for f in files:
                full = os.path.join(root, f)
                arc = os.path.relpath(full, work)
                if arc != '[Content_Types].xml':
                    z.write(full, arc)
    assert '_rels/.rels' in zipfile.ZipFile(out).namelist()
    print(out, f'{os.path.getsize(out)/1e6:.1f}MB', '需求', len(sections), '张、图', len(images), '张')


for plat, secs in REPORTS.items():
    build(plat, secs)
