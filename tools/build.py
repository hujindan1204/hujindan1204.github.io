
import hashlib

def _v(rel):
    """用文件内容哈希做版本号，改了就自动破缓存。"""
    import os
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel), "rb") as f:
            return hashlib.md5(f.read()).hexdigest()[:8]
    except Exception:
        return "1"

ASSET_V = {"css": _v("assets/css/site.css"), "js": _v("assets/js/site.js")}

# -*- coding: utf-8 -*-
"""生成 v3 多页面站点"""
import io, os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "胡瑾丹"

NAV = [
    ("index.html", "首页", "home"),
    ("about.html", "关于我", "about"),
    ("works.html", "主要项目", "works"),
    ("extras.html", "其他", "extras"),
    ("life.html", "生活", "life"),
    ("matcher.html", "小工具", "tools"),
    ("contact.html", "联系", "contact"),
]

# ---------------- 贴纸 ----------------
SPARKLE = ('<svg class="sticker sticker--spin" style="width:%dpx;height:%dpx;%s" viewBox="0 0 24 24" '
           'aria-hidden="true"><path d="M12 0c.9 6.2 2.9 9.1 12 12-9.1 2.9-11.1 5.8-12 12-.9-6.2-2.9-9.1-12-12C9.1 9.1 11.1 6.2 12 0z" '
           'fill="currentColor" opacity=".9"/></svg>')

def sparkle(size, color, pos):
    return SPARKLE % (size, size, "color:%s;%s" % (color, pos))

def flower(size, color, pos):
    petals = "".join(
        '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (12 + 7 * __import__("math").sin(i * 1.2566),
                                                           12 - 7 * __import__("math").cos(i * 1.2566), color)
        for i in range(5))
    return ('<svg class="sticker" style="width:%dpx;height:%dpx;%s" viewBox="0 0 24 24" aria-hidden="true">'
            '%s<circle cx="12" cy="12" r="3.4" fill="#FBF7F2"/></svg>' % (size, size, pos, petals))

def smiley(size, pos):
    return ('<svg class="sticker" style="width:%dpx;height:%dpx;%s" viewBox="0 0 32 32" aria-hidden="true">'
            '<circle cx="16" cy="16" r="14" fill="none" stroke="#C9828C" stroke-width="1.4"/>'
            '<circle cx="11" cy="13" r="1.6" fill="#C9828C"/><circle cx="21" cy="13" r="1.6" fill="#C9828C"/>'
            '<path d="M10 20c2 2.6 4 3.6 6 3.6 2 0 4-1 6-3.6" fill="none" stroke="#C9828C" stroke-width="1.4" stroke-linecap="round"/>'
            '</svg>' % (size, size, pos))

