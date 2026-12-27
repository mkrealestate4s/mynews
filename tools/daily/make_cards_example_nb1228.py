# -*- coding: utf-8 -*-
"""2026-12-28 #173 신생아 특례대출 순자산 기준 상향. 수치는 gen_example_173.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "nb28"
DATEK = "2026-12-28"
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
ART = (BASE / "art/2026-12-28-newborn-loan-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-28-newborn-loan") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">2027년 1월 1일 신규 접수분부터</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">신생아 특례대출<br>순자산 5억3,900만원</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">구입 디딤돌 +2,800만원</span><br>
    <span style="white-space:nowrap">전세 버팀목 3억7,400만원</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">기준 · 접수일 · 한도 · 조건 · 체크</div>
</div>""" + foot()

cards["02-asset"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">순자산 기준, 이만큼 오른다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">신생아 특례대출 순자산 상한</div>
""" + hb("디딤돌(구입) · 1월부터", "5억3,900만", 100, hi=True, inside=True) + hb("디딤돌(구입) · 지금", "5억1,100만", 94.8, inside=True) + hb("버팀목(전세) · 1월부터", "3억7,400만", 69.4, hi=True, inside=True) + hb("버팀목(전세) · 지금", "3억4,500만", 64, inside=True) + """
  <div style="font-size:30px;font-weight:700;margin-top:14px">전세자금 <span class="gtx" style="white-space:nowrap">+2,900만원</span>, 구입자금 <span style="white-space:nowrap">+2,800만원</span></div>
  <div class="note" style="margin-top:10px">※ 주택도시기금 공지(12월 15일) 보도 기준</div>
</div>""" + foot()

cards["03-timing"] = top("03") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:8px">순자산 5억2,000만원이라면</h1>
  <div style="font-size:27px;color:var(--mute)">디딤돌(구입자금) 예시</div>
  <div class="duo">
    <div class="box"><div class="dl">12월 31일까지 접수</div><div class="dv">탈락</div><div class="ds">옛 기준보다 900만원 많음</div></div>
    <div class="box"><div class="dl">1월 4일 이후 접수</div><div class="dv gtx">대상</div><div class="ds">새 기준보다 1,900만원 적음</div></div>
  </div>
  <div style="font-size:30px;font-weight:700;margin-top:26px;word-break:keep-all">1월 1일 공휴일, 2~3일 주말. <span class="gtx">영업점은 1월 4일부터</span></div>
  <div class="note" style="margin-top:14px">※ 실제 순자산은 은행 심사에서 산정</div>
</div>""" + foot()

cards["04-limit"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">한도와 금리는 그대로</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">디딤돌(구입)</div><div class="dv gtx">4억원</div><div class="ds">연 1.80~4.50%</div></div>
    <div class="box"><div class="dl">버팀목(전세)</div><div class="dv">2억4,000만</div><div class="ds">연 1.30~4.30%</div></div>
  </div>
  <div class="qbox">
    <div class="q">3억원 빌리면 이자만</div>
    <div class="a">연 1.8% <span class="gtx" style="white-space:nowrap">월 45만원</span> · 연 3.0% <span style="white-space:nowrap">월 75만원</span></div>
  </div>
  <div class="note" style="margin-top:16px">※ 보도 기준 · 금리는 소득 · 만기 · 우대에 따라 다름</div>
</div>""" + foot()

cards["05-same"] = top("05") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">바뀌지 않는 조건</h1>
  <div class="flow" style="gap:14px">
    <div class="fbox"><span class="n gtx">출산</span><div><div class="t">신청일 기준 2년 안</div><div class="s">출산 또는 입양</div></div></div>
    <div class="fbox"><span class="n gtx">주택</span><div><div class="t">무주택 가구</div><div class="s">대상 주택 조건도 그대로</div></div></div>
    <div class="fbox"><span class="n gtx">소득</span><div><div class="t">기존 기준 유지</div><div class="s">금액은 글마다 달라 은행에서 확인</div></div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 2024~2027년 한시 운영 · 연장 여부 미정</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">신생아 특례대출 신청 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("순자산 먼저 계산", "세대원 전체 자산에서 부채를 뺀 금액"),
    ("접수일 12월 vs 1월", "옛 기준을 넘으면 1월 4일 이후가 유리"),
    ("소득 기준은 은행에서", "기금 자격 진단 · 취급 은행 상담"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">아기 낳은 집 대출, 1월에 바뀌어요</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">신생아 특례대출<br>문턱이 낮아져요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">재산 기준이 2,800만원 올라요</span><br>
    <span style="white-space:nowrap">1월 1일 신청분부터</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마나 · 언제 · 누가</div>
</div>""" + foot()

insta["02-how"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"뭐가 바뀌어요?"</div>
    <div class="a gtx">집 살 때 재산 기준이 5억3,900만원까지 올라요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금은 5억1,100만원이에요. 전세 대출은
    <b>3억4,500만원에서 3억7,400만원</b>으로 올라요.</div>
</div>""" + foot()

insta["03-when"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">은행에 새 기준으로 넣을 수 있는 날</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">1월 4일</div>
  <div class="bigcap">1일은 공휴일, 2~3일은 주말이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    12월 31일까지 넣으면 <b>지금 기준</b>으로 봐요.</div>
</div>""" + foot()

insta["04-who"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리 집은 기다려야 해요?"</div>
    <div class="a gtx">재산이 지금 기준을 살짝 넘으면 1월에 넣으세요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    재산 5억2,000만원이면 12월엔 안 되고 1월엔 돼요.
    이미 기준 아래면 기다릴 필요 없어요.</div>
</div>""" + foot()

insta["05-same"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">빌릴 수 있는 돈은 그대로예요</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">최대 4억</div>
  <div class="bigcap">집 살 때 기준, 전세는 2억4,000만원</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    아이를 낳은 지 <b>2년 안</b>, 집이 없는 가족이 대상이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">은행 가기 전에 볼 것</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 집 재산 더해 보기", "예금 · 차 · 전세금에서 빚을 빼요"),
    ("12월에 넣을지 1월에 넣을지", "기준 근처면 1월 4일 이후"),
    ("소득 기준은 은행에 물어보기", "글마다 금액이 달라요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
