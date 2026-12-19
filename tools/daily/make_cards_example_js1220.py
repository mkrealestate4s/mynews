# -*- coding: utf-8 -*-
"""2026-12-18 #164 토지거래허가구역 연장. 수치는 gen164.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "js1220"
DATEK = "2026-12-20"
COLCSS = """
.flow{display:flex;flex-direction:column;align-items:stretch}
.fbox{background:var(--panel);border:1px solid var(--line);border-radius:18px;
  padding:22px 32px;display:flex;align-items:center;gap:24px}
.fbox .n{font-weight:900;font-size:36px;flex:none}
.fbox .t{font-size:31px;font-weight:700}
.fbox .s{font-size:24px;color:var(--mute);font-weight:400;word-break:keep-all}
.note{font-size:23px;color:var(--mute);word-break:keep-all}
.duo{display:flex;gap:22px;margin-top:26px}
.duo .box{flex:1;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:30px 32px}
.duo .dl{font-size:26px;color:var(--mute);margin-bottom:10px}
.duo .dv{font-weight:900;font-size:56px;line-height:1.1;white-space:nowrap}
.duo .ds{font-size:23px;color:var(--mute);margin-top:14px;line-height:1.5;word-break:keep-all}
.bignum{font-weight:900;font-size:140px;line-height:1.02;white-space:nowrap}
.bigcap{font-size:30px;color:var(--body);margin-top:16px;word-break:keep-all}
.hb{margin-bottom:11px}
.hb .hl{font-size:25px;font-weight:700;margin-bottom:4px;color:var(--body)}
.hb .ht{background:var(--rail);border:1px solid var(--line);border-radius:8px;
  height:46px;position:relative;overflow:hidden}
.hb .hf{position:absolute;left:0;top:0;bottom:0;width:var(--w);background:var(--fillgray)}
.hb .hf.hi{background:var(--grad)}
.hb .hv{position:absolute;top:50%;transform:translateY(-50%);left:calc(var(--w) + 16px);
  font-size:27px;font-weight:900;white-space:nowrap}
.hb .hv.ins{left:20px;color:var(--onfill)}
.tl{display:flex;flex-direction:column;gap:0;margin-top:22px}
.tl .r{display:flex;align-items:flex-start;gap:22px;padding:18px 0;
  border-bottom:1px solid var(--line)}
.tl .r:last-child{border-bottom:0}
.tl .r .y{font-size:29px;font-weight:900;color:var(--accent);flex:none;width:200px}
.tl .r .d{font-size:30px;font-weight:700}
.tl .r .s{font-size:24px;color:var(--mute);font-weight:400;margin-top:4px;word-break:keep-all}
.qbox{background:var(--panel);border:1px solid var(--line);border-radius:18px;
  padding:30px 34px;margin-top:24px}
.qbox .q{font-size:34px;font-weight:700;color:var(--mute);margin-bottom:12px}
.hb .hf:not(.hi) + .hv.ins{color:var(--ink)}
.qbox .a{font-size:44px;font-weight:900;line-height:1.35;word-break:keep-all}
"""


def top(pnum):
    return ('<div class="top"><div class="eyebrow">{{EYEBROW}}</div>'
            f'<div class="pnum">{pnum} / {TOTAL}</div></div>')


def foot():
    return ('<div class="footwrap"><div class="trace"></div><div class="foot">'
            '<span>{{BRAND}}</span>'
            f'<span>데이터 기준일 {DATEK}</span></div></div>')


def hb(label, value, pct, hi=False, inside=False):
    return (f'<div class="hb"><div class="hl">{label}</div>'
            f'<div class="ht"><div class="hf{" hi" if hi else ""}" style="--w:{pct}%"></div>'
            f'<div class="hv{" ins" if inside else ""}{" gtx" if hi and not inside else ""}"'
            f' style="--w:{pct}%">{value}</div></div></div>')


def tlrows(rows, pad=15):
    return "".join(
        f'<div class="r" style="padding:{pad}px 0"><span class="y">{y}</span>'
        f'<div><div class="d">{d}</div><div class="s">{s}</div></div></div>' for y, d, s in rows)


def checks(items, fs=25):
    return "".join(
        f'<div class="fbox" style="align-items:flex-start;padding:24px 32px">'
        f'<span class="n gtx" style="font-size:34px;line-height:1.4">{i:02d}</span>'
        f'<div><div class="t" style="margin-bottom:6px">{t}</div>'
        f'<div style="font-size:{fs}px;color:var(--mute);word-break:keep-all">{d}</div></div></div>'
        for i, (t, d) in enumerate(items, start=1))




cards = {}
import os
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-20-seoul-jeonse-listings-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-20-seoul-jeonse-listings") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 15일 기준 · 아실 집계</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">서울 전세 매물<br>2년 새 30% 줄었다</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">2만2,923건 · 올해 전셋값 +9.78%</span><br>
    <span style="white-space:nowrap">집값은 내리는데 전세는 오른다</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">매물 · 포레온 · 상승률 · 갱신 · 체크</div>
</div>""" + foot()

