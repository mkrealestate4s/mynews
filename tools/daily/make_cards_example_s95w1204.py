# -*- coding: utf-8 -*-
"""2026-12-04 #148 서울 아파트값 95주 만에 하락, 전셋값은 95주째 상승. 수치는 gen148.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "s95w"
DATEK = "2026-12-04"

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

cards["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">부동산원 11월 다섯째 주 · 12월 3일 발표</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">집값은 내렸고,<br>전세는 또 올랐다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    서울 매매 <span class="gtx" style="white-space:nowrap">−0.01%</span> · 95주 만에 하락<br>
    서울 전세 <span class="gtx" style="white-space:nowrap">+0.09%</span> · 95주째 상승</div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">날짜 · 강남3구 · 외곽 · 전세 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">12월에 볼 날짜 3개</h1>
  <div style="font-size:27px;color:var(--mute)">서울 아파트값 달력</div>
  <div class="tl">""" + tlrows([
    ("12월 10일", "부동산원 다음 주간 발표", "하락이 두 주째로 이어지는지"),
    ("12월 31일", "토지거래허가구역 기한", "국토부, 연장 여부 검토 중"),
    ("1월 1일", "비거주 1주택자 전세대출 제한", "2027년 시행 · 세입자 쪽 변수"),
], pad=18) + """</div>
  <div class="note" style="margin-top:12px">※ 12월 10일은 매주 목요일 발표 관행 기준 예정일</div>
</div>""" + foot()

cards["03-gangnam"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">강남3구가 하락을 이끌었다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">11월 다섯째 주 아파트값 하락률 (%)</div>
""" + hb("송파", "−0.57", 100, hi=True, inside=True) + hb("강남", "−0.35", 61.4, inside=True) + hb("서초", "−0.28", 49.1, inside=True) + """
  <div class="bigcap" style="margin-top:20px">20억 아파트면 <b class="gtx" style="font-size:44px;white-space:nowrap">한 주 1,140만원</b></div>
  <div class="note" style="margin-top:14px">※ 20억 × 0.57% · 주간 지수는 표본 기준이라 개별 단지와 다를 수 있다</div>
</div>""" + foot()

cards["04-outer"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">같은 주, 성북구 아파트값</div>
  <div class="bignum gtx" style="margin-top:10px">+0.20%</div>
  <div class="bigcap">아직 오르지만 전주 +0.33%에서 줄었다</div>
  <div class="duo">
    <div class="box"><div class="dl">노원</div><div class="dv">+0.21%</div><div class="ds">전주 +0.27%</div></div>
    <div class="box"><div class="dl">중랑</div><div class="dv gtx">+0.20%</div><div class="ds">외곽 상승은 이어진다</div></div>
  </div>
</div>""" + foot()

cards["05-jeonse"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">전셋값은 95주째 올랐다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">11월 다섯째 주 아파트 전셋값 변동률 (%)</div>
""" + hb("성북", "+0.24", 100, hi=True, inside=True) + hb("도봉", "+0.23", 95.8, hi=True, inside=True) + hb("금천", "+0.21", 87.5, hi=True, inside=True) + hb("서울 평균", "+0.09", 37.5, inside=True) + """
  <div class="bigcap" style="margin-top:18px">올해 서울 전세 <b class="gtx" style="font-size:44px;white-space:nowrap">+9.68%</b> · 매매 +8.91%</div>
  <div class="note" style="margin-top:12px">※ 한국부동산원 11월 30일 기준 · 올해 누적은 서울경제 12월 3일 보도</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">집 보러 가기 전, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("구 단위 숫자", "서울 평균은 강남 하락과 외곽 상승을 합친 값"),
    ("대출 한도 구간", "15억 이하 6억 · 25억 초과 2억"),
    ("12월 날짜", "10일 주간 발표 · 31일 토허 기한"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">이번 주 서울 아파트값</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">집값은 내렸는데<br>전세는 올랐다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">집값 95주 만에 처음 ↓</span><br>
    <span style="white-space:nowrap">전세 95주째 계속 ↑</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">어디가 · 얼마나 · 전세 · 볼 것</div>
</div>""" + foot()

insta["02-where"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"어디가 내렸어요?"</div>
    <div class="a gtx">송파·강남·서초가 가장 많이 내렸어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    송파는 <b>4주째 내리는 폭이 커졌어요.</b>
    마포 같은 한강변도 내리기 시작했어요.</div>
</div>""" + foot()

insta["03-howmuch"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">송파에서 20억 집이면</div>
  <div class="bignum gtx" style="margin-top:10px">−1,140만</div>
  <div class="bigcap">한 주에 이만큼 내렸어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    노원·성북은 <b>아직 오르지만</b>
    오르는 폭이 지난주보다 줄었어요.</div>
</div>""" + foot()

insta["04-jeonse"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 전세도 싸져요?"</div>
    <div class="a gtx">아니요, 전세는 95주째 올랐어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해는 전세가 <b>집값보다 더</b> 올랐어요.
    성북·도봉·금천이 가장 많이 올랐어요.</div>
</div>""" + foot()

insta["05-year"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">성북에서 5억 전세였다면</div>
  <div class="bignum gtx" style="margin-top:10px">+8,600만</div>
  <div class="bigcap">올해만 이만큼 올랐어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    성북 전세는 올해 <b>17.2%</b>,
    서울 평균은 9.68% 올랐어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 동네 숫자", "서울 평균과 따로 봐요"),
    ("내가 빌릴 수 있는 돈", "집값 구간마다 달라요"),
    ("12월 10일", "다음 주 숫자가 나와요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
