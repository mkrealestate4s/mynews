# -*- coding: utf-8 -*-
"""2026-12-22 #167 하안주공12단지 GS건설. 수치는 gen_167.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "h12"
DATEK = "2026-12-22"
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
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-22-hanan12-gs-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-22-hanan12-gs") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 20일 전체회의 · 광명 하안동</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">하안주공12단지<br>시공사는 GS건설</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">공사비 1조3,781억 · 최고 49층</span><br>
    <span style="white-space:nowrap">하안주공 세 번째 시공사 선정</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">규모 · 가구 · 공사비 · 남은 단계 · 체크</div>
</div>""" + foot()

cards["02-size"] = top("02") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">하안주공12단지, 숫자 셋으로 보면</h1>
  <div style="font-size:30px;color:var(--mute)">공사비</div>
  <div class="bignum gtx" style="font-size:120px">1조3,781억</div>
  <div class="duo">
    <div class="box"><div class="dl">계획 가구</div><div class="dv gtx">3,101</div><div class="ds">앞선 보도 3,354가구</div></div>
    <div class="box"><div class="dl">최고 층수</div><div class="dv gtx">49층</div><div class="ds">지하 4층 · 13개 동</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ GS건설 공시(12/21) · 계획 숫자는 확정 전</div>
</div>""" + foot()

cards["03-homes"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">하안주공 세 곳, 3,000가구 안팎</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">시공사를 정한 단지별 계획 가구</div>
""" + hb("6·7단지 · IPARK현산", "3,240", 100, inside=True) + hb("12단지 · GS건설", "3,101", 95.7, hi=True, inside=True) + hb("5단지 · 한화", "2,886", 89.1, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">12단지 가구당 공사비</div><div class="dv gtx">약 4.4억</div><div class="ds">6·7단지 3.6억 · 5단지 3.7억</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 공사비 ÷ 계획 가구 · 분담금 아님</div>
</div>""" + foot()

cards["04-cost"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">공사비, 입찰 때보다 9.2% 늘었다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">하안주공12단지 공사비 (원)</div>
""" + hb("이번 선정 · GS건설 공시", "1조3,781억", 100, hi=True, inside=True) + hb("앞선 보도 · 예정 공사비", "1조2,622억", 91.6, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">늘어난 금액</div><div class="dv gtx">1,159억</div><div class="ds">가구수는 3,354 → 3,101</div></div>
    <div class="box"><div class="dl">입찰 예정가</div><div class="dv gtx">790만</div><div class="ds">3.3㎡당 · 부가세 별도</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 늘어난 이유는 아직 공개되지 않음</div>
</div>""" + foot()

cards["05-next"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">하안주공12단지, 착공은 아직</h1>
  <div class="tl">""" + tlrows([
    ("12월 20일", "시공사 GS건설 선정", "토지등소유자 전체회의 · 하나자산신탁"),
    ("다음", "본계약", "3.3㎡당 단가 · 물가 반영 조건"),
    ("2027년", "사업시행인가", "설계 · 가구수가 여기서 굳는다"),
    ("2028년", "관리처분인가", "분담금이 숫자로 나온다"),
    ("2030년", "착공", "하안주공 전체 계획 · 확정 아님"),
], pad=13) + """</div>
  <div class="note" style="margin-top:14px">※ 아시아경제(2025년 9월) 하안주공 전체 일정 계획</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">하안주공 소유자가 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("본계약 공사비", "1조3,781억은 선정 시점 금액, 단가는 본계약에서"),
    ("가구수는 확정 전", "3,101가구 · 49층은 사업시행인가에서 굳는다"),
    ("다음 단계 일정", "사업시행자 공지와 광명시 고시로 확인"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">광명 하안동에 무슨 일이</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">하안주공12단지<br>GS건설이 짓는다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">최고 49층 · 3,101가구 계획</span><br>
    <span style="white-space:nowrap">하안주공에서 세 번째</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마 · 언제 · 주의할 점</div>
</div>""" + foot()

insta["02-what"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"시공사가 정해지면 뭐가 달라져요?"</div>
    <div class="a gtx">설계를 그리고 인가를 받을 수 있어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    12월 20일 소유자 회의에서 <b>GS건설</b>로 정했어요.
    5단지(한화), 6·7단지(아이파크)에 이어 세 번째예요.</div>
</div>""" + foot()

insta["03-money"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">짓는 데 드는 돈</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">1조3,781억</div>
  <div class="bigcap">한 집으로 나누면 약 4억4,400만원</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    옆 단지들보다 한 집에 <b>7,000만원쯤</b> 더 들어요.
    더 높게 짓는 계획이라서일 수 있어요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 집주인이 4억 넘게 내요?"</div>
    <div class="a gtx">아니에요. 그건 건설사가 받는 돈이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    새로 파는 집 값이 빠지고 이자·수수료가 더해져요.
    실제 낼 돈은 <b>2028년쯤</b> 숫자로 나와요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">공사 시작은 언제?</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">2030년</div>
  <div class="bigcap">하안주공 전체 계획 기준이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    허가가 늦어지면 더 밀릴 수 있어요.
    지금은 <b>출발선</b>에 선 셈이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">하안동 집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("단지마다 단계가 달라요", "시공사 정한 곳은 5 · 6·7 · 12단지"),
    ("사고팔 때 제한 확인", "사업시행자와 광명시에 직접"),
    ("가구수는 아직 계획", "허가 과정에서 바뀔 수 있어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
