# -*- coding: utf-8 -*-
"""2026-12-01 #144 안산 주공4단지 재건축 시공사 호반건설."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "as4"
DATEK = "2026-12-01"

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
  <div style="font-size:33px;color:var(--mute);font-weight:500">안산 상록구 성포동 · 11월 29일 총회</div>
  <h1 class="serif gtx" style="font-size:66px;margin:14px 0 28px;line-height:1.2">안산 주공4단지,<br>시공사는 호반건설</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    공사비 <span class="gtx" style="white-space:nowrap">3,712억</span><br>
    <span style="white-space:nowrap">35층 1,117가구 계획</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">규모 · 가구당 공사비 · 안산 두 곳 · 남은 단계 · 체크</div>
</div>""" + foot()

cards["02-size"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">숫자 셋으로 보면</h1>
  <div style="font-size:27px;color:var(--mute)">안산 주공4단지 재건축 계획 (보도 기준)</div>
  <div class="tl">""" + tlrows([
    ("3,712억", "총 공사비", "본계약에서 바뀔 수 있다"),
    ("1,117가구", "계획 가구", "8개 동 · 인가에서 바뀔 수 있다"),
    ("35층", "최고 층수", "지하 2층~지상 35층"),
], pad=18) + """</div>
  <div class="note" style="margin-top:12px">※ 파이낸셜뉴스·헤럴드경제 11/30 보도 · 연면적 17만5,799㎡</div>
</div>""" + foot()

cards["03-perhome"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">가구당 공사비는 3억3천만원꼴</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">총 공사비 ÷ 계획 가구 · 단순 계산</div>
""" + hb("광명 하안주공5", "3억7,100만", 100, inside=True) + hb("광명 하안주공6·7", "3억5,600만", 96.2, inside=True) + hb("안산 고잔연립6", "3억3,500만", 90.3, inside=True) + hb("안산 주공4단지", "3억3,200만", 89.6, hi=True, inside=True) + """
  <div class="note" style="margin-top:12px">※ 보도된 공사비·계획 가구로 나눈 값 · 분담금 아님</div>
</div>""" + foot()

cards["04-two"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">호반건설이 올해 안산에서 따낸 재건축</div>
  <div class="bignum gtx" style="margin-top:10px">두 곳</div>
  <div class="bigcap">1월 고잔연립6구역, 11월 주공4단지</div>
  <div style="margin-top:30px">""" + hb("주공4단지 (3,712억)", "1,117가구", 100, hi=True, inside=True) + hb("고잔연립6구역 (1,965억)", "587가구", 52.6, inside=True) + """</div>
  <div class="note" style="margin-top:10px">※ 호반건설 올해 정비사업 누적 1조5,249억 (11/30 보도)</div>
</div>""" + foot()

cards["05-next"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">착공까지 남은 단계</h1>
  <div style="font-size:27px;color:var(--mute)">시공사 선정 다음 순서 (날짜 미발표)</div>
  <div class="tl">""" + tlrows([
    ("본계약", "공사 도급계약", "3.3㎡당 단가·물가 반영 조건"),
    ("사업시행인가", "설계 확정", "가구수·평형이 서류로 나온다"),
    ("관리처분", "분담금 산정", "소유자가 낼 돈이 숫자로 나온다"),
], pad=18) + """</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:48px;margin-bottom:24px">주공4단지 소유자, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("본계약 공사비", "3,712억은 선정 때 금액, 단가 조건 확인"),
    ("계획 가구수는 확정 전", "1,117가구·35층은 인가에서 바뀐다"),
    ("다음 단계 일정", "조합 공지·안산시 고시로"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">안산 성포동 재건축</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">주공4단지, 지을<br>회사가 정해졌다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">호반건설</span><br>
    <span style="white-space:nowrap">35층, 1,117집 계획</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">크기 · 짓는 돈 · 남은 일 · 볼 것</div>
</div>""" + foot()

insta["02-what"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"얼마나 크게 지어요?"</div>
    <div class="a gtx">35층, 1,117집 계획이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    건물은 <b>8개 동</b>이에요.
    아직 계획이라 숫자는 바뀔 수 있어요.</div>
</div>""" + foot()

insta["03-money"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">짓는 돈을 한 집씩 나누면</div>
  <div class="bignum gtx" style="margin-top:10px">3억3천</div>
  <div class="bigcap">만원쯤이에요 (3,712억 ÷ 1,117집)</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    광명 하안주공은 한 집에 <b style="white-space:nowrap">3억5천~3억7천</b>쯤이었어요.</div>
</div>""" + foot()

insta["04-pay"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 집주인이 3억 내요?"</div>
    <div class="a gtx">아니요. 짓는 돈과 낼 돈은 달라요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    새로 파는 집 값이 빠지고 이자 등이 붙어요.
    낼 돈은 <b>몇 년 뒤</b>에 숫자로 나와요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">공사 시작은 언제?</div>
  <div class="bignum gtx" style="margin-top:10px">미정</div>
  <div class="bigcap">아직 날짜가 안 나왔어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    계약 → 설계 확정 → 낼 돈 계산을
    <b>차례로 거쳐야</b> 공사가 시작돼요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">성포동 집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("몇 단지인지", "이번에 회사가 정해진 건 주공4단지"),
    ("숫자는 계획", "집 수·층수는 바뀔 수 있어요"),
    ("사고팔 조건", "조합·안산시에 물어봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