def arrow(size, pos):
    return ('<svg class="sticker" style="width:%dpx;height:%dpx;%s" viewBox="0 0 90 60" aria-hidden="true">'
            '<path d="M6 46C28 44 48 34 66 16" fill="none" stroke="#C9828C" stroke-width="1.4" stroke-linecap="round"/>'
            '<path d="M52 17l15-3 2 15" fill="none" stroke="#C9828C" stroke-width="1.4" stroke-linecap="round"/></svg>'
            % (size, size * 60 // 90, pos))

def dotcluster(size, pos):
    dots = "".join('<circle cx="%d" cy="%d" r="2.6" fill="#E9C6C2"/>' % (6 + 12 * (i % 3), 6 + 12 * (i // 3)) for i in range(9))
    return ('<svg class="sticker" style="width:%dpx;height:%dpx;%s" viewBox="0 0 36 36" aria-hidden="true">%s</svg>'
            % (size, size, pos, dots))

# ---------------- 页面壳 ----------------
def page(title, active, body, desc=""):
    links = "".join(
        '<a href="%s" class="%s">%s</a>' % (href, "is-on" if key == active else "", label)
        for href, label, key in NAV)
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#FAF2EF">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%%3E%%3Crect width='32' height='32' fill='%%23FAF2EF'/%%3E%%3Ccircle cx='16' cy='16' r='4' fill='%%23D8B097'/%%3E%%3C/svg%%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=JetBrains+Mono:wght@300;400&family=Ma+Shan+Zheng&family=Noto+Sans+SC:wght@300;400;500&family=Noto+Serif+SC:wght@300;400;500&display=swap" onload="this.rel='stylesheet';this.onload=null">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=JetBrains+Mono:wght@300;400&family=Ma+Shan+Zheng&family=Noto+Sans+SC:wght@300;400;500&family=Noto+Serif+SC:wght@300;400;500&display=swap"></noscript>
<link rel="stylesheet" href="assets/css/site.css?v=%(cssv)s">
</head>
<body>

<header class="nav" id="nav">
  <a class="brand" href="index.html"><i aria-hidden="true"></i>%(name)s<span>PORTFOLIO</span></a>
  <button class="nav__toggle" id="navToggle" aria-expanded="false">菜单</button>
  <nav class="nav__links" aria-label="主导航">%(links)s</nav>
</header>

<main>
%(body)s
</main>

%(nextnav)s

<footer class="foot">
  <div class="foot__dots dots" aria-hidden="true"></div>
  <div class="wrap">
    <div class="foot__end">
      <span class="foot__sign">Jindan</span>
      <span>武汉纺织大学 · 数字媒体艺术</span>
      <a href="contact.html">微信 / 邮箱 / 电话 →</a>
    </div>
  </div>
</footer>

<script src="assets/js/site.js?v=%(jsv)s"></script>
</body>
</html>
""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], title=title, desc=desc or "胡瑾丹的作品集", name=SITE, links=links, body=body, nextnav="<!--NEXTNAV-->")

# ---------------- 组件 ----------------
def fig(src, ratio="4/5", contain=False, cap="", cls=""):
    return ('<figure class="duo__fig %s %s rv" style="--ratio:%s">'
            '<div class="ph"><img src="%s" alt="%s" loading="lazy"></div>'
            '%s</figure>') % (cls, "is-contain" if contain else "", ratio, src, cap,
                              ("<figcaption>%s</figcaption>" % cap) if cap else "")

def duo(title_html, paras, fightml, flip=False):
    ps = "".join("<p>%s</p>" % p for p in paras)
    return ('<div class="duo %s"><div class="duo__text rv"><h2>%s</h2>%s</div>%s</div>'
            % ("duo--flip" if flip else "", title_html, ps, fightml))

def mosaic(items):
    cells = []
    for src, span, ratio, contain, cap in items:
        cells.append('<figure class="%s rv" style="--span:%d;--ratio:%s">'
                     '<div class="ph"><img src="%s" alt="%s" loading="lazy"></div>'
                     '<figcaption>%s</figcaption></figure>'
                     % ("is-contain" if contain else "", span, ratio, src, cap, cap))
    return '<div class="mosaic">%s</div>' % "".join(cells)

def nums(items):
    cells = []
    for v, unit, k, c in items:
        u = ('<small>%s</small>' % unit) if unit else ""
        cells.append('<div class="rv"><b><span class="num" data-target="%s">%s</span>%s</b>'
                     '<span>%s</span><em>%s</em></div>' % (v, v, u, k, c))
    return '<div class="nums">%s</div>' % "".join(cells)

def rows(items):
    return '<ul class="rows">%s</ul>' % "".join(
        "<li><span>%s</span><i></i><b>%s</b></li>" % (k, v) for k, v in items)

def bleed(src, cap, contain=False):
    return ('<figure class="bleed%s"><div class="bleed__img mask"><img src="%s" alt="%s"></div>'
            '<figcaption>%s</figcaption></figure>') % (" bleed--contain" if contain else "", src, cap, cap)

# ---------------- 首页 ----------------
MAIN = [
    ("01", "生日主题咖啡厅", "BIRTHDAY CAFE", "2025—26",
     "两年、同一个人、同一天，没有复用上一届。",
     ["活动策划", "物料", "低消"], "work-birthday.html", "assets/img/birthday/record-2-chip.jpg"),
    ("02", "宠物殡葬用户体验网站", "LAST JOURNEY", "2 人",
     "先让人知道下一步做什么，再谈告别。",
     ["品牌", "体验", "信息架构"], "work-journey.html", "assets/img/journey/shop-chip.jpg"),
    ("03", "智能药盒", "SMART PILLBOX", "课程",
     "先确认漏服的后果，再决定做给谁。",
     ["用户研究", "原型", "范围取舍"], "work-medicine.html", "assets/img/medicine/box-chip.jpg"),
    ("04", "校招生活动", "CAMPUS", "2025—26",
     "从入班宣讲改到展位一对一，再改到带学生看展。",
     ["校园营销", "现场", "沟通"], "work-campus.html", "assets/img/campus/class-chip.jpg"),
]

MORE = [
    ("01", "社会调研", "RESEARCH", "2025.07—09",
     "68 份问卷（49 份有效）、5 位骑手访谈、3 个站点。",
     "work-research.html", "assets/img/research/field-1-sm.jpg"),
    ("02", "AI 宣传短片", "AI FILM", "2 分钟",
     "两分钟，脚本和剪辑自己做，画面用 AIGC 工具生成。",
     "small-ai.html", "assets/img/ai-film-poster-sm.jpg"),
    ("03", "2D 游戏", "LEAPFATE", "Unity · 横版解谜",
     "Unity 横版解谜，课程项目；关卡节奏和美术都参与。",
     "play-2d.html", "assets/img/game-poster-sm.jpg"),
    ("04", "黄清直贡", "BOARD GAME", "清代朝贡",
     "清代朝贡题材：三方阵营、身份反转、护送贡品入京。",
     "small-board.html", "assets/img/board/board-1-sm.jpg"),
    ("05", "粉丝网站", "FAN SITE", "ENHYPEN",
     "ENHYPEN 应援站，6 栏导航，从线框到高保真。",
     "small-fan.html", "assets/img/fan/fan-p1-sm.jpg"),
]

def pcard(no, title, en, year, claim, tags, href, chip="", small=False):
    chips = "".join('<span class="chip">%s</span>' % t for t in tags) if tags else ""
    chip_html = ('<img class="pcard__chip" src="%s" alt="">' % chip) if chip else ""
    media = ('<div class="pcard__media"><img src="%s" alt="%s" loading="lazy"></div>' % (chip, title)) if (small and chip) else ""
    return """<a class="pcard %(small)s" href="%(href)s">
  %(media)s
  <div class="pcard__cover">
    <span class="pcard__no">%(no)s</span>
    <span class="pcard__year">%(year)s</span>
    %(chip)s
    <span class="pcard__dots dots" aria-hidden="true"></span>
    <span class="pcard__ttl">%(title)s</span>
    <span class="pcard__en">%(en)s</span>
  </div>
  <p class="pcard__claim">%(claim)s</p>
  %(chips)s
</a>""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], no=no, title=title, en=en, year=year, claim=claim,
               chips=('<div class="pcard__tags">%s</div>' % chips) if chips else "",
               href=href, chip=chip_html, media=media, small="pcard--sm" if small else "")

main_cards = "".join(pcard(*x) for x in MAIN)
more_cards = "".join(pcard(no, title, en, year, claim, [], href, img, True)
                     for no, title, en, year, claim, href, img in MORE)

home_body = """
<section class="hero">
  <div class="hero__glow" aria-hidden="true"></div>
  <div class="hero__dots dots" aria-hidden="true"></div>
  <img class="deco deco--berry" src="assets/img/deco/strawberry.svg" alt="" aria-hidden="true">
  <img class="deco deco--choco" src="assets/img/deco/chocolate.svg" alt="" aria-hidden="true">
  <div class="wrap">
    <div class="hero__top">
      <p class="label">Portfolio</p>
      <p class="hero__mark">主要项目 04 · 其他 04</p>
    </div>
  </div>
  <div class="wrap hero__main">
    <div class="hero__cols">
      <div class="hero__text">
        <p class="hero__greet">你好，很高兴认识你</p>
        <h1>胡瑾丹<em>Jindan Hu</em></h1>
        <p class="hero__sub">数字媒体艺术在读 · 活动策划 / 内容与视觉</p>
        <p class="hero__intro">武汉纺织大学 2024 级。做过两场线下活动、两个产品项目——生日主题咖啡厅、校招活动、宠物殡葬网站和智能药盒。擅长把模糊的需求拆成范围、清单和能落地的流程，也习惯用数据回头看效果。</p>
        <div class="hero__acts">
          <a class="hero__btn" href="contact.html">联系我</a>
          <a class="hero__link" href="about.html">关于我</a>
        </div>
        <div class="hero__contact">
          <span>微信</span><b>huurita_04</b>
          <span>电话</span><b>183 2704 1204</b>
          <span>邮箱</span><b>850515511@qq.com</b>
        </div>
      </div>
      <figure class="hero__portrait" data-stack tabindex="0" aria-label="照片，悬停或点击展开">
        <span class="tape"></span>
        <span class="stack__layer stack__layer--l"><img src="assets/img/portrait-mirror.jpg" alt="" loading="lazy"></span>
        <span class="stack__layer stack__layer--r"><img src="assets/img/portrait-dinner.jpg" alt="" loading="lazy"></span>
        <span class="stack__layer stack__layer--front"><img src="assets/img/portrait-home.jpg" alt="胡瑾丹"></span>
      </figure>
    </div>
  </div>
  <div class="wrap">
    <div class="hero__foot">
      <span class="hero__scroll"><i aria-hidden="true"></i>往下看</span>
      <span>WUHAN · CHINA</span>
    </div>
  </div>
</section>






""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], main=main_cards, more=more_cards)

# ---------------- 案例页 ----------------
def case_page(key, no, title, en, claim, meta, body_sections, nums_items,
              limits_text, prev_link, next_link, show_next=True):
    meta_html = "".join("<span>%s <b>%s</b></span>" % (k, v) for k, v in meta)
    body = """
<section class="case">
  <div class="wrap">
    <a class="case__back" href="works.html">← 全部作品</a>
    <header class="case__head">
      <p class="label">Case %(no)s</p>
      <h1>%(title)s<em>%(en)s</em></h1>
      <p class="case__claim">%(claim)s</p>
      <div class="case__meta">%(meta)s</div>
    </header>
  </div>
  %(sections)s
  <div class="wrap">
    %(nums)s
    %(limitsblock)s
    %(nextblock)s
  </div>
</section>
""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], no=no, title=title, en=en, claim=claim, meta=meta_html, sections=body_sections,
           nums=nums(nums_items), limitsblock=('<p class="limits">' + limits_text + '</p>') if limits_text else '', prev=prev_link, next=next_link,
           nextblock=('<div class="next"><a href="%s"><small>PREV</small><strong>← 上一个</strong></a>'
                      '<a href="%s"><small>%s</small><strong>%s</strong></a></div>'
                      % (prev_link, next_link,
                         "BACK" if next_link == "works.html" else "NEXT",
                         "回到主要项目 →" if next_link == "works.html" else "下一个 →"))
                     if show_next else '')
    return page("%s · 胡瑾丹" % title, "", body, claim)

# 01 生日
b1 = bleed("assets/img/birthday/onsite.jpg", "现场 · 2026 年 2 月 9 日")
b1 += '<div class="wrap"><div class="lead-block rv"><p>主题必须同时解释人物、时间和地点。先确认方向，再进入物料。</p></div></div>'
b1 += '<div class="wrap">'
b1 += duo("2025 是蓝色，2026 是绿色", [
    "2025 年「在 22 岁到来时 · 冬日漫步」——冬季生日加上散步的爱好，落到蓝色、雪景和陪伴感。",
    "2026 年「二十三隅」——23 岁，场地换到森林公园与湖泊，落到绿色、森系和空间感。",
    "同一个人、同一天，两年没有复用上一届的模板。先想清楚“为什么是这个主题”，再让美工做延展。"
], fig("assets/img/birthday/entrance.jpg", "4/3", False, "现场 · 入口区域"))
b1 += duo("50+ 物料，按四层分工", [
    "手幅、贴纸、小卡负责领取；集章折页、票根、留言区让人停下来；入口立牌、易拉宝、横幅统一现场；钥匙扣、方巾这类可带走的小物负责传播。",
    "预算有限时，我把钱压在高感知的纸制品上，删掉成本高、领取面又窄的单品。核心视觉由同一位美工统一，剩下的人做延展——5 个人能一致，是因为先有清单和验收口径。"
], fig("assets/img/birthday/record-1.jpg", "4/5", False, "现场 · 2025"), True)
b1 += duo("主题是从一条 TMI 推出来的", [
    "2025 年的主题叫「在 22 岁到来时 · 冬日漫步」。灵感来自他喜欢散步、会在社交平台分享散步片段——所以整个空间按“和粉丝一起走一段路”来设计：蓝色基调、冬天、慢。",
    "具体落到四个动作上：活动前一周给参与过数调的粉丝发一张“散步邀请”；把不同时期的形象做成立牌，旁边写想对那个阶段他说的话；做过留言板集生日祝福；店里放轻音乐和他的演唱会 cover。",
    "2026 年换成「二十三隅」，场地从咖啡店换到森林公园与湖泊，主题跟着地点重做了一次。"
], fig("assets/img/birthday/record-6.jpg", "4/5", False, "现场 · 立牌与留言"))
b1 += duo("现场是一条时间线，不是一堆环节", [
    "13:30 领取物料 → 14:09 切蛋糕 → 14:30-15:30 领应援物、拍照打卡、物料互换 → 15:30-17:00 游戏 → 17:00-17:30 写生日祝福 → 17:30-18:00 兑换奖品、合影。",
    "三个游戏都做了规则：混音猜歌（三首旋律混合、再倒放）、看剪影猜早期小卡、还有一份「祯元猫个性水平质量检测」试卷——有单选、多选、填空、连线、简答，满分 120。",
    "游戏分组、赢的人拿抽奖资格，奖品是小卡、自制 CD、物料小礼包。"
], fig("assets/img/birthday/record-7.jpg", "4/5", False, "现场 · 游戏与奖品"), True)
b1 += duo("应援物不是人人一份", [
    "领应援物设了三档门槛：必要条件是关注超话、大吧，并且店内消费一人一票；初阶要求超话等级≥6、消费≥129；中阶要求 4 选 3，高阶 5 选 4。",
    "这套规则不是为了筛人，是为了把有限的物料分给真正在持续参与的人，也让“来现场”变成一件有台阶的事。"
], fig("assets/img/birthday/record-8.jpg", "4/5", False, "现场 · 应援物"))
b1 += ('<div class="wrap"><div class="longset-head rv"><h2>曝光不是买来的，是换来的</h2>'
       '<p>生日大屏没有预算投放，是<b>用置换换来的</b>：我们自己联系武汉本地的商场，问他们有没有「点赞屏换商场大屏」的活动；'
       '谈成之后商场发一条宣传链接，我们把链接转进粉丝群，靠大家点赞、评论把它解锁，大屏才会亮。</p>'
       '<p>这件事没有现成工具，全靠主办自己盯：对接商场负责人、定发布时间、在群里催进度、每天算还差多少赞。'
       '后来还做了<b>跨城交换</b>——南京场帮武汉点赞，武汉场帮南京点赞。</p>'
       '<p>结果：两年建立 3 个专属社群、累计 500 人；单场约 150 人；活动当天带动咖啡店单日销售额 6,800+，话题在小红书 / 微博累计 2W+ 曝光。</p></div></div>')

b1 += ('<div class="wrap"><div class="shot-strip">'
       '<figure class="shot-strip__big rv"><div class="shot-strip__frame shot-strip__frame--wide">'
       '<img src="assets/img/birthday/screen-big-1.jpg" alt="商场大屏" loading="lazy"></div>'
       '<figcaption>商场大屏 · 武汉，粉丝打卡位</figcaption></figure>'
       '<div class="shot-strip__row">'
       '<figure class="rv"><div class="shot-strip__frame"><img src="assets/img/birthday/screen-big-2.jpg" alt="大屏竖版" loading="lazy"></div>'
       '<figcaption>同一块屏的生日画面</figcaption></figure>'
       '<figure class="rv"><div class="shot-strip__frame shot-strip__frame--phone">'
       '<img src="assets/img/birthday/screen-1.jpg" alt="应援帖" loading="lazy"></div>'
       '<figcaption>应援帖 · 发布记录</figcaption></figure>'
       '</div></div></div>')

_gal = [("record-2.jpg", "主图"), ("record-3.jpg", "现场"), ("record-4.jpg", "现场"),
        ("record-5.jpg", "现场")]
_gal += [("fan-%02d.jpg" % i, "返图") for i in range(1, 10)]
b1 += '<div class="wrap"><div class="gal-head rv"><h3>现场与返图</h3><p>拖动或点箭头看，点开可以放大。</p></div></div>'
b1 += '<div class="wrap"><div class="gal" data-gal>'
b1 += '<button class="gal__btn gal__btn--prev" aria-label="上一张">‹</button>'
b1 += '<div class="gal__track">'
for _f, _t in _gal:
    b1 += ('<figure class="gal__item"><img src="assets/img/birthday/%s" alt="%s" loading="lazy">'
           '<figcaption>%s</figcaption></figure>' % (_f, _t, _t))
b1 += '</div>'
b1 += '<button class="gal__btn gal__btn--next" aria-label="下一张">›</button>'
b1 += '</div></div>'
b1 += '<div class="wrap"><div class="longset-head rv"><h2>公告、物料表和流程，都在这几张长图里</h2>' \
      '<p>活动公告和物料表当时都做成长图发在超话里，方便转发和保存。现在直接放在页面上，可以在框里往下滚。</p>' \
      '<p>下面三张是公告的局部裁切——原图太长，整张放进页面会看不清。这一组里能看到应援物清单、领取规则、现场流程和注意事项。</p></div></div>'
b1 += '<div class="wrap"><div class="longset">'
LONGS = [("ann-a.jpg", "图一"),
         ("ann-b.jpg", "图二"),
         ("ann-c.jpg", "图三"),
         ("ann-d.jpg", "图四")]
for _f, _cap in LONGS:
    b1 += ('<figure class="longfig rv"><div class="longfig__box">'
           '<img src="assets/img/birthday/%s" alt="%s" loading="lazy">'
           '</div><figcaption>%s · 可上下滚动</figcaption></figure>' % (_f, _cap, _cap))
b1 += '</div></div>'
b1 += "</div>"
case_birthday = case_page(
    "birthday", "01", "生日主题咖啡厅", "BIRTHDAY CAFE",
    "两年、同一个人、同一天，没有复用上一届。",
    [("我的角色", "总主办负责人：主题与视觉方向、物料清单、预算与低消、供应商对接"),
     ("团队", "4 人核心团队 · 10 余位志愿者 · 30 余家供应商"),
     ("时间", "2025、2026，均为 2 月 9 日")],
    b1,
    [("¥6,000", "", "场地低消", "第二年，与店主逐项确认"),
     ("¥6,800+", "", "单日销售", "活动当天，咖啡店"),
     ("500", "人", "社群 · 3 个", "两年累计"),
     ("2W+", "", "曝光", "小红书 / 微博话题")],
    "",
    "work-campus.html", "work-journey.html")

# 02 药盒
b2 = '<div class="wrap"><div class="lead-block rv"><p>提醒不只是功能问题，也是老人、子女和设备之间的协同问题。</p></div></div>'
b2 += '<div class="wrap">'
b2 += duo("先验证，再决定做什么", [
    "在睡眠夜灯、智能猫箱和智能药盒之间选了药盒：它是真实的家庭经历，也是普通需求，不需要“教育用户”。",
    "180+ 份问卷、20 余名访谈，覆盖身边老人、社区老人和社区工作人员。最后只换来一句判断：独居、慢病、需要家属提醒的老人是主用户，而子女才是设备的安装者、设置者和监护者。"
], fig("assets/img/medicine/board.jpg", "5/4", True, "课程交付 · 展板"))
b2 += ('<div class="wrap"><div class="mini-head rv"><p class="label">Mini Program</p>'
       '<h3>微信小程序 · 真机跑通</h3>'
       '<p>在微信开发者工具里编译通过的版本，下面两张是<b>真机截图</b>：左边是药盒控制页，右边是蓝牙配对页。'
       '界面按课程展板的两个界面复刻，配色用展板原色（深墨绿 #014917 / 浅绿 #E2EFDE）。</p></div>'
       '<div class="shot-duo rv"><figure><img src="assets/img/medicine/shot-main.jpg" alt="小程序 · 药盒控制页" loading="lazy">'
       '<figcaption>药盒控制 · 余量 / 温湿度 / 五个定时 / 时分</figcaption></figure>'
       '<figure><img src="assets/img/medicine/shot-ble.jpg" alt="小程序 · 蓝牙配对页" loading="lazy">'
       '<figcaption>蓝牙配对 · 已配对 / 未配对 / 查找设备</figcaption></figure></div></div>')

b2 += ('<div class="wrap"><div class="mini-head rv"><p class="label">Prototype</p>'
       '<h3>同一个界面 · 网页版可以直接点</h3>'
       '<p>两个界面都还原了：<b>药盒控制</b>（余量、温湿度、五个定时、时分设置）和<b>蓝牙配对</b>（查找设备、连接状态）。'
       '手指点一下「连接蓝牙」→「查找设备」→「连接」，整条流程能走通。</p></div>'
       '<div class="mini-embed rv"><div class="mini-phone"><iframe src="mini/index.html" title="智能药盒小程序原型" loading="lazy"></iframe></div>'
       '<div class="mini-side"><p class="mini-side__lead">为什么是网页版</p>'
       '<p>界面本身来自课程的交互展板（设计稿）。微信小程序不能直接嵌进网页，所以这里放的是同款界面、同款配色的网页版，任何浏览器都能点。'
       '</p>'
       '<a class="site-entry__btn" href="mini/index.html" target="_blank" rel="noopener">全屏打开 <span>↗</span></a>'
       '<p class="mini-side__note">另外按这套界面搭了一份 <code>.wxml / .wxss</code> 工程（<code>桌面\\智能药盒小程序</code>），''用微信开发者工具可以直接运行 —— 展板是课程期间的设计稿，这份工程是后来照稿复刻的可运行版本。</p></div></div></div>')

b2 += ('<div class="wrap"><div class="ai-note rv"><p class="ai-note__label">AI / 参与环节</p>'
       '<p><b>设计参考用了 AI</b>：展板版式、视觉方向的初稿由 AI 生成，再按课程展板的要求重排；'
       '部分资料也用它先跑一遍再人工核对。</p>'
       '<p class="ai-note__tail">AI 不参与的部分：问卷与访谈、用户的判断（独居慢病老人 + 子女监护）、三处功能收敛，以及实物原型的取舍。</p></div></div>')

b2 += duo("三处收敛，收成一个闭环", [
    "便携随身改成桌面居家——迷你硬件更贵更难做，而老人居家时间更长、药量更多。",
    "老人独立操作改成定时提醒加子女辅助——没有智能手机或数字能力低时，独立操作不成立。",
    "全功能改成可演示的最小闭环：设定时间 → 到点提醒 → 未取消或未取药 → 漏服约 1 小时通知家属 → 开盖即视为服药。"
], fig("assets/img/medicine/box.jpg", "3/4", True, "实体原型 · 正面"), True)
b2 += duo("能讲清楚的，和不能说的", [
    "我参与决定目标用户、核心功能、尺寸与成本范围、交互方式和展示方式；硬件、代码和小程序主要由队友完成，我不把它们写成个人成果。",
    "局限也很明确：没有真实老人长时间测试，便携化、硬件可靠性和复杂用药计划都还需要迭代。"
], fig("assets/img/medicine/box-open.jpg", "3/4", True, "实体原型 · 打开"))
b2 += "</div>"
case_medicine = case_page(
    "medicine", "03", "智能药盒", "SMART PILLBOX",
    "先证明漏服的真实后果，再决定产品为谁做、做成什么样。",
    [("我的角色", "问卷、需求整理、目标用户与核心功能判断、展板"),
     ("团队", "4 人课程项目；硬件、代码与小程序主要由队友完成"),
     ("结果", "课程成绩 A")],
    b2,
    [("180+", "份", "有效问卷", "老人与社区工作人员"),
     ("20+", "名", "深度访谈", "记录由队友整理"),
     ("4", "人", "团队", "硬件与代码由队友主要完成"),
     ("A", "", "课程成绩", "唯一可核对的量化结果")],
    "",
    "work-journey.html", "work-campus.html")

# 03 宠物殡葬
b3 = bleed("assets/img/journey/price.jpg", "服务与价格 · 桌面端", True)
b3 += '<div class="wrap"><div class="lead-block rv"><p>网站要做的不是放大悲伤，而是减少“下一步该做什么”的不确定。</p></div></div>'
b3 += '<div class="wrap">'
b3 += duo("先定语气，再定视觉", [
    "“最后一程”不是真正离开，而是换一种方式继续陪伴。所以避开“殡葬”“火化”这类直接词，也不用过度柔软的词——用力方向不对，就会变成消费悲伤。",
    "视觉从金属感强、装饰多、动效多，改成低饱和暖绿、减少动态、信息先行。价格区间、包含项、取消规则放到最前。"
], fig("assets/img/journey/home.jpg", "6/10", True, "首页 · 中文"))
b3 += ('<div class="wrap"><div class="ai-note rv"><p class="ai-note__label">AI / 参与环节</p>'
       '<p><b>网站搭建的大部分借了 AI 的力</b>：页面结构、样式与后端逻辑的初稿，以及一部分视觉与交互参考，都是先用 AI 生成再改。'
       '我做的不是“生成”，而是判断——信息架构与页面顺序、品牌与语气、每一屏放什么、以及逐屏验收：哪些生成结果不能用、为什么不能用。</p>'
       '<p class="ai-note__tail">AI 不参与的部分：用户旅程与洞察的结论、命名、以及所有涉及“怎么和悲伤相处”的表达。</p></div></div>')

b3 += duo("3 条路径，5 步流程，6 栏导览", [
    "路径是了解价格、预约告别、留下档案；流程是接运、整理、告别、火化、建档。",
    "顺序本身就是一种尊重：先给价格和取消规则，再谈纪念产品。设计也不停在 Figma——预约成功、取消、异常三种状态都要有页面。"
], fig("assets/img/journey/booking.jpg", "4/5", True, "预约流程"), True)
b3 += mosaic([
    ("assets/img/journey/memorial.jpg", 6, "4/3", False, "纪念空间"),
    ("assets/img/journey/memorial-one.jpg", 6, "4/3", False, "单个纪念档案"),
    ("assets/img/journey/shop.jpg", 12, "16/10", True, "周边定制 · 分类筛选与商品卡"),
])

# ---------------- 用户体验过程（最后一程） ----------------
b3 += '<div class="wrap"><div class="ux-head rv">'
b3 += '<p class="label">UX / 过程</p>'
b3 += '<h2>怎么想到的、怎么做的、怎么考察的</h2>'
b3 += '<p>这是《用户体验基础》的课程项目。我们没有先做页面，而是先把“人失去宠物之后到底经历了什么”拆开，再决定做什么。</p>'
b3 += '</div></div>'

b3 += '<div class="wrap"><ol class="flow flow--steps">'
for _n, _t in [("观察", "宠物离世后的真实场景"), ("旅程", "六个阶段与情绪曲线"),
               ("洞察", "所有痛点收成四件事"), ("定义", "POV / HMW"),
               ("方案", "实体告别 × 数字陪伴"), ("考察", "竞品三类 + 定位")]:
    b3 += '<li data-n="%s">%s<em>%s</em></li>' % (_n[:2], _n, _t)
b3 += '</ol></div>'

b3 += '<div class="wrap"><div class="mosaic">'
for _f, _c in [("research.jpg", "前期调研"), ("journey-map.jpg", "用户画像与旅程图"),
               ("lowfi.jpg", "低保真"), ("hifi.jpg", "高保真")]:
    b3 += ('<figure class="rv" style="--span:3;--ratio:3/4">'
           '<div class="ph"><img src="assets/img/ux/%s" alt="%s" loading="lazy"></div>'
           '<figcaption>%s</figcaption></figure>' % (_f, _c, _c))
b3 += '</div></div>'

b3 += '<div class="wrap">'
b3 += '<h3 class="ux-sub rv">一、怎么想到的</h3>'
b3 += ('<div class="prose rv"><p>起点不是一个行业报告，而是我们自己的处境：<b>我和另一位开发者家里都养着宠物</b>——我那只小狗今年 11 岁，'
       '它老下去的这几年，“如果有一天它走了”这个问题是真的会想起来的。所以选题时没有绕开这件事，而是把它当成一个具体要解决的问题。</p>'
       '<p>真正去做的时候，问题比想象中具体：宠物离世后，主人面对的不只是一次告别，还有此后很长一段无处安放的想念。'
       '<b>服务只处理遗体，不处理关系；纪念品是一次性的，回答不了日常的想念。</b></p></div>')
b3 += '<ul class="block__rows">' + "".join(
    '<li><span>%s</span><i></i><b>%s</b></li>' % (k, v) for k, v in [
        ("旅程 01", "发现离世 —— 慌乱：不知道遗体怎么保存，深夜找不到人"),
        ("旅程 02", "寻找服务 —— 信息黑箱：价格不公开、资质难辨，只能凭运气"),
        ("旅程 03", "预约沟通 —— 被催促：套餐复杂、话术施压，担心隐性消费"),
        ("旅程 04", "接运到店 —— 像处理厂：宠物被当作物品，家属被挡在流程外"),
        ("旅程 05", "告别火化 —— 没有仪式：想说的再见，没有机会好好说"),
        ("旅程 06", "之后的日子 —— 关系被切断：日子继续，想念没有回应"),
    ]) + "</ul>"
b3 += '<p class="ux-note rv">六个阶段里情绪最高、也最容易流失的一刻（MOT）是<b>遗体交接</b>：一个电话打不通，用户就换一家。</p>'
b3 += '</div>'

b3 += '<div class="wrap">'
b3 += '<h3 class="ux-sub rv">二、怎么做的</h3>'
b3 += ('<div class="prose rv"><p>先收窄人群：不是“所有养宠人”，而是两端——<b>25-35 岁城市白领 / 丁克</b>（接受新事物、愿意为审美付费、最怕模板感和隐私失控），'
       '和<b>55 岁以上空巢老人</b>（陪伴时间长、日常空缺明显、由子女帮忙设置）。</p>'
       '<p>然后写成两个具体的人：29 岁的林然说“我不需要它复活，只希望下班回家，桌面上还有它等我”；'
       '62 岁的王阿姨说“它跟了我十二年，家里太安静了”。后面的方案都是对着这两句话改的。</p></div>')
b3 += '<dl class="defs">' + "".join(
    '<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in [
        ("POV", "刚刚失去宠物的城市养宠人，需要的不是一张静态照片，也不是一个被 AI 复活的替身，而是一个像它、懂它、能在日常里继续陪伴、同时由自己掌控边界的数字存在。"),
        ("HMW", "如何让宠物的数字形象自然进入电脑、手机与家庭，而不是变成一次沉重又尴尬的「AI 复活」？"),
        ("方案结构", "实体服务建立信任 → 数字形象承接关系 → 周边与跨端延长陪伴 → 伦理与隐私用户可控。"),
        ("服务流程", "接运 → 清理 → 告别 → 火化 → 建档，五步里顺手完成照片、视频、叫声与毛发的采集。"),
    ]) + "</dl>"
b3 += '</div>'

b3 += '<div class="wrap">'
b3 += '<h3 class="ux-sub rv">三、怎么考察的</h3>'
b3 += ('<div class="prose rv"><p>把市面上的替代方案分成三类，看它们各自接住了哪一段：<b>传统殡葬机构</b>（实体可信，但一次性）、'
       '<b>纪念品工作室</b>（情感符号强，但静态）、<b>线上纪念馆</b>（能记录，但不进入日常）。'
       '三类都只解决一段，没有人接住“之后”。</p></div>')
b3 += '<ul class="block__rows">' + "".join(
    '<li><span>%s</span><i></i><b>%s</b></li>' % (k, v) for k, v in [
        ("定位", "空白不在「更便宜」，在「更长久」：专属形象 × 长期陪伴"),
        ("验证方式", "用户旅程找 MOT、竞品横比找空白、画像检验方案是否对得上真实场景"),
        ("下一步", "12 位用户深访、3 家宠物医院合作意向、形象定制原型（计划中，尚未执行）"),
    ]) + "</ul>"
b3 += '<p class="ux-note rv">说明：这一版是提案阶段，深访和医院合作写在这里是<b>计划</b>，不是已完成的结果。</p>'
b3 += '</div>'

b3 += '<div class="site-entry rv"><div><p class="label">Live Site</p>'
b3 += "<h3>最后一程 · 网站</h3>"
b3 += "<p>PHP + SQLite 自建，含预约、纪念档案、周边与后台管理，<b>线上在跑</b>。第一次打开会先过一遍主机的安全校验，等一两秒。</p>"
b3 += '</div><div class="site-entry__actions">'
b3 += '<a class="site-entry__btn" href="https://lastjourney.xo.je/" target="_blank" rel="noopener">打开线上网站 <span>↗</span></a>'
b3 += '<a class="site-entry__alt" href="assets/site/lastjourney/index.html" target="_blank" rel="noopener">或看静态预览（秒开）</a>'
b3 += '</div></div>'
b3 += "</div>"
case_journey = case_page(
    "journey", "02", "宠物殡葬用户体验网站", "LAST JOURNEY",
    "把“降低告别过程中的不确定”，翻译成命名、语气、页面和状态。",
    [("我的角色", "品牌与用户定位、命名、语气、色彩与字体、Figma 界面"),
     ("团队", "2 人；网页与数据库由队友负责，我另写小部分 SQL"),
     ("状态", "10 页、中英双语、桌面端；本地部署可演示"),
     ("网站", "lastjourney.xo.je · PHP + SQLite 自建")],
    b3,
    [("10", "页", "桌面端网站", "中英双语"),
     ("3", "条", "任务路径", "价格 / 预约 / 档案"),
     ("5", "步", "核心流程", "接运到建档"),
     ("2", "人", "团队", "网页与数据库由队友负责")],
    "",
    "work-birthday.html", "work-medicine.html")

# 04 校招生
b4 = bleed("assets/img/campus/booth.jpg", "全年级展位 · 一对一答疑")
b4 += '<div class="wrap"><div class="lead-block rv"><p>校园宣传不是把学校讲完，而是让学生带着自己的问题得到答案。</p></div></div>'
b4 += '<div class="wrap">'
b4 += duo("同一件事，做了三代", [
    "2025 寒假第一次进班，约 40 人，用 PPT 讲学校和专业。现场提问很少，活动后关注也有限——问题不在内容不够，在单向输出没有对上学生真正想问的事。",
    "高考后改到全年级展位做一对一答疑，再之后是校园参观接待，带学生去看数媒与视传的专业展览。看到真实作品，比听介绍更容易建立信任。"
], fig("assets/img/campus/class.jpg", "4/3", False, "入班宣讲 · 2025 寒假"))
b4 += duo("先列场合，再准备", [
    "「把最美纺大带回母校」是学校招生就业处和校团委的活动。报名之后先排场合：班级宣传 ×1、年级宣传 ×2（报告厅）、校园参观 ×1，四种场合对应四种讲法。",
    "准备是反着做的：先对接老师定时间、定场地、定流程，再按场合准备物料——进班带简章和讲解，报告厅带宣讲稿和片子，参观带路线和展签。"
], fig("assets/img/campus/extra-2.jpg", "4/3", False, "年级宣传 · 报告厅"))

b4 += duo("当天：先给数字，再讲日常", [
    "现场是两条线并行：咨询台与招生热线发简章、答疑；报告厅宣讲。学生和家长交替出现，很多人是听完宣讲再来展位问具体分数。",
    "我们的顺序是反过来的——先给数字：分数线、往年位次、招生计划，能说的都直接说，含糊反而没人信；再讲日常：宿舍几人间、食堂好不好吃、几点上课，这些反而问得最多；最后留联系方式，方便后续跟进。"
], fig("assets/img/campus/extra-1.jpg", "3/4", False, "咨询台 · 现场答疑"), True)

b4 += duo("热闹之后，关注没有承接", [
    "QQ 群只有约 5 人。现场是热闹的，但没有可追踪的意向收集，活动结束后也没有后续回复；高频问题也没提前整理成清单，回答质量依赖个人状态。",
    "下一版会先做高频问题卡，在入口就发给学生，再加意向收集和后续回复，把“现场热度”变成“能跟进的名单”。"
], fig("assets/img/campus/tour.jpg", "4/3", False, "校园参观接待"), True)

b4 += "</div>"
case_campus = case_page(
    "campus", "04", "校招生活动", "CAMPUS",
    "同一件事做了三代，每次改的都是沟通方式，不是宣传口径。",
    [("我的角色", "宣讲、展位答疑、参观接待、物料、文案、现场拍照、联络"),
     ("场景", "入班宣讲 / 全年级展位 / 校园参观接待"),
     ("状态", "2026 寒假项目只完成现场考察，尚未执行")],
    b4,
    [("约 40", "人", "班级宣传", "进班讲，人少问得细"),
     ("800+", "人", "覆盖学生", "入班 + 年级 + 参观"),
     ("300+", "人次", "现场接待", "咨询台答疑，招生办台账"),
     ("260+", "条", "录入意向", "另有 180+ 高意向生源")],
    "",
    "work-medicine.html", "works.html")

# ---------------- 其他项目（卡片 → 独立页） ----------------
MORE_PAGES = [
    ("01", "社会调研", "RESEARCH", "外卖员生存现状与权益保障", "work-research.html", "assets/img/research/field-1-sm.jpg"),
    ("02", "AI 宣传短片", "AI FILM", "两分钟 · 生成 + 剪辑", "small-ai.html", "assets/img/ai-film-poster-sm.jpg"),
    ("03", "2D 游戏", "LEAPFATE", "Unity · 横版解谜", "play-2d.html", "assets/img/game-poster-sm.jpg"),
    ("04", "黄清直贡", "BOARD GAME", "清代朝贡 · 规则与卡面", "small-board.html", "assets/img/board/board-1-sm.jpg"),
    ("05", "粉丝网站", "FAN SITE", "ENHYPEN · 应援网站", "small-fan.html", "assets/img/fan/fan-p1-sm.jpg"),
]
more_cards = "".join(
    """<a class="pcard pcard--sm rv" href="%(href)s">
  <div class="pcard__media"><img src="%(img)s" alt="%(title)s" loading="lazy"></div>
  <div class="pcard__cover">
    <span class="pcard__no">%(no)s</span>
    <span class="pcard__dots dots" aria-hidden="true"></span>
    <span class="pcard__ttl">%(title)s</span>
    <span class="pcard__en">%(en)s</span>
  </div>
  <p class="pcard__claim">%(claim)s</p>
</a>""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], no=no, title=title, en=en, claim=claim, href=href, img=img)
    for no, title, en, claim, href, img in MORE_PAGES)

