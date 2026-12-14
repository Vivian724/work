# -*- coding: utf-8 -*-
# 这支脚本做的事：把「文字内容＋加好框的截图」组成 Word 档（.docx）。
# Word 档其实是一个压缩包，里面最重要的是 word/document.xml（内文）和 word/media/（图片）。
# 做法：拿上周 WOWGames 报告当骨架（字体、页面设定都沿用），只换掉内文和图片。
# 用法：python3 build_report.py 20261203
import os, re, sys, shutil, zipfile
from xml.sax.saxutils import escape
from PIL import Image

DATE = sys.argv[1] if len(sys.argv) > 1 else '20261210'
BASE = os.path.dirname(os.path.abspath(__file__))
SKEL = f'{BASE}/prev_wow'          # 上周报告解开后的资料夹（骨架）
SHOTS = f'{BASE}/shots'            # 加好框的截图
OUTDIR = f'{BASE}/out'
os.makedirs(OUTDIR, exist_ok=True)

FULL = 5000000                     # 页面可用宽度（Word 的单位 EMU，约 15.9 公分）
# 前台图不占满整页宽，各自指定宽度；没列的（后台图）一律满宽
WIDTH = {
    'fe_dd_banner': 2500000, 'fe_featured': 2300000, 'fe_station': 2000000, 'fe_station_wow': 2000000, 'fe_evo': 2100000, 'ndrp_review_spec': 2900000, 'fe_ndrp_ok': 2100000, 'fe_ndrp_wow': 2100000,
    'station_detail': 4300000, 'station_edit': 4300000, 'ndrp_check': 4600000, 'user_list': 4800000,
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

DAILY = [
    ('h', 'OKBet_每日存款4.0（P0)'),
    ('p', '每日存款活动第二期的 P0 部分：存款页的活动 banner 改为动态文案；后台新增「次日提醒配置」，可用站内信／短信提醒昨天有存款、今天还没存款的玩家。'),
    ('lbl', 'FE：'),
    ('1', '1. 存款页的活动 banner 由固定文案改为动态文案，固定两行，所有语系都显示英文：'),
    ('2', '(1) 第 1 行「Today\'s {第几笔} Deposit +{百分比}%」，第 2 行「(Up To ₱{上限金额})」。'),
    ('img', 'Frontend: Deposit', 'fe_dd_banner'),
    ('2', '(2) {第几笔}＝今天已用掉的次数＋1，以英文序数显示（1st、2nd、3rd…）；百分比与上限金额和券面是同一组数字，金额为整数时不补 .00。'),
    ('2', '例：第 1 笔配置 20%、上限 2,000 → Today\'s 1st Deposit +20%／(Up To ₱2,000)。'),
    ('2', '(3) 勾券送出一笔存款后，banner 与券面一起换成下一笔，不用重新整理。'),
    ('2', '(4) 文案不能截断，放不下就缩小字体；右边的 View 不能被挤掉。'),
    ('1', '2. banner 不显示的情况：'),
    ('2', '(1) 今天次数用完：隐藏，隔天 00:00 再出现（原本为照常显示）。'),
    ('2', '(2) 不发奖日（今天没有配置奖励）：不显示（原本显示固定文案「Deposit & Claim Your Bonus Now!」）。'),
    ('2', '(3) 活动未开放：不显示。'),
    ('1', '3. 点击 banner 进入活动详情页（不变）。'),
    ('lbl', 'BE：'),
    ('1', '1. 每日存款活动的配置表单新增「次日提醒配置」区块，位于「代理线选择」下方：'),
    ('2', '(1) 发送时间：只选时间（GMT+8），半小时一个单位；活动时间内，每天这个时间发送一次。'),
    ('2', '(2) 次日提醒发送通道：站内信、短信，可以都勾选，预设都不勾；勾了哪个就发哪个，都勾选时两个通道同一个时间各发一则、各发各的内容；都不勾即不发提醒，发送时间与以下栏位置灰不能填（已填的值保留）。'),
    ('2', '(3) 站内信标题、站内信内容、短信内容：勾选对应的通道后为必填；站内信与短信的内容分开配置，不做多语系。'),
    ('2', '(4) 站内信内容、短信内容预设带入以下两行文案（第 1 行后面断行），运营可以修改；清空时输入框的提示字也显示这两行：「Get {BonusRate}% extra on your deposit today, up to PHP {MaxBonus}! Claim now: okbet.com/?urlSuffix=dailydepo T&Cs apply.」'),
    ('img', 'Backend: 专项活动>每日存款活动>编辑>次日提醒配置', 'dd_remind'),
    ('1', '2. 发送对象：每天到发送时间那一刻判断，以下全部符合才发送：'),
    ('2', '(1) 至少勾选一个发送通道、活动开放中，且当天是发奖日。'),
    ('2', '(2) 玩家昨天有入账成功的存款（有没有勾券都算）。'),
    ('2', '(3) 玩家今天还没有入账成功的存款。'),
    ('2', '例：发送时间配置 09:00，玩家昨天有存款。今天 07:30 已存款 → 不发；今天 09:30 才存款 → 09:00 照发；今天 08:58 送出充值、09:00 还没入账 → 照发。'),
    ('2', '(4) 昨天／今天算哪一天，看送出充值的时间（GMT+8）。'),
    ('2', '(5) 都看发送那一刻的状态：活动已结束不再发；活动还没开始、被关闭、当天不是发奖日，那天不发，重新开启后照常发。'),
    ('2', '(6) 同一位玩家、同一个通道，定时发送一天最多一则；没有绑定手机号的玩家不发短信；发送失败不自动重发。'),
    ('1', '3. 内容里的变量：发送时换成数字，依玩家自己的等级、当天的奖励配置计算。'),
    ('2', '(1) {BonusRate}：当天各笔百分比中最大的一个。'),
    ('2', '(2) {MaxBonus}：当天每一笔上限金额的加总。'),
    ('2', '(3) {MaxBonus} 带千分位逗号，整数不补 .00；{BonusRate} 只放数字，% 写在内容里。'),
    ('2', '(4) 内容里有写的变量才会换成数字；都没写就照原样发出。'),
    ('2', '例：当天配置 3 笔 20%／18%／16%、上限 2,000／1,800／1,600 → 玩家收到「Get 20% extra on your deposit today, up to PHP 5,400!」'),
    ('1', '4. 修改发送时间：'),
    ('2', '(1) 今天还没发送、新时间还没到：今天照新时间发送。'),
    ('2', '(2) 今天还没发送、新时间已过：今天不发，明天起发送。'),
    ('2', '(3) 今天已发送：今天不再发，明天起发送；保存成功并提示「今天已发送，新的发送时间明天起生效」。'),
    ('1', '5. 「补发」按钮：手动马上再发送一次。'),
    ('2', '(1) 今天的发送时间过了才可以点击（看已保存的发送时间）；两个通道都没勾选、或今天还没到发送时间时，按钮置灰；过了 00:00 算新的一天，按钮再次置灰。'),
    ('2', '(2) 点击后弹出确认弹窗「将立即发送提醒，今天已收到的玩家会再收到一次。确定补发？」，确定后马上照已保存的通道与内容发送，并提示「补发成功」；取消则不发。'),
    ('2', '(3) 发送对象：条件同第 2 点，改为看点击确定那一刻：今天还没有存款的玩家发送（今天已收过提醒的也会再收到一次）；今天已有入账成功存款的玩家不发。'),
    ('2', '(4) 不限次数；不影响定时发送。'),
    ('1', '6. 保存检查：有勾选通道时，未选发送时间、未填站内信标题、站内信内容或短信内容，会挡下并提示（如「请选择『发送时间』」）。'),
    ('red', '备注：本需求（P0）于 12/14 上生产；每日存款 4.0 的其余项目（参与条件、详情页状态与重置倒计时等，P1）排在 20261217 版本。'),
]

EVO = [
    ('h', 'Evo年终嘉年华活动规则修改'),
    ('p', 'Evo 年终嘉年华活动页的规则文案更新，PC 与 H5 同步调整。'),
    ('lbl', 'FE：'),
    ('1', '1. 活动页的规则说明更换为新版文案（替换规则文字的图片）；活动其余内容不变。'),
    ('img', 'Frontend: Promotion Details', 'fe_evo'),
]

DCMAIL = [
    ('h', '每日挑战赛活动加入奖励发放站内信'),
    ('p', '每日挑战赛的用户领取奖励后，系统发送站内信通知用户；站内信标题与内文皆为固定的英文文案。'),
    ('lbl', 'BE：'),
    ('1', '1. 发送时机：用户「领取」奖励后发送，单次领取、一键领取、补领都适用。'),
    ('1', '2. 一键领取、补领：金额显示领取当下的总额，且只会发送一封站内信。'),
    ('1', '3. 站内信标题：Reward received!'),
    ('1', '4. 站内信内文：Your {ActivityName} reward of {Amount} has been credited! Complete {Turnover} turnover to withdraw.'),
    ('2', '(1) {ActivityName}：后台配置的活动名称，例：X-BOMB X\'MAS CASH BLAST。'),
    ('2', '(2) {Amount}：用户本次领取彩金的总额，例：₱1,100。'),
    ('2', '(3) {Turnover}：用户实际需完成的流水量，例：用户领取 ₱1,100、2 倍流水，显示 ₱2,200。'),
    ('2', '(4) 流水倍数为「空」时，不显示「Complete {Turnover} turnover to withdraw.」这一句。'),
    ('img', 'Backend: 公告管理>消息列表', 'dc_mail'),
]

FEATURED = [
    ('h', 'OKBet_獎勵中心改版(大精選）'),
    ('p', '奖励页顶栏下方新增「大精选」区块，主推每日挑战活动：一张 banner 图加一排可左右滑动的关卡卡片。'),
    ('lbl', 'FE：'),
    ('1', '1. 奖励页顶栏下方新增大精选区：每块为一张 banner 图加一排关卡卡片；banner 为一张纯图、不轮播，点击进入该活动的活动主页，返回时回到奖励页。'),
    ('img', 'Frontend: Rewards', 'fe_featured'),
    ('1', '2. 显示条件：大精选的开关与关联活动的开关都开启、活动在显示期内，且该活动的「奖励页列表设置」开启才显示；没有任何一块时整区不显示。'),
    ('1', '3. 关卡卡片：一张卡一个关卡（Lv.1、Lv.2…），可左右滑动，进入页面时停在最左边第一张；卡片内容、奖励与每日重置照每日挑战活动既有。'),
    ('2', '(1) 按钮共 5 种：Claim、Top-Up（充值任务）、Bet（投注任务）、Claim All、Claimed。'),
    ('2', '(2) 卡片右上显示 VIP 标签（活动主页上没有）。'),
    ('2', '(3) 点击 Claim、Claim All 领取时显示礼物盒开奖动画。'),
    ('1', '4. 已登录：显示会员的实际进度，可领取关卡奖励；VIP 标签为会员的实际等级。'),
    ('2', '(1) 有可领取的奖励时，第一张为 Claim All 卡（未领总额、Claim All 按钮、重置倒数）。'),
    ('2', '(2) 其后为尚未领取的关卡，Lv 由小到大；已领取（Claimed）的关卡排最后。'),
    ('2', '(3) 点击 Claim All：一次领取全部可领的关卡，这些卡变为 Claimed 并排到最后，Claim All 卡消失；全部关卡都领完时只剩 Claimed 卡。'),
    ('2', '(4) 点击卡片或按钮：照每日挑战活动既有。'),
    ('1', '5. 未登录：显示后台配置的最高 VIP 等级的卡片内容（例：VIP10），进度从 0 开始；卡片样式与已登录不同。'),
    ('2', '(1) 关卡依 Lv 由大到小排列；没有 Claim All 卡，也没有 Claimed 卡。'),
    ('2', '(2) 关卡有「挑战任务配置」时，显示「奖励提升」比例最高的一档。'),
    ('2', '(3) 后台勾选「套用至其他等级」时，统一显示 VIP 0 的配置。'),
    ('2', '(4) 点击卡片或按钮：进入详情或要求登录。'),
    ('1', '6. 大精选、小精选、活动卡各自显示，互不影响；关联活动的活动卡在下方照常显示。'),
    ('1', '7. App 与 H5 相同；PC 版规则与 H5 相同，图使用后台上传的 PC 大精选图。'),
    ('lbl', 'BE：'),
    ('1', '1. 提供大精选数据给前台显示；大精选于「大精选」页签配置（PC／H5 大精选图、关联活动、活动名称、排序、状态），目前只开放每日挑战活动，且只能配置一笔。'),
    ('img', 'Backend: 活动配置>活动图素材管理>大精选Tab', 'featured_big'),
    ('red', '备注：大精选于 12/21 上生产。'),
]

PAYLORO = [
    ('h', '第三方支付Payloro CICO 对接'),
    ('p', '对接第三方支付 Payloro 的代收（充值）与代付（提款）。'),
    ('lbl', 'BE：'),
    ('1', '1. 充值：「充值商户」可配置 Payloro 代收的商户，渠道类型为「602 - payloro-代收（充值）」。'),
    ('img', 'Backend: 充值配置（新）>在线商户配置（新）>充值商户Tab', 'payloro_rech'),
    ('1', '2. 提款：「提款商户」可配置 Payloro 代付的商户，渠道类型为「603 - payloro-代付（代付）」。'),
    ('img', 'Backend: 充值配置（新）>在线商户配置（新）>提款商户Tab', 'payloro_wd'),
]

PAGCOR = [
    ('h', '后台新增Pagcor审计报表(OKPlay)'),
    ('p', '后台新增 OKPlay 的 Pagcor 审计报表：「子平台数据>Okplay」新增「首页分类报表」与「会员统计报表」；并移除子平台数据下的 okcard 菜单。'),
    ('lbl', 'BE：'),
    ('1', '1. 首页分类报表：显示「数据报表>三方游戏报表(汇总)」中 OKPlay 的数据，并在数据最前面新增一个栏位，内容固定为「Electronic Bingo Games」。'),
    ('img', 'Backend: 子平台数据>Okplay>首页分类报表Tab', 'okplay_cat'),
    ('1', '2. 会员统计报表：比照 OKBet 的会员统计报表，提供 OKPlay 的版本。'),
    ('img', 'Backend: 子平台数据>Okplay>会员统计报表Tab', 'okplay_member'),
    ('1', '3. 移除「子平台数据」下的 okcard 菜单。'),
]

NDRPCHK = [
    ('h', '後台新增指定會員的NDRP狀態校驗功能'),
    ('p', '后台会员列表新增「NDRP校验」按钮，可针对指定的会员手动向 Pagcor 的 NDRP 接口检查，并把结果回填到该会员的账号状态。'),
    ('lbl', 'BE：'),
    ('1', '1. 位置：「用户管理>会员」列表的操作栏新增「NDRP校验」按钮（英文文案「NDRP Checking」），在「更多...」内。'),
    ('1', '2. 点击后，将该会员的真实姓名发送到 Pagcor 的 NDRP 接口进行检查，并将 NDRP 状态回填到用户的账号状态。'),
    ('img', 'Backend: 用户管理>会员>操作>更多...>NDRP校验', 'ndrp_check'),
]


def ndrpwd(plat):
    ok = plat == 'ok'
    return [
        ('h', '新增会员状态NDRP提款及前台限制'),
        ('p', '新增会员状态「NDRP提款」：玩家可以正常登录，但只能进行提款，让 NDRP 受限的玩家自行领回余额；其余操作会弹出 NDRP提款 提示弹窗。'),
        ('lbl', 'BE：'),
        ('1', '1. 会员状态新增「NDRP提款」：'),
        ('2', '(1) 「编辑用户」的状态选项最后新增「NDRP提款」。'),
        ('img', 'Backend: 用户管理>会员>编辑用户', 'user_edit'),
        ('2', '(2) 会员列表的状态筛选最后新增「NDRP提款」，状态栏显示橘色的「NDRP提款」标签。'),
        ('img', 'Backend: 用户管理>会员', 'user_list'),
        ('2', '(3) 会员状态变更记录的筛选同步新增「NDRP提款」；其他读取会员状态的页面，筛选与显示也同步新增。'),
        ('img', 'Backend: 用户管理>会员状态变更记录', 'status_log'),
        ('1', '2. 状态来源：NDRP 审核「拒绝」时由审核人员在弹窗选择 NDRP提款，或后台在「编辑用户」手动变更。'),
        ('img', 'Backend: 用户管理>NDRP审核>审核弹窗（规格书示意图）', 'ndrp_review_spec'),
        ('1', '3. 变更为 NDRP提款 时：不踢下线、不加 NDRP标签；写入会员状态变更记录（审核拒绝的备注为「NDRP审核拒绝」；手动变更的备注为「新增备注」栏位填写的内容、操作人为当前账号）。后台手动变更不会自动写入黑名单。'),
        ('1', '4. NDRP标签：改为 NDRP提款 时不加标签，会员原本已有的 NDRP标签也不会自动移除；由 ndrp冻结 改为其他状态（如 NDRP提款、正常）时同样不自动移除，需人工于「编辑用户」取消勾选。'),
        ('1', '5. 余额为 0：NDRP提款 玩家余额为 0 且提款成功后，状态维持 NDRP提款，系统不会自动变更，需人工于「编辑用户」调整；部分提款、提款失败退回、后台修改余额，状态也都不变。'),
        ('1', '6. 由 NDRP提款 改为其他状态：'),
        ('2', '(1) 改为「正常」：玩家立即恢复全部功能（在线中也不须重新登录）；若仍在 NDRP名单配置中，下次登录命中会再产生审核。'),
        ('2', '(2) 改为「ndrp冻结」：依 ndrp冻结 既有规则处理，玩家登出后不能再登录。'),
        ('lbl', 'FE：'),
        ('1', '1. NDRP提款 提示弹窗：文案固定显示英文，不随语系切换；标题为「NDRP Restriction Notice」，并说明玩家可以自行到提款页领回余额。'),
        ('img', 'Frontend: NDRP提款 提示弹窗', 'fe_ndrp_ok' if ok else 'fe_ndrp_wow'),
        ('2', '(1) 按钮两个：「Proceed to Withdrawal」关闭弹窗并前往提款页；「Close & Logout」关闭弹窗并登出，回到首页。'),
        ('2', '(2) 没有「✕」，点击遮罩也不关闭，只能点击这两个按钮；弹窗显示中不会重复叠加。'),
        ('2', '(3) 客服说明：' + ('显示「…please contact OKBet Customer Support:」与 Email: csd.support@okbet.com（点击开启系统邮件）。' if ok else
                           '显示「…please contact WOWGAMES Customer Support:」，不显示 Email。')),
        ('1', '2. 登录：NDRP提款 的玩家登录成功、进入首页后，立即弹出提示弹窗，弹窗关闭前无法操作底层页面；登录失败（账号密码错误等）沿用既有提示。'),
        ('1', '3. 操作限制：'),
        ('2', '(1) 允许：进入提款页、选择／新增提款账户、送出提款、查看提款记录，以及登出。'),
        ('2', '(2) 拦截：充值入口与充值申请、三方游戏入口、体育投注、Rewards 入口、积分商城入口，以及其他提款以外的操作（活动／优惠领取、VIP 奖励、兑换码、转账、个人资料修改等）；操作不执行，并弹出提示弹窗。'),
        ('1', '4. 弹出时机：'),
        ('2', '(1) 玩家操作、或页面定时刷新数据（如余额刷新）触发 API 时，即弹出提示弹窗；没有触发 API 的操作（如切换底部页签）本身不弹，到了提款页以外的页面、页面刷新数据时即弹。'),
        ('2', '(2) 玩家停留在提款页时不弹；在提款页点击底部导航的受限入口（如充值、Promos）时，先进入该页面再弹出。'),
        ('2', '(3) 在线时被改为 NDRP提款 不会被踢下线，之后在提款页以外操作或页面刷新数据时才弹出；游戏中未结算的注单依既有规则结算。'),
        ('1', '5. 余额为 0 仍可照常进入提款页，送出提款依既有的提款检核提示。'),
        ('1', '6. App、H5、PC 规则相同。'),
    ]


STATION = [
    ('h', '后台「投注站」新增「前台显示」配置'),
    ('p', '后台投注站新增「前台显示」配置，可控制该投注站是否显示在前台的投注站页面。'),
    ('lbl', 'BE：'),
    ('1', '1. 「新增投注站」新增「前台显示」配置（是／否）。'),
    ('img', 'Backend: 用户管理>投注站>新增投注站', 'station_add'),
    ('1', '2. 「投注站详情」的查看页与编辑页同样新增「前台显示」。'),
    ('img', 'Backend: 用户管理>投注站>投注站详情', 'station_detail'),
    ('img', 'Backend: 用户管理>投注站>投注站详情>编辑', 'station_edit'),
    ('1', '3. 功能上线后，已在线上的投注站预设为「显示」。'),
    ('lbl', 'FE：'),
    ('1', '1. 投注站页面依后台的「前台显示」配置显示：选择「是」的投注站，显示其相关资讯；选择「否」的投注站不显示。'),
    ('img', 'Frontend: Betting Station', 'fe_station'),
]
STATION_WOW = STATION[:-1] + [('img', 'Frontend: Betting Station', 'fe_station_wow')]

REPORTS = {
    # 顺序照她 12/14 给的 JIRA 筛选（priority DESC, created DESC：P0 在前）
    'OK BET': [DAILY, EVO, DCMAIL, NDRPCHK, ndrpwd('ok'), STATION, FEATURED, PAYLORO],   # Pagcor（OKF-835）12/14 被移到 20261217 版本，不放
    # WOWGames：只放「全部」的 3 张，同样照 JIRA 顺序
    'WOWGames': [NDRPCHK, ndrpwd('wow'), STATION_WOW],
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
