# -*- coding: utf-8 -*-
"""2026-12-13 #158 성북구 전세. 수치는 gen_158.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "sbj"
DATEK = "2026-12-13"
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
ART = ai_cover.cover_art_html("2026-12-13-seongbuk-jeonse")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute);font-weight:500">갱신 계약 92건 · 같은 집 신규와 비교</div>
  <h1 class="serif gtx" style="margin:12px 0 22px;line-height:1.2">성북구 전세 갱신 끝나면<br>같은 집에 1억5천만원 더</h1>
  <div style="font-size:33px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">4억5,567만원 → 6억766만원</span><br>
    <span class="gtx" style="white-space:nowrap">58개 유형 중 56개가 올랐다</span></div>
</div>""" + foot()

cards["02-compare"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">2년 전 갱신 vs 지금 신규</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">성북구 갱신 계약 92건, 평균 보증금</div>
""" + hb("2024년 12월 갱신", "4억5,567만원", 75) + hb("같은 유형 지금 신규", "6억766만원", 100, hi=True, inside=True) + """
  <div class="bignum gtx" style="font-size:96px;margin-top:20px">+1억5,199만원</div>
  <div class="note" style="margin-top:14px">※ 헤럴드경제, 국토부 실거래가 공개시스템 분석 (2026년 12월 보도)</div>
</div>""" + foot()

cards["03-types"] = top("03") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">58개 유형 중 56개가 올랐다</h1>
  <div class="bignum gtx">96.6%</div>
  <div class="bigcap">같은 단지·같은 면적끼리 비교했을 때</div>
  <div class="duo">
    <div class="box"><div class="dl">50% 넘게 오름</div><div class="dv">15개</div><div class="ds">네 곳 중 한 곳꼴</div></div>
    <div class="box"><div class="dl">3억 넘게 차이</div><div class="dv">6개</div><div class="ds">58개 유형 중</div></div>
  </div>
</div>""" + foot()

cards["04-save"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"1억5,199만원, 어떻게 마련하죠?"</div>
    <div class="a gtx">2년간 매달 633만원.</div>
  </div>
  <div style="font-size:30px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    대출 없이 모으면 <b>24개월 동안 매달 633만원</b>이다.<br>연 4%로 빌리면 이자만 <b style="white-space:nowrap">매달 약 51만원</b> 늘어난다.</div>
  <div class="note" style="margin-top:22px">※ 단순 계산 · 금리 4%는 가정</div>
</div>""" + foot()

cards["05-seoul"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">전셋값이 집값보다 더 올랐다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">서울 아파트 누적 상승률 · 전세 96주 연속 상승</div>
""" + hb("올해 전세", "9.78%", 100, hi=True, inside=True) + hb("올해 매매", "8.86%", 90.6, inside=True) + hb("작년 같은 기간 전세", "3.21%", 32.8) + """
  <div class="note" style="margin-top:14px">※ 한국부동산원 12월 7일 기준 · 성북 17.43% 서울 1위</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">재계약 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내 집 신규 시세", "실거래가 공개시스템에서 '신규' 계약만 골라 본다"),
    ("갱신권 사용 여부", "2년 전에 썼다면 이번엔 5% 상한이 없다"),
    ("대출 한도 먼저", "늘어날 금액을 메울 수 있는지 미리 조회"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">성북구 전세 이야기</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">같은 집에 살려면<br>1억5천만원 더</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">2년 전 재계약한 집들이</span><br>
    <span style="white-space:nowrap">이번 겨울 만기를 맞아요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마나 · 몇 집이 · 어떻게 · 뭘 볼까</div>
</div>""" + foot()

insta["02-how"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">얼마나 올랐어요?</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">같은 집, 2년 전 재계약 값과 지금 새 계약 값</div>
""" + hb("2년 전 재계약", "4억5,567만원", 75) + hb("지금 새로 들어가면", "6억766만원", 100, hi=True, inside=True) + """
  <div class="note" style="margin-top:14px">성북구 92건을 평균 낸 값이에요</div>
</div>""" + foot()

insta["03-many"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리 집만 그런 거죠?"</div>
    <div class="a gtx">100집 중 97집이 올랐어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    4집 중 1집은 <b>절반 넘게</b> 올랐어요.
    3억원 넘게 차이 난 집도 있어요.</div>
</div>""" + foot()

insta["04-money"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그 돈 어떻게 모아요?"</div>
    <div class="a gtx">2년간 매달 633만원이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    대출로 빌리면 이자만 <b style="white-space:nowrap">매달 약 51만원</b> 늘어요.
    (금리 4%로 계산했어요)</div>
</div>""" + foot()

insta["05-seoul"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">서울 전체는요?</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">올해 얼마나 올랐나</div>
""" + hb("성북구 전세", "17.43%", 100, hi=True, inside=True) + hb("서울 전세", "9.78%", 56.1, inside=True) + hb("서울 집값", "8.86%", 50.8, inside=True) + """
  <div class="note" style="margin-top:14px">전세는 96주째 쉬지 않고 오르는 중이에요</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">재계약 전에 볼 것</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 집 새 계약 값", "실거래가 사이트에서 '신규'만 봐요"),
    ("2년 전 갱신권 썼나", "썼다면 이번엔 5% 제한이 없어요"),
    ("대출 한도", "얼마까지 되는지 먼저 물어봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