extras_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">More</p>
    <h1>其他项目</h1>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
        <div class="pcards pcards--sm pcards--wide">%s</div>
  </div>
</section>
""" % more_cards

# ---------------- 三个小项目页 ----------------
small_ai = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Film</p>
    <h1>AI 宣传短片</h1>
    <p>1 分 54 秒。脚本、分镜、剪辑自己来，画面用 AI 生成。</p>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <figure class="film">
      <video src="assets/video/ai-film.mp4" poster="assets/img/ai-film-poster.jpg" controls preload="metadata" playsinline></video>
    </figure>
    <div class="prose" style="margin-top:32px">
      <p>先定节奏，再补镜头：把两分钟拆成五段，每段一句旁白，然后用 <b>Seedance</b> 逐段生成画面（写提示词控制镜头、光线和运动方向，一次不行就重跑），最后统一调色、配乐、卡点剪辑。</p><p><b>工具：</b>Seedance 等视频生成模型出素材，剪映完成剪辑与调色；脚本、分镜和节奏由我自己定。</p>
    </div>
  </div>
</section>
"""

small_board = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Board Game</p>
    <h1>黄清直贡</h1>
    <p>以清代朝贡体系为题材的桌游：三方阵营、身份反转、护送贡品入京。规则、卡面与版图从零做。</p>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="duo">
      <div class="duo__text rv">
        <h2>规则改了两版</h2>
        <p>第一版节奏太慢，第二版把“抽牌”改成“换牌”，让每个人都有事做；第三版砍掉一条冗余的计分线，一局时间从 40 分钟压到 25 分钟。</p>
        <p><b>我负责：</b>规则设计、胜负条件、卡面视觉与说明书排版。</p>
      </div>
      <figure class="life-item__fig rv" style="--ratio:4/3">
        <img src="assets/img/board/board-1.jpg" alt="黄清直贡 · 版图" loading="lazy">
      </figure>
    </div>
    <div class="mosaic" style="padding-top:clamp(20px,3vw,34px)">
      <figure class="rv" style="--span:7;--ratio:3/4">
        <div class="ph"><img src="assets/img/board/board-2.jpg" alt="黄清直贡 · 卡牌" loading="lazy"></div>
        <figcaption>卡牌 · 身份 / 贡品 / 道具</figcaption>
      </figure>
      <figure class="rv" style="--span:5;--ratio:16/9">
        <div class="ph" style="aspect-ratio:16/9"><img src="assets/img/board/board-3.jpg" alt="黄清直贡 · 细节" loading="lazy" style="object-fit:contain;background:#fff"></div>
        <figcaption>版图细节</figcaption>
      </figure>
    </div>
    <p class="limits">图片是设计稿导出，实物在下面这条里能看到尺寸对照。</p>
  </div>
