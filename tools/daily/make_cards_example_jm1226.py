# -*- coding: utf-8 -*-
"""2026-12-26 #171 잠실 장미 재건축 현설 · 송파 아파트값. 수치는 gen_example_171.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jm26"
DATEK = "2026-12-26"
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
ART = (BASE / "art/2026-12-26-jamsil-jangmi-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-26-jamsil-jangmi") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">송파 · 12월 21일 현장설명회</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">잠실 장미 재건축<br>입찰 마감 2월 19일</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">현설에 건설사 4곳, 삼성·GS 불참</span><br>
    <span style="white-space:nowrap">송파 아파트값 한 주 −0.73%</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">일정 · 건설사 · 규모 · 시세 · 체크</div>
</div>""" + foot()

cards["02-schedule"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">잠실 장미, 남은 일정은 이렇습니다</h1>
  <div class="tl">""" + tlrows([
    ("12월 11일", "입찰공고", "조합 시공사 입찰공고 게시"),
    ("12월 21일", "현장설명회", "건설사 4곳 참석"),
    ("2월 19일", "입찰 마감", "보증금 1,000억 · 오늘부터 55일"),
    ("4월", "선정 총회", "조합 목표 · 날짜 미정"),
], pad=16) + """</div>
  <div class="note" style="margin-top:14px">※ 한 곳만 응찰하면 유찰 · 총회가 밀린다</div>
</div>""" + foot()

cards["03-bidders"] = top("03") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">현설에 온 건설사는 4곳</h1>
  <div class="flow" style="gap:14px">
    <div class="fbox"><span class="n gtx">참석</span><div><div class="t">현대건설 · 롯데건설</div><div class="s">포스코이앤씨 · 제일건설</div></div></div>
    <div class="fbox"><span class="n" style="color:var(--mute)">불참</span><div><div class="t">삼성물산 · GS건설</div><div class="s">앞서 관심 보도가 있던 두 곳</div></div></div>
  </div>
  <div class="duo">
    <div class="box"><div class="dl">입찰보증금</div><div class="dv gtx">1,000억</div><div class="ds">현금 500 + 보증증권 500</div></div>
    <div class="box"><div class="dl">공동도급</div><div class="dv">불가</div><div class="ds">한 곳이 혼자 맡는다</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 현설 참석은 입찰이 아니다 · 응찰은 2월 19일 확인</div>
</div>""" + foot()

cards["04-scale"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3,522가구가 5,129가구로</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">잠실 장미 1·2·3차 가구 수</div>
""" + hb("재건축 계획 (최고 49층 · 30개 동)", "5,129가구", 100, hi=True, inside=True) + hb("지금", "3,522가구", 68.7, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">늘어나는 가구</div><div class="dv gtx">+1,607</div><div class="ds">지금보다 약 46%</div></div>
    <div class="box"><div class="dl">공사비 (조합 추산)</div><div class="dv">3.4조</div><div class="ds">3조4,478억원</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 계획 가구 수는 심의 단계마다 바뀜 · 확정 전</div>
</div>""" + foot()

cards["05-songpa"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">송파 아파트값, 5주째 큰 폭 하락</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">주간 변동률 (%, 부동산원 발표일)</div>
""" + hb("11/26", "−0.50%", 65.8) + hb("12/3", "−0.57%", 75) + hb("12/10", "−0.58%", 76.3) + hb("12/17", "−0.76%", 100, inside=True) + hb("12/24", "−0.73%", 96.1, hi=True, inside=True) + """
  <div style="font-size:30px;font-weight:700;margin-top:14px">20억 아파트라면 이번 주 <span class="gtx" style="white-space:nowrap">−1,460만원</span></div>
  <div class="note" style="margin-top:10px">※ 지수 기준 · 내 단지는 같은 면적 실거래로 확인</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">잠실 장미 소식 볼 때 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("현설은 입찰 아님", "4곳 참석은 관심 표시 · '유력'은 관측"),
    ("2월 19일 응찰 수", "2곳 이상 경쟁 · 1곳이면 유찰"),
    ("내 단지 실거래", "주간 −0.73%는 지수 · 같은 단지 · 면적으로"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">잠실 장미아파트, 지금 어디까지 왔나</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">잠실 장미 재건축<br>누가 짓게 될까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">건설사 4곳이 설명회에 왔어요</span><br>
    <span style="white-space:nowrap">결정은 2월 19일부터</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 언제 · 얼마나</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"어느 건설사가 짓는대요?"</div>
    <div class="a gtx">아직 몰라요. 4곳이 설명만 듣고 갔어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    현대·롯데·포스코이앤씨·제일건설이 왔고, <b>삼성과 GS는 안 왔어요.</b>
    설명회에 왔다고 꼭 입찰하는 건 아니에요.</div>
</div>""" + foot()

insta["03-when"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">입찰 서류 내는 마지막 날</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">2월 19일</div>
  <div class="bigcap">오늘부터 55일 남았어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    조합은 <b>4월 안에</b> 투표로 건설사를 고르려고 해요.</div>
</div>""" + foot()

insta["04-size"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">다 지으면 몇 집이 돼요?</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">5,129집</div>
  <div class="bigcap">지금 3,522집에서 100집 중 46집꼴 늘어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    가장 높은 동은 <b>49층</b>이에요. 숫자는 아직 바뀔 수 있어요.</div>
</div>""" + foot()

insta["05-price"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"요즘 송파 집값은요?"</div>
    <div class="a gtx">5주째 서울에서 가장 많이 내렸어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    이번 주 0.73%, 20억 집이면 <b>약 1,460만원</b>이에요.
    내 단지 값은 실제로 팔린 값을 따로 봐야 해요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">잠실 보러 가기 전에 볼 것</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("'유력' 소문은 흘려듣기", "건설사는 2월 19일에야 정해져요"),
    ("같은 평수 팔린 값 보기", "주간 하락률은 평균이에요"),
    ("허가 받아야 살 수 있어요", "잠실은 토지거래허가구역이에요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
