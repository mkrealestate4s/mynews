# -*- coding: utf-8 -*-
"""2026-12-10 #155 세종 엘 수자인 1순위. 수치는 gen_example_155.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "sjl"
DATEK = "2026-12-10"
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
ART = ai_cover.cover_art_html("2026-12-10-sejong-elsujain")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute);font-weight:500">세종스마트시티 · 12월 8일 1순위 결과</div>
  <h1 class="serif gtx" style="margin:12px 0 22px;line-height:1.2">세종 엘 수자인<br>1순위 8대 1</h1>
  <div style="font-size:33px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">84A는 28.40대 1까지</span><br>
    <span class="gtx" style="white-space:nowrap">6개 타입은 2순위로</span></div>
</div>""" + foot()

cards["02-result"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">1순위 1,113가구 모집에</div>
  <div class="bignum gtx" style="margin-top:10px">8,892건</div>
  <div class="bigcap">평균 7.99대 1 (12월 8일 하루)</div>
  <div style="font-size:30px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    전 가구 <b>84㎡ 하나</b>라서 블록·타입에 따라<br>결과가 <b>크게 갈렸다</b>.</div>
</div>""" + foot()

cards["03-compare"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">같은 날인데 경쟁률은 갈렸다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">1순위 경쟁률 (대 1)</div>
""" + hb("엘 수자인 84A", "28.40", 100, hi=True, inside=True) + hb("엘 수자인 평균", "7.99", 28.1) + hb("전국 10월 평균", "5.62", 19.8) + hb("같은 날 사천 단지", "0.10", 0.4) + """
  <div class="note" style="margin-top:14px">※ 전국은 리얼하우스 12개월 이동평균 · 서울은 73.61</div>
</div>""" + foot()

cards["04-price"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">84㎡ 분양가, 6억 초중반~6억8천</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">블록·층에 따라 (발코니 확장 별도)</div>
""" + hb("최고가", "6억8,060만", 100, hi=True, inside=True) + hb("L6 최저", "6억4,100만", 94.2, inside=True) + hb("다른 블록 최저", "6억640만", 89.1, inside=True) + """
  <div class="note" style="margin-top:14px">※ 최고가 기준 계약금 10%면 6,806만원 · 최저가는 공고문 확인</div>
</div>""" + foot()

cards["05-next"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">2순위 다음에 남은 일정</h1>
  <div style="font-size:27px;color:var(--mute)">세종스마트시티 엘 수자인</div>
  <div class="tl">""" + tlrows([
    ("12월 7일", "특별공급", "전체의 절반 가까이 먼저"),
    ("12월 8일", "1순위 7.99대 1", "L6·L7 6개 타입 순위 안 미달"),
    ("12월 9일", "2순위", "결과는 청약홈에서 확인"),
    ("다음", "당첨자 발표·계약", "날짜는 모집공고 확인"),
], pad=16) + """</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">다음 단계 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("타입별 경쟁률", "평균 말고 내 타입 숫자를 청약홈에서"),
    ("분양가 + 선택 품목", "발코니·에어컨 더해 계약금 계산"),
    ("해당지역 거주", "세종 1년 이상 계속 거주인지 확인"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">세종 엘 수자인 청약</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">세종 새 아파트,<br>몇 명이 넣었을까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">1,113집에 8,892명</span><br>
    <span style="white-space:nowrap">집 한 채에 8명꼴</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">몇 명 · 비교 · 가격 · 볼 것</div>
</div>""" + foot()

insta["02-people"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"다 똑같이 인기였어요?"</div>
    <div class="a gtx">아니요, 갈렸어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    제일 인기 평면은 <b>한 채에 28명</b>,
    몇몇 평면은 <b>1순위에서 다 안 찼어요</b>.</div>
</div>""" + foot()

insta["03-compare"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">같은 날 다른 동네는요</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">집 한 채에 넣은 사람 수</div>
""" + hb("세종 인기 평면", "28명", 100, hi=True, inside=True) + hb("세종 전체", "8명", 28.1) + hb("경남 사천 단지", "0.1명", 0.4) + """
  <div class="note" style="margin-top:14px">사천은 열 채에 한 명꼴이었어요</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"얼마 있어야 해요?"</div>
    <div class="a gtx">계약 때 약 6,800만원.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    84㎡ 가장 비싼 집 <b><span style="white-space:nowrap">6억8,060만원</span></b>의 10%예요.
    발코니·에어컨은 <b>따로</b> 들어요.</div>
</div>""" + foot()

insta["05-local"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"세종 안 살아도 돼요?"</div>
    <div class="a gtx">돼요, 순서가 달라요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세종에 <b>1년 이상</b> 산 사람을 먼저 뽑고,
    남은 몫을 <b>다른 지역</b>과 함께 나눠요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">청약 넣기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내 평면 경쟁률", "평균 말고 내가 넣을 평면을 봐요"),
    ("계약금 + 옵션", "발코니·에어컨까지 더해 봐요"),
    ("우리 집 주소", "세종 1년 이상 살았는지 봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