</section>
"""

small_fan = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Fan Site</p>
    <h1>ENHYPEN 应援网站</h1>
    <p>为粉丝做的一站式信息站：6 栏导航，从低保真线框到高保真页面。</p>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="duo">
      <div class="duo__text rv">
        <h2>先定气质，再定版式</h2>
        <p>粉丝站最怕做成“资料库”。所以先把 6 栏导航定死，再用线框控制信息密度，最后才做视觉——先让人看到人，再看到资料。</p>
        <p><b>我负责：</b>信息架构、视觉风格、页面设计（Figma），从低保真线框做到高保真。</p>
      </div>
      <figure class="life-item__fig rv" style="--ratio:3/4">
        <img src="assets/img/fan/fan-p1.jpg" alt="ENHYPEN 应援网站 · 首页" loading="lazy">
      </figure>
    </div>
    <div class="longset" style="margin-top:clamp(24px,4vw,40px)">
      <figure class="longfig rv"><div class="longfig__box"><img src="assets/img/fan/fan-p3.jpg" alt="组合成员" loading="lazy"></div>
        <figcaption>组合成员 · 七人卡片，按队内定位排版（可滚动）</figcaption></figure>
      <figure class="longfig rv"><div class="longfig__box"><img src="assets/img/fan/fan-p4.jpg" alt="音乐专辑" loading="lazy"></div>
        <figcaption>音乐专辑 · 按时间轴排列，韩专 / 日专 / 联名分色（可滚动）</figcaption></figure>
      <figure class="longfig rv"><div class="longfig__box"><img src="assets/img/fan/fan-p2.jpg" alt="演艺经历" loading="lazy"></div>
        <figcaption>演艺经历 · 从 I-LAND 成团到首张迷你专辑（可滚动）</figcaption></figure>
      <figure class="longfig rv"><div class="longfig__box"><img src="assets/img/fan/fan-p5.jpg" alt="视频欣赏" loading="lazy"></div>
        <figcaption>视频欣赏 · MV / 概念电影 / 个人直拍三档（可滚动）</figcaption></figure>
      <figure class="longfig rv"><div class="longfig__box"><img src="assets/img/fan/fan-p6.jpg" alt="主要成就" loading="lazy"></div>
        <figcaption>主要成就 · 榜单成绩与奖项时间线（可滚动）</figcaption></figure>
    </div>
    <p class="limits">六栏导航：首页 / 演艺经历 / 组合成员 / 视频欣赏 / 音乐专辑 / 主要成就。截图从 Figma 导出的 PDF 转的。</p>
  </div>
</section>
"""