cards["02-listings"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:6px">서울 전세 매물, 2년 새 30% 줄었다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:8px">서울 아파트 전세 매물 (아실)</div>
  <div class="bignum gtx" style="margin-top:18px;font-size:130px">2만2,923건</div>
  <div class="bigcap">12월 15일 기준 · 2년 전보다 <b style="white-space:nowrap">약 30% 적다</b></div>
  <div class="duo">
    <div class="box"><div class="dl">11월 매물</div><div class="dv gtx">−17.2%</div><div class="ds">1년 전 대비, 2만1,929건</div></div>
    <div class="box"><div class="dl">외곽 구</div><div class="dv gtx">절반↓</div><div class="ds">금천·동대문·도봉·구로, 1년 새</div></div>
  </div>
  <div class="note" style="margin-top:16px">※ 뉴스1·서울경제 보도, 집계 시점이 달라 직접 비교는 주의</div>
</div>""" + foot()

cards["03-forest"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">포레온 84㎡, 9억에서 16억원대로</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">올림픽파크 포레온 전세 보증금 (억원)</div>
""" + hb("59㎡ · 2024년 입주", "6억 안팎", 36.4, inside=True) + hb("59㎡ · 2026년 11월", "13억", 78.8, inside=True) + hb("84㎡ · 2024년 입주", "9억 안팎", 54.5, inside=True) + hb("84㎡ · 2026년 11월 17일", "16억5,000만", 100, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">84㎡ 2년 새 <b class="gtx" style="white-space:nowrap">+7억원대</b></div>
  <div class="note" style="margin-top:12px">※ 뉴스1·서울경제 보도, 실거래가 공개시스템 기준</div>
</div>""" + foot()

cards["04-rate"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">올해 서울 전셋값, 작년의 3배</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">서울 아파트 전셋값 누적 상승률 (%)</div>
""" + hb("올해", "+9.78", 100, hi=True, inside=True) + hb("작년 같은 기간", "+3.21", 32.8) + """
  <div class="qbox">
    <div class="q">5억 전세라면</div>
    <div class="a gtx">올해만 약 4,890만원</div>
  </div>
  <div class="note" style="margin-top:14px">※ 한국부동산원 누적치(뉴스1 보도) · 5억 × 9.78%</div>
</div>""" + foot()

cards["05-renew"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">갱신이냐 새 계약이냐, 값이 갈린다</h1>
  <div class="tl">""" + tlrows([
    ("46.5%", "올해 전월세 중 갱신", "두 건 중 한 건 가까이가 눌러앉았다"),
    ("5%", "갱신 때 인상 상한", "계약갱신청구권 1회 · 5억이면 2,500만원"),
    ("7.7억", "포레온 신규·갱신 차이", "같은 단지, 새 계약이 훨씬 비싸다"),
]) + """</div>
  <div class="note" style="margin-top:18px">※ 집주인 실거주 땐 갱신이 거절될 수 있다</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">서울 전세 구하기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("갱신권 남았나", "첫 계약이면 한 번, 인상은 5% 안"),
    ("전세가율", "매매가 대비 보증금이 너무 높지 않은지"),
    ("만료 6개월 전", "집주인 실거주 계획부터 물어 두기"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">서울 전세, 왜 이렇게 없을까</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">서울 전세 매물<br>2년 새 30% 줄었어요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">집값은 내리는데</span><br>
    <span style="white-space:nowrap">전셋값은 계속 올라요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마나 · 어디가 · 내 계약은</div>
</div>""" + foot()

insta["02-few"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"전세 매물이 진짜 없어요?"</div>
    <div class="a gtx">2년 전 100채였다면 지금 70채예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    서울 아파트 전세 매물은 12월 15일 <b>2만2,923건</b>.
    금천·도봉 같은 곳은 1년 새 절반 넘게 사라졌어요.</div>
</div>""" + foot()

insta["03-new"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">둔촌 올림픽파크 포레온 84㎡ 전세</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">9억 → 16억</div>
  <div class="bigcap">입주하고 딱 2년 만이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    입주 때는 전세가 한꺼번에 나와 쌌는데,
    2년 뒤 계약이 끝나자 값이 <b>시세대로</b> 붙었어요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">올해 초 5억 전세였다면</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">+4,890만원</div>
  <div class="bigcap">서울 평균만큼 올랐을 때</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해 서울 전셋값은 <b>9.78%</b> 올랐어요.
    작년 같은 때보다 3배 빨라요.</div>
</div>""" + foot()

insta["05-renew"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"지금 집에 그냥 더 살 수 있어요?"</div>
    <div class="a gtx">첫 계약이면 한 번은 돼요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    갱신하면 보증금은 <b>5%까지만</b> 올라요. 5억이면 2,500만원.
    다만 집주인이 들어와 산다고 하면 거절될 수 있어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전셋집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("갱신 기회 확인", "지금 계약이 첫 계약인지 보기"),
    ("집값 대비 보증금", "너무 높으면 돌려받기 어려워요"),
    ("만료 6개월 전", "집주인 계획 먼저 물어보기"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
