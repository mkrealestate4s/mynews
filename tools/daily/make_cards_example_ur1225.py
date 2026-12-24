# -*- coding: utf-8 -*-
"""2026-12-25 #170 보편형 공공임대. 수치는 gen_example_169.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "ur25"
DATEK = "2026-12-25"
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
ART = (BASE / "art/2026-12-25-universal-rental-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-25-universal-rental") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">2027 경제정책방향 · 12월 22일 발표</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">보편형 공공임대<br>신청은 아직</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">맞벌이 신혼 월 1,026만원까지</span><br>
    <span style="white-space:nowrap">시행령 바뀌어야 공고</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">소득 · 맞벌이 · 임대료 · 빈집 · 체크</div>
</div>""" + foot()

cards["02-income"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">소득 기준, 150%에서 200%로</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">기준중위소득 대비 소득 상한</div>
""" + hb("보편형 공공임대", "200%", 100, hi=True, inside=True) + hb("통합공공임대", "150%", 75, inside=True) + hb("9월 검토안", "150%", 75, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">자산 기준</div><div class="dv gtx">5억1,000만</div><div class="ds">소득 4분위 평균 자산</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 12/22 발표 기준 · 시행령 개정 전</div>
</div>""" + foot()

cards["03-couple"] = top("03") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">맞벌이 신혼부부, 월 이만큼까지</h1>
  <div style="font-size:30px;color:var(--mute)">월소득 상한 (혼인 7년 이내)</div>
  <div class="bignum gtx" style="font-size:130px">1,026만</div>
  <div class="duo">
    <div class="box"><div class="dl">연으로 환산</div><div class="dv">1.23억</div><div class="ds">월 1,026만원 × 12</div></div>
    <div class="box"><div class="dl">계산 방식</div><div class="dv gtx">2배</div><div class="ds">1인 가구 기준의 2배</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 결혼 페널티 손질 · 소득 산정은 공고로 확인</div>
</div>""" + foot()

cards["04-rent"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">임대료 시세 80~90%, 최장 20년</h1>
  <div class="tl">""" + tlrows([
    ("임대료", "시세의 80~90%", "소득에 따라 정해짐"),
    ("자녀 가구", "5%p 더 낮게", "미성년 자녀가 있으면 75~85%"),
    ("기본", "8년 거주", "자녀 1명당 4년 연장"),
    ("자녀 3명", "최장 20년", "민간 전세 갱신은 최대 4년"),
], pad=16) + """</div>
  <div class="note" style="margin-top:14px">※ 입주자는 추첨 기본 · 청년 50% 이상 우선</div>
</div>""" + foot()

cards["05-empty"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">빈 공공임대는 기준 없이</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">3개월 넘게 비어 있는 공공임대 (가구)</div>
""" + hb("전국", "5만7,000", 100, hi=True, inside=True) + hb("수도권", "2만1,000", 36.8) + """
  <div class="duo">
    <div class="box"><div class="dl">소득 · 자산 기준</div><div class="dv gtx">한시 면제</div><div class="ds">기간 · 단지는 공고로 확인</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ LH · SH 추가모집 공고 목록에서 확인</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">보편형 공공임대 기다리며 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("아직 공고 없음", "12월 22일 발표는 계획 · 미리 접수 광고는 의심"),
    ("가구 소득 · 자산", "맞벌이 신혼 월 1,026만원 · 자산 5억1,000만원"),
    ("지금 열린 공고", "행복주택 · 신혼희망타운 · 빈집 추가모집"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">맞벌이도 공공임대, 진짜일까</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">보편형 공공임대<br>지금 넣을 수 있을까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">부부 합쳐 월 1,026만원까지</span><br>
    <span style="white-space:nowrap">아직 공고는 없어요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 얼마 · 언제</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리 부부도 돼요?"</div>
    <div class="a gtx">결혼 7년 안이면 월 1,026만원까지요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    각자 월 500만원쯤 버는 맞벌이도 <b>들어갈 수 있게</b> 바꾼대요.
    가진 재산은 5억1,000만원 아래여야 해요.</div>
</div>""" + foot()

insta["03-rent"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">전세 3억짜리 동네라면</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">2.4~2.7억</div>
  <div class="bigcap">주변 값의 80~90%로 살아요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    아이가 있으면 <b>조금 더</b> 싸져요.</div>
</div>""" + foot()

insta["04-years"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">얼마나 살 수 있어요?</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">20년</div>
  <div class="bigcap">아이 셋이면 가장 길게</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    기본 8년에 <b>아이 한 명마다 4년</b>씩 늘어나요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 지금 신청하면 돼요?"</div>
    <div class="a gtx">아직이에요. 법을 고친 뒤에 공고가 나와요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    대신 3개월 넘게 빈 공공임대는 <b>조건 없이</b> 열어 준대요.
    전국에 5만7,000집이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">기다리는 동안 할 일</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("미리 접수 광고는 의심", "아직 공고 자체가 없어요"),
    ("우리 집 소득 적어 두기", "부부 합산 월소득이랑 재산"),
    ("지금 열린 공고 보기", "행복주택 · 빈집 추가모집은 지금 받아요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