# ---------------- 社会调研 ----------------
r1 = '<div class="wrap"><div class="lead-block rv"><p>先把问卷做对，再谈结论。68 份发出、49 份有效，样本不大，所以每一条都标清楚分母。</p></div></div>'
r1 += '<div class="wrap">'
r1 += duo("怎么做的", [
    "发问卷 68 份，回收有效问卷 49 份；和 5 位一线骑手面对面聊过；实地走了 3 个外卖站点，看站点怎么管人、骑手在哪儿等单。",
    "三种方法互相校验：问卷看比例，访谈看原因，走访看现场。三个都不成立的判断，我们不写进结论。"
], fig("assets/img/research/field-2.jpg", "4/3", False, "走访现场"))
r1 += duo("看到的三件事", [
    "收入靠时间换：月均 5800 元，67.5% 的人日均工作超过 10 小时，平台抽成 20%-30%。",
    "保障是短板：职工养老参保率 18.7%、医保 15.3%；63.5% 的人出过交通事故或安全事故，68.5% 有颈椎、腰椎或肠胃的职业病。",
    "算法在控制节奏：76.8% 的人认为算法对工作“影响很大”，配送时限被不断压缩，超时和差评直接扣钱。"
], fig("assets/img/research/field-3.jpg", "3/4", False, "骑手访谈"), True)
r1 += mosaic([
    ("assets/img/research/field-4.jpg", 6, "3/4", False, "调研记录 01"),
    ("assets/img/research/field-6.jpg", 6, "4/3", False, "调研记录 02 · 社区走访实拍"),
])
r1 += duo("最后的结论", [
    "劳动关系认定难、社保制度适配不足、算法管理缺乏规制、维权渠道组织性弱——四个问题互相咬合，单独补一个都解决不了。",
    "这份报告在课上做了汇报，我负责汇报与整合。"
], fig("assets/img/research/field-1.jpg", "3/4", False, "汇报材料"))
r1 += "</div>"

