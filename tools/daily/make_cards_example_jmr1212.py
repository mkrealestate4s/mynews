# -*- coding: utf-8 -*-
"""2026-12-12 #157 잠실 장미 재건축. 수치는 gen_157.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jmr"
DATEK = "2026-12-12"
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
ART = ai_cover.cover_art_html("2026-12-12-jamsil-jangmi")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute);font-weight:500">송파 장미1·2·3차 · 12월 11일 입찰공고</div>
  <h1 class="serif gtx" style="margin:12px 0 22px;line-height:1.2">잠실 장미 재건축<br>시공사 입찰공고</h1>
  <div style="font-size:33px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">3,522가구 → 5,129가구</span><br>
    <span class="gtx" style="white-space:nowrap">선정 총회는 내년 4월 24일(계획)</span></div>
</div>""" + foot()

cards["02-calendar"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">송파 재건축, 날짜로 보면</h1>
  <div style="font-size:27px;color:var(--mute)">보도 기준 · 조합 계획은 바뀔 수 있다</div>
  <div class="tl">""" + tlrows([
    ("12월 11일", "장미 시공사 입찰공고", "현대건설 출근길 출사표"),
    ("12월 중", "장미 1차 현장설명회", "조합 계획 · 날짜는 공고문에서"),
    ("내년 상반기", "오금현대 2차 입찰", "11/25 삼성물산 단독 응찰로 유찰"),
    ("내년 4월 24일", "장미 시공사 선정 총회", "조합 계획"),
], pad=16) + """</div>
</div>""" + foot()

cards["03-size"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3,522가구가 5,129가구로</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">잠실 재건축 두 단지 가구 수</div>
""" + hb("장미 지금", "3,522가구", 54.9) + hb("장미 계획 (최고 49층)", "5,129가구", 80, hi=True) + hb("주공5단지 계획 (최고 65층)", "6,411가구", 100, inside=True) + """
  <div class="note" style="margin-top:14px">※ 장미 계획은 통합심의 전이라 바뀔 수 있다 (4,800 → 5,105 → 5,129)</div>
</div>""" + foot()

cards["04-who"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"시공사는 어디가 돼요?"</div>
    <div class="a gtx">아직 미정.</div>
  </div>
  <div style="font-size:30px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    <b>현대건설</b>이 공고 당일 먼저 출사표를 냈다.<br>삼성물산·GS·롯데는 <b>관심 보도</b>뿐이다.<br>두 곳 이상 입찰해야 <b>경쟁</b>이 성립한다.</div>
</div>""" + foot()

cards["05-price"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">송파 −0.58%, 서울 최대 낙폭</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">12월 첫째 주 아파트값 변동률</div>
""" + hb("송파", "−0.58%", 100, hi=True, inside=True) + hb("강남", "−0.38%", 65.5) + hb("서초", "−0.23%", 39.7) + hb("서울 전체", "−0.05%", 8.6) + """
  <div class="note" style="margin-top:14px">※ 한국부동산원 12월 7일 기준 · 20억 아파트면 한 주 약 1,160만원</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">잠실 장미, 지금 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공고문 원문", "현설 날짜·입찰 마감·예정 공사비는 정보몽땅에서"),
    ("현설 참석 건설사 수", "두 곳 이상 입찰해야 경쟁이 성립한다"),
    ("계획은 확정 전", "5,129가구·4월 총회는 바뀔 수 있다"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">잠실 장미 재건축 소식</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">잠실 장미,<br>건설사 고르기 시작</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">12월 11일 모집 공고가 났고</span><br>
    <span style="white-space:nowrap">정하는 날은 내년 4월이에요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 얼마나 · 누가 · 집값</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">언제 뭐가 있어요?</h1>
  <div style="font-size:27px;color:var(--mute)">조합 계획이라 바뀔 수 있어요</div>
  <div class="tl">""" + tlrows([
    ("12월 11일", "건설사 모집 공고", "오늘부터 절차 시작"),
    ("12월 중", "건설사 설명회", "몇 곳이 오는지 보세요"),
    ("내년 4월 24일", "건설사 정하는 날", "조합원 투표"),
], pad=18) + """</div>
</div>""" + foot()

insta["03-size"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">얼마나 커져요?</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">집 100채가 146채쯤으로</div>
""" + hb("지금", "3,522가구", 54.9) + hb("다시 지으면", "5,129가구", 80, hi=True) + hb("옆 주공5단지", "6,411가구", 100, inside=True) + """
  <div class="note" style="margin-top:14px">가장 높은 동은 49층 계획이에요</div>
</div>""" + foot()

insta["04-who"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"어느 건설사가 지어요?"</div>
    <div class="a gtx">아직 몰라요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    <b>현대건설</b>이 먼저 손을 들었어요.
    두 곳 이상 들어와야 <b>조건을 비교</b>할 수 있어요.</div>
</div>""" + foot()

insta["05-price"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"요즘 송파 집값은요?"</div>
    <div class="a gtx">서울에서 제일 많이 내렸어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    12월 첫째 주 <b>0.58%</b> 내렸어요.
    20억 아파트면 한 주에 <b style="white-space:nowrap">약 1,160만원</b>이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">잠실 임장 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("숫자는 계획이에요", "가구 수·날짜는 바뀔 수 있어요"),
    ("설명회 참석 건설사", "몇 곳 왔는지 뉴스로 봐요"),
    ("사고팔기 조건", "조합·구청에 먼저 물어봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
