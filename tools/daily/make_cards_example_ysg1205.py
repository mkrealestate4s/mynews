# -*- coding: utf-8 -*-
"""2026-12-05 #149 여의도 재건축, 삼익 오늘·은하 내일 시공사 선정 회의. 수치는 gen149.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "ysg1205"
DATEK = "2026-12-05"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">여의도 재건축 · 시공사 선정 전체회의</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">삼익은 오늘,<br>은하는 내일</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    두 단지 공사비 <span class="gtx" style="white-space:nowrap">1조653억</span><br>
    두 번 다 <span style="white-space:nowrap">GS건설 한 곳만</span> 왔다</div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">달력 · 공사비 · 여의도 지도 · 진주 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">여의도 재건축 12월 달력</h1>
  <div style="font-size:27px;color:var(--mute)">영등포구 여의도동</div>
  <div class="tl">""" + tlrows([
    ("12월 5일", "삼익 토지등소유자 전체회의", "시공사 선정 안건 · 사업시행자 한국토지신탁"),
    ("12월 6일", "은하 토지등소유자 전체회의", "같은 GS건설 단독 · 하나자산신탁"),
    ("2차 공고", "진주아파트 시공사 재입찰", "11월 30일 1차 유찰 · 공고일 미정"),
], pad=18) + """</div>
  <div class="note" style="margin-top:12px">※ 파이낸셜뉴스 11/30 · 대한경제 12/3 보도 기준</div>
</div>""" + foot()

cards["03-cost"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">두 단지 공사비 1조653억원</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">예정 공사비 (억원)</div>
""" + hb("은하 · 최고 49층 672가구", "약 5,373억", 100, hi=True, inside=True) + hb("삼익 · 최고 56층 630가구", "약 5,280억", 98.3, inside=True) + """
  <div class="bigcap" style="margin-top:20px">3.3㎡당 <b class="gtx" style="font-size:44px;white-space:nowrap">1,050만원</b> · 두 단지 같다</div>
  <div class="note" style="margin-top:14px">※ 입찰공고 보도 기준 · 가구 수는 심의 단계마다 바뀔 수 있는 계획치</div>
</div>""" + foot()

cards["04-map"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">여의도 재건축 17곳 중</div>
  <div class="bignum gtx" style="margin-top:10px">10곳</div>
  <div class="bigcap">시공사를 정했거나 정하는 중</div>
  <div class="duo">
    <div class="box"><div class="dl">확정</div><div class="dv gtx">7곳</div><div class="ds">시범·대교 등은 삼성물산</div></div>
    <div class="box"><div class="dl">절차 진행</div><div class="dv">3곳</div><div class="ds">삼익·은하·진주</div></div>
  </div>
  <div class="note" style="margin-top:16px">※ 파이낸셜뉴스 11월 30일 집계</div>
</div>""" + foot()

cards["05-jinju"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">진주아파트, 한 곳만 왔다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:10px">11월 30일 입찰 마감 · DL이앤씨 단독 → 유찰</div>
  <div class="duo">
    <div class="box"><div class="dl">지금</div><div class="dv">380가구</div><div class="ds">지금 단지</div></div>
    <div class="box"><div class="dl">계획</div><div class="dv gtx">602가구</div><div class="ds">최고 57층</div></div>
  </div>
  <div class="bigcap" style="margin-top:22px">3.3㎡당 <b class="gtx" style="font-size:44px;white-space:nowrap">1,260만원</b> · 삼익·은하보다 210만원 높다</div>
  <div class="note" style="margin-top:12px">※ 조합은 2차 입찰 공고 예정 · 당초 1월 말 총회 목표</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">여의도 보러 가기 전, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("회의 결과", "가결 전까지는 선정이 아니다 · 신탁사 공지 확인"),
    ("거래 제한", "지위 승계는 단계마다 다르다 · 구청·정비사업 정보몽땅"),
    ("계획 가구 수", "630·672·602가구는 바뀔 수 있는 계획치"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">이번 주말 여의도 재건축</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">삼익은 오늘,<br>은하는 내일</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">지을 건설사를 정하는 날</span><br>
    <span style="white-space:nowrap">두 번 다 한 곳만 왔어요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 얼마 · 여의도 · 볼 것</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"언제 정해져요?"</div>
    <div class="a gtx">삼익은 12월 5일, 은하는 6일이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    두 단지는 <b>길 하나 사이 이웃</b>이에요.
    한 건설사가 같이 짓는 쪽으로 가고 있어요.</div>
</div>""" + foot()

insta["03-cost"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">두 단지를 새로 짓는 데 드는 돈</div>
  <div class="bignum gtx" style="margin-top:10px">1조653억</div>
  <div class="bigcap">은하 5,373억 · 삼익 5,280억</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    다 지으면 <b>삼익 630가구, 은하 672가구</b>예요.
    아직 바뀔 수 있는 계획이에요.</div>
</div>""" + foot()

insta["04-yeouido"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"여의도 다른 단지는요?"</div>
    <div class="a gtx">17곳 중 10곳이 건설사를 정했거나 정하는 중이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    가장 큰 <b>시범아파트</b>는 11월에 정했어요.
    대부분 건설사가 <b>한 곳씩만</b> 왔어요.</div>
</div>""" + foot()

insta["05-jinju"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">진주아파트는 다시 해요</div>
  <div class="bignum gtx" style="margin-top:10px">1곳만</div>
  <div class="bigcap">11월 30일 입찰에 한 건설사만 왔어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금 380가구를 <b>57층 602가구</b>로
    다시 짓는 계획이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("회의 결과", "가결돼야 진짜 정해진 거예요"),
    ("사도 되는 단계인지", "재건축은 단계마다 달라요"),
    ("가구 수", "아직 바뀔 수 있어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