case_research = case_page(
    "research", "05", "外卖员生存现状与权益保障", "RESEARCH",
    "样本不大，但每一条都标清分母；看完能说清楚这群人卡在哪。",
    [("我的角色", "问卷与访谈参与、资料整合、课堂汇报"),
     ("团队", "5 人小组"),
     ("方法", "问卷 68 份 / 有效 49 份 · 访谈 5 人 · 走访 3 个站点")],
    r1,
    [("68", "份", "发出问卷", "有效回收 49 份"),
     ("5", "位", "深度访谈", "一线骑手"),
     ("3", "个", "实地走访", "外卖站点"),
     ("76.8", "%", "认为算法影响很大", "自填问卷口径")],
    "",
    "work-campus.html", "extras.html", False)

# ---------------- 关于 ----------------
about_body = """
<section class="page-head">
  <div class="wrap about-top">
    <div class="about-intro">
      <p class="label">About</p>
      <h1>关于我</h1>
      <div class="prose">
        <p>你好，我是一名数字媒体艺术在读的学生。</p>
        <p>从大一开始做线下活动：两年的生日主题咖啡厅，从主题、物料到场地低消都自己盯；也在校招生部做过宣讲和展位答疑。后来做产品——宠物殡葬网站和智能药盒，一个偏体验，一个偏研究。</p>
        <p>比起停在方案上，我更愿意把它做成能跑起来的版本。在团队里通常负责把需求拆成清单、盯进度、收尾；也习惯用数据回头看效果，而不是凭感觉下结论。</p>
      </div>
      %(spark)s
    </div>
    <figure class="about-portrait">
      <span class="tape"></span>
      <img src="assets/img/portrait-about.jpg" alt="胡瑾丹">
    </figure>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="rows">
      <li><span>学历</span><i></i><b>武汉纺织大学 · 数字媒体艺术（2024—2028）</b></li>
      <li><span>学业课程</span><i></i><b>用户体验、创新创业项目、视觉设计、视频剪辑与声音技术、网页设计与开发、数据库与网页应用开发、摄影摄像技术、3D 建模与动画、叙事设计</b></li>
      <li><span>在做的事</span><i></i><b>活动策划、品牌内容、校园项目、网页设计</b></li>
    </div>

    <h3 class="ux-sub rv" style="border-bottom:1px solid var(--hair);padding-bottom:10px">技能</h3>
    <div class="skills">
      <article class="rv">
        <h4>内容与短视频</h4>
        <p>脚本、文案、分镜；能独立走完短片的策划到剪辑。</p>
      </article>
      <article class="rv" style="--d:60ms">
        <h4>视觉物料</h4>
        <p>Figma、PS、Procreate、醒图、剪映；海报、配图、短视频。</p>
      </article>
      <article class="rv" style="--d:120ms">
        <h4>活动运营</h4>
        <p>全案策划、成本管控、供应商对接、社群运营与复盘。</p>
      </article>
      <article class="rv" style="--d:180ms">
        <h4>办公工具</h4>
        <p>Word、Excel、PPT；整理、统计、做汇报材料。</p>
      </article>
      <article class="rv" style="--d:240ms">
        <h4>AI 工具</h4>
        <p>ChatGPT、DeepSeek、Gemini 用于整理与初稿；Seedance、image2 做视频与图像素材。</p>
      </article>
    </div>


  </div>
</section>
""" % dict(cssv=ASSET_V["css"], jsv=ASSET_V["js"], spark=flower(28, "#E9C6C2", "right:8%;top:34%"))

# ---------------- 生活 ----------------
LIFE = [
    ("旅行", "assets/img/life/travel.jpg", "3/4", [
        "我很享受在路上探索的过程，也曾独自出国旅行。比起打卡热门景点，我更愿意走进当地街巷，观察不一样的风土人情，感受不同地域的语言、习俗与生活节奏。",
        "旅行对我而言不只是放松，更是打开感官的方式：去留意环境里的声音、色彩与氛围，接纳差异，收集细碎又鲜活的体验。这些经历也慢慢养成了我愿意主动观察、包容多元视角的习惯，常常能从陌生的环境里获得新的灵感。",
    ]),
    ("追星", "assets/img/life/concert.jpg", "4/3", [
        "拥有多年追星经验，同时关注内娱与韩娱 K-pop 领域，熟悉不同圈层粉丝文化、流行热点与传播话术。在追线下演唱会、关注物料产出的过程中，习惯观察内容如何吸引受众、带动粉丝情绪，理解不同群体的喜好差异。",
        "长期浸泡在圈层环境里培养了较强的网感，平时也经常使用国内外的 AI 虚拟陪伴类软件。擅长捕捉热点风向、读懂受众情绪，也懂得氛围感、叙事感对内容传播的作用，能够把这份对粉丝心理和流行趋势的感知运用到内容运营工作中。",
    ]),
    ("影视与综艺", "assets/img/life/tv-2.jpg", "3/4", [
        "我习惯持续关注电影、剧集与各类综艺，不只是休闲观看，更会留意平台风向、大众讨论热点和用户情绪。",
        "爱刷短视频，也爱看短剧，关注娱乐热点，长期沉浸在文娱内容里，让我保持较好的网感，熟悉不同圈层的表达、流行梗与话题逻辑，擅长捕捉容易引发共鸣的内容切口。",
    ]),
    ("美食", "assets/img/life/food.jpg", "3/4", [
        "美食是我感知生活很重要的方式。我喜欢尝试各地风味，不只是品尝味道，也好奇一道食物背后的地域习惯、食材特点与制作思路。",
        "无论是街边简单的小吃，还是精心搭配的料理，都藏着当地人的生活智慧。我享受味觉带来的惊喜，也愿意慢慢体会不同风味层次之间的平衡。在品尝和了解美食的过程里，我学会细致分辨感受，慢慢养成耐心感知、品味细节的习惯，也常常从烟火气里找到松弛的灵感。",
    ]),
    ("养宠", "assets/img/life/pet.jpg", "3/4", [
        "我家里有一只小狗叫俏俏，今年已经十一岁了。长久的陪伴让我们之间形成了独有的默契，看着它慢慢变老，我学着耐心、细心地照顾它，留意它情绪和身体上细微的变化。",
        "俏俏是我生活里很温柔的一部分，它教会我责任、共情与柔软。和它相处的日常安静又治愈，也让我更擅长观察微小的情绪信号，懂得去理解和照顾身边生命的感受，这份温柔也延伸到我看待事物、进行创作的心态里。",
    ]),
]

def life_item(name, src, ratio, paras, idx):
    ps = "".join("<p>%s</p>" % x for x in paras)
    def _icon(f):
        return '<img class="deco deco--inline" src="assets/img/deco/%s" alt="">' % f
    icons = {
        "追星": _icon("strawberry.svg"),
        "旅行": _icon("plane.svg"),
        "影视与综艺": _icon("tv.svg"),
        "美食": _icon("chocolate.svg"),
        "养宠": _icon("dog.svg"),
    }
    icon = icons.get(name, "")
    return """<article class="life-item rv">
  <figure class="life-item__fig" style="--ratio:%s">
    <img src="%s" alt="%s" loading="lazy">
  </figure>
  <div class="life-item__text">
    <h2>%s%s</h2>
    %s
  </div>
</article>""" % (ratio, src, name, icon, name, ps)

life_items = "".join(life_item(*x, i) for i, x in enumerate(LIFE))

life_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Life</p>
    <h1>生活</h1>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="life-list">%s</div>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="longset-head rv">
      <h2>自己的两个账号</h2>
      <p>两个号主要发爱豆安利和线下 vlog（现场、应援过程），覆盖小红书、抖音、微博，累计 5W+ 浏览、点赞率约 10%%。选题、封面和配文都是自己弄的。</p>
    </div>
    <div class="mosaic">
      <figure class="rv" style="--span:6;--ratio:2/1">
        <div class="ph"><img src="assets/img/life/xhs.jpg" alt="小红书主页" loading="lazy"></div>
        <figcaption>小红书 · 小羊蒸挞（huulidan1204）· 获赞与收藏 2,958</figcaption>
      </figure>
      <figure class="rv" style="--span:6;--ratio:2/1">
        <div class="ph"><img src="assets/img/life/douyin.jpg" alt="抖音主页" loading="lazy"></div>
        <figcaption>抖音 · 两元苹果披萨（huuoo1204）· 获赞 1,635</figcaption>
      </figure>
    </div>
  </div>
</section>
""" % life_items

# ---------------- 联系 ----------------
contact_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Contact</p>
    <h1 class="big-line" style="margin-top:16px">请联系我吧</h1>
    <ul class="contact-list rv">
      <li><span>WECHAT</span><i class="dots-line"></i><b>huurita_04</b></li>
      <li><span>EMAIL</span><i class="dots-line"></i><a href="mailto:850515511@qq.com"><b>850515511@qq.com</b></a></li>
      <li><span>PHONE</span><i class="dots-line"></i><a href="tel:18327041204"><b>183 2704 1204</b></a></li>
      <li><span>PDF</span><i class="dots-line"></i><b style="color:var(--gray)">16 页版 · 可另发</b></li>
    </ul>
  </div>
</section>
"""


game_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Game</p>
    <h1>LeapFate</h1>
    <p>Unity 做的横版解谜，课程项目。下面是游戏录屏，能直接播。</p>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="stage" id="stage">
      <div class="stage__poster" id="poster" style="background-image:linear-gradient(rgba(36,31,29,.35),rgba(36,31,29,.55)),url(assets/img/game-poster.jpg);background-size:cover;background-position:center">
        <p class="stage__kicker">UNITY · 2D · 录屏</p>
        <button class="stage__play" id="btnPlay" aria-label="播放演示"><span>▶</span></button>
        <p class="stage__hint" id="hint">播放演示</p>
      </div>
    </div>
    <p class="limits">录屏是课程项目的实际跑通版本；WebGL 在线试玩没有导出，所以这里只放视频。</p>
  </div>
</section>

<script>
(function(){
  var VIDEO = "assets/video/leapfate.mp4";
  var stage = document.getElementById("stage");
  var btn = document.getElementById("btnPlay");
  if (!stage || !btn) return;
  btn.addEventListener("click", function(){
    stage.innerHTML = "";
    var v = document.createElement("video");
    v.src = VIDEO;
    v.controls = true;
    v.autoplay = true;
    v.playsInline = true;
    v.style.cssText = "position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000";
    stage.appendChild(v);
  });
})();
</script>
"""

works_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Selected / 04</p>
    <h1>主要项目</h1>
    <p>两个活动、两个产品——各自的问题、我的判断，和最后的结果。</p>
  </div>
</section>
<section class="sec sec--tight">
  <div class="wrap">
    <div class="pcards">%(main)s</div>
  </div>
</section>
""" % dict(main=main_cards)


matcher_body = """
<section class="page-head">
  <div class="wrap">
    <p class="label">Tool / 01</p>
    <h1>JD 匹配器</h1>
    <p>把招聘要求粘进来，看看我的经历和它重合多少。全部在浏览器里算，不上传、不保存。</p>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="mt">
      <label class="mt__label" for="jd">职位描述</label>
      <textarea id="jd" class="mt__input" rows="10" placeholder="把 JD 粘到这里，例如：负责内容运营，策划选题与活动，分析数据，维护社群……"></textarea>
      <div class="mt__row">
        <button id="run" class="mt__btn" type="button">开始比对</button>
        <button id="demo" class="mt__btn mt__btn--plain" type="button">填入一段示例</button>
      </div>

      <div id="result" class="mt__result" hidden>
        <b id="score">0</b><span>%</span>
          <small id="meta" class="mt__meta"></small>
        <div id="bars" class="mt__bars"></div>
        <div class="mt__block">
          <h3>命中的关键词</h3>
          <div id="hits" class="mt__chips"></div>
        </div>
        <div class="mt__block">
          <h3>JD 里有、我这里没有的</h3>
          <div id="gaps" class="mt__chips mt__chips--gap"></div>
          <p id="tip" class="mt__tip"></p>
        </div>
      </div>
    </div>
  </div>
</section>

<script>
(function () {
  var HAVE = [
    ["活动策划", ["活动策划", "活动运营", "策划活动", "活动执行", "落地执行"], "活动"],
    ["活动复盘", ["复盘", "活动总结", "数据总结"], "活动"],
    ["预算与成本", ["预算", "成本管控", "成本控制", "控本"], "活动"],
    ["供应商对接", ["供应商", "对接供应商", "物料供应商"], "活动"],
    ["物料统筹", ["物料", "物料统筹", "物料的"], "活动"],
    ["社群运营", ["社群", "社群运营", "私域社群", "粉丝群"], "内容"],
    ["内容策划", ["内容策划", "选题", "话题策划", "内容规划"], "内容"],
    ["文案撰写", ["文案", "撰写", "文案能力"], "内容"],
    ["短视频", ["短视频", "视频剪辑", "剪辑", "短片"], "内容"],
    ["分镜脚本", ["分镜", "脚本", "脚本策划"], "内容"],
    ["社交媒体", ["小红书", "抖音", "微博", "社交平台", "新媒体"], "内容"],
    ["用户调研", ["用户调研", "问卷", "访谈", "用户访谈"], "研究"],
    ["用户画像", ["用户画像", "画像", "人群画像"], "研究"],
    ["竞品分析", ["竞品", "竞品分析", "行业分析"], "研究"],
    ["需求拆解", ["需求分析", "需求拆解", "需求梳理"], "研究"],
    ["产品定位", ["产品定位", "定位", "目标用户"], "研究"],
    ["Figma", ["figma"], "工具"],
    ["Photoshop", ["photoshop", "ps", "修图"], "工具"],
    ["剪映", ["剪映"], "工具"],
    ["SQL", ["sql", "取数", "数据库查询"], "数据"],
    ["Excel 透视表", ["透视表", "excel", "vlookup", "表格"], "数据"],
    ["数据统计", ["数据统计", "数据分析", "数据整理", "埋点数据"], "数据"],
    ["AI 工具", ["ai工具", "ai 工具", "aigc", "chatgpt", "deepseek", "生成式"], "AI"],
    ["项目管理", ["项目管理", "推进", "统筹", "协调"], "活动"],
    ["跨部门沟通", ["跨部门", "沟通协调", "协作"], "活动"],
    ["网感/热点", ["网感", "热点", "热点追踪", "敏感度", "洞察热点"], "兴趣"],
    ["影视综艺", ["看剧", "追剧", "剧集", "影视", "综艺", "短剧", "影评", "文娱", "娱乐内容"], "兴趣"],
    ["追星/粉丝", ["追星", "粉丝", "演唱会", "k-pop", "韩娱", "内娱", "应援", "后援会", "超话"], "兴趣"],
    ["自媒体账号", ["自媒体", "个人账号", "账号运营", "vlog", "博主", "内容账号"], "兴趣"],
    ["美食探店", ["美食", "探店", "餐厅", "料理"], "兴趣"],
    ["旅行摄影", ["旅行", "摄影", "拍照", "出片"], "兴趣"],
    ["养宠", ["宠物", "养宠", "撸猫", "撸狗"], "兴趣"],
    ["AI 陪伴", ["ai 陪伴", "虚拟陪伴", "陪伴产品", "角色扮演", "ai 社交"], "兴趣"]
  ];

  var GAP = [
    ["直播", ["直播"]],
    ["投放/信息流", ["信息流", "投放", "sem", "竞价", "广告投放"]],
    ["SEO/内容分发", ["seo", "搜索引擎优化"]],
    ["KOL 媒介采购", ["媒介采购", "kol 采购", "达人招募", "mcn"]],
    ["用户增长模型", ["增长黑客", "用户增长模型", "aarrr", "留存曲线"]],
    ["A/B 实验", ["a/b", "ab测试", "ab 实验", "实验设计"]],
    ["增长数据平台", ["tableau", "powerbi", "power bi", "神策", "growingio"]],
    ["Python 分析", ["python", "pandas", "爬虫"]],
    ["Axure/原型工具", ["axure", "墨刀", "sketch"]],
    ["动效/三维", ["after effects", "ae动效", "c4d", "blender", "动效设计"]],
    ["手绘插画", ["手绘", "插画", "板绘"]],
    ["H5 开发", ["h5", "小程序开发", "前端开发"]],
    ["英语工作语言", ["英语流利", "英语可作为工作语言", "雅思", "托福", "cet-6", "六级"]]
  ];

  var jd = document.getElementById("jd");
  var run = document.getElementById("run");
  var demo = document.getElementById("demo");
  var result = document.getElementById("result");

  var DEMO = "岗位职责：负责品牌内容运营，策划选题与话题活动，撰写文案；维护社群，提升用户活跃与留存，定期活动复盘与数据统计；配合竞品分析与用户调研，输出用户画像；熟悉小红书、抖音、微博内容风格；会 Figma、剪映，了解 AIGC 工具；有直播、信息流投放经验优先。";

  function norm(t) { return (t || "").toLowerCase(); }

  /* 英文缩写（sql / ps / excel…）要求词边界，避免 MySQL 命中 sql */
  function hitOf(syn, t) {
    var key = norm(syn);
    if (!/^[a-z0-9+#./ -]+$/.test(key)) return t.indexOf(key) >= 0;
    var i = t.indexOf(key);
    while (i >= 0) {
      var before = i === 0 ? "" : t.charAt(i - 1);
      var after = i + key.length >= t.length ? "" : t.charAt(i + key.length);
      if (!/[a-z0-9]/.test(before) && !/[a-z0-9]/.test(after)) return true;
      i = t.indexOf(key, i + 1);
    }
    return false;
  }

  function analyse(text) {
    var t = norm(text);
    var hit = [], gap = [], bars = {};
    HAVE.forEach(function (item) {
      var name = item[0], syn = item[1], cat = item[2];
      var on = syn.some(function (s) { return hitOf(s, t); });
      if (on) {
        hit.push(name);
        bars[cat] = bars[cat] || { hit: 0, total: 0 };
        bars[cat].hit += 1;
      }
    });
    HAVE.forEach(function (item) {
      var cat = item[2];
      bars[cat] = bars[cat] || { hit: 0, total: 0 };
      bars[cat].total += 1;
    });
    GAP.forEach(function (item) {
      var on = item[1].some(function (s) { return hitOf(s, t); });
      if (on) gap.push(item[0]);
    });
    var recognized = hit.length + gap.length;
    var denom = recognized + 2;          /* 2 = 两条清单都没覆盖到、但 JD 通常会写的要求 */
    var score = recognized ? Math.round((hit.length / denom) * 100) : 0;
    return { hit: hit, gap: gap, bars: bars, score: score, recognized: recognized };
  }


  function render(r) {
    result.hidden = false;
    document.getElementById("score").textContent = r.score;

    var order = ["内容", "活动", "研究", "工具", "数据", "AI", "兴趣"];
    var html = "";
    order.forEach(function (cat) {
      var b = r.bars[cat];
      if (!b || !b.total) return;
      var pct = Math.round((b.hit / b.total) * 100);
      html += '<div class="mt__bar"><span>' + cat + "</span>" +
        '<i><b style="width:' + pct + '%"></b></i>' +
        "<em>" + pct + "%</em></div>";
    });
    document.getElementById("bars").innerHTML = html;

    var meta = document.getElementById("meta");
    if (meta) {
      meta.textContent = r.recognized < 3
        ? "只识别到 " + r.recognized + " 个要求，建议把 JD 贴完整再算"
        : "识别到 " + r.recognized + " 个要求：" + r.hit.length + " 个对得上，" + r.gap.length + " 个对不上";
    }
    document.getElementById("hits").innerHTML = r.hit.length
      ? r.hit.map(function (h) { return '<span class="mt__chip">' + h + "</span>"; }).join("")
      : '<span class="mt__empty">没有命中，试试贴得更完整一点。</span>';

    document.getElementById("gaps").innerHTML = r.gap.length
      ? r.gap.map(function (g) { return '<span class="mt__chip mt__chip--gap">' + g + "</span>"; }).join("")
      : '<span class="mt__empty">没有明显缺口。</span>';

    document.getElementById("tip").textContent = r.gap.length
      ? "这些是 JD 提到、我暂时没有直接写进简历的能力。如果是硬门槛，我大概率不合适；如果是加分项，可以面谈时说清楚替代方案。"
      : "JD 里的要求基本都能对上，值得投。";
  }

  run.addEventListener("click", function () { render(analyse(jd.value)); });
  demo.addEventListener("click", function () { jd.value = DEMO; render(analyse(DEMO)); });
})();
</script>
"""

# ---------------- 写文件 ----------------
game_page = page("LeapFate · 胡瑾丹", "extras", game_body, "Unity 2D 小游戏 LeapFate")
pages = {
    "index.html": page("胡瑾丹 · 作品集", "home", home_body, "胡瑾丹的作品集：四个项目与一些别的。"),
    "works.html": page("主要项目 · 胡瑾丹", "works", works_body),
    "matcher.html": page("JD 匹配器 · 胡瑾丹", "tools", matcher_body),
    "work-birthday.html": case_birthday,
    "work-medicine.html": case_medicine,
    "work-journey.html": case_journey,
    "work-campus.html": case_campus,
    "extras.html": page("其他项目 · 胡瑾丹", "extras", extras_body),
    "about.html": page("关于 · 胡瑾丹", "about", about_body),
    "life.html": page("生活 · 胡瑾丹", "life", life_body),
    "contact.html": page("联系 · 胡瑾丹", "contact", contact_body),
    "play-2d.html": game_page,
    "work-research.html": case_research,
    "small-ai.html": page("AI 宣传短片 · 胡瑾丹", "extras", small_ai),
    "small-board.html": page("桌游 · 胡瑾丹", "extras", small_board),
    "small-fan.html": page("ENHYPEN 粉丝站 · 胡瑾丹", "extras", small_fan),
}

ORDER = [
    ("index.html", "首页"),
    ("about.html", "关于我"),
    ("works.html", "主要项目"),
    ("extras.html", "其他项目"),
    ("life.html", "生活"),
    ("contact.html", "联系"),
]
_order_map = {k: i for i, (k, _) in enumerate(ORDER)}

def next_nav(name):
    if name not in _order_map or name == "index.html":
        return ""
    i = _order_map[name]
    nxt, label = ORDER[(i + 1) % len(ORDER)]
    tag = "回到首页" if nxt == "index.html" else "下一页"
    return ('<section class="sec sec--tight"><div class="wrap">'
            '<a class="next-page rv" href="%s"><span class="next-page__hint">%s</span>'
            '<span class="next-page__name">%s<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
            '</a></div></section>') % (nxt, tag, label)

for name, html in pages.items():
    html = html.replace("<!--NEXTNAV-->", next_nav(name))
    io.open(os.path.join(OUT, name), "w", encoding="utf-8").write(html)
    print("%-22s %6d bytes" % (name, len(html.encode("utf-8"))))
