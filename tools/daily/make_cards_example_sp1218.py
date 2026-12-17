# -*- coding: utf-8 -*-
"""2026-12-18 #163 송파 아파트값 −0.76%. 수치는 gen163.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "sp1218"
DATEK = "2026-12-18"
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
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-18-songpa-apt-drop-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-18-songpa-apt-drop") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 14일 기준 · 한국부동산원</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">송파 아파트값<br>한 주 만에 −0.76%</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    서울 <span class="gtx" style="white-space:nowrap">−0.10%</span>, 전주의 <span style="white-space:nowrap">두 배</span><br>
    <span style="white-space:nowrap">3년 8개월 만에 가장 큰 낙폭</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">구별 · 실거래 · 지수 읽기 · 외곽 · 체크</div>
</div>""" + foot()

cards["02-gu"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">강남3구, 낙폭이 더 커졌다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">12월 둘째 주 구별 하락률 (%)</div>
""" + hb("송파구 (전주 −0.58)", "−0.76", 100, hi=True, inside=True) + hb("강남구 (전주 −0.38)", "−0.45", 59.2, inside=True) + hb("서초구 (전주 −0.23)", "−0.27", 35.5, inside=True) + hb("강동구", "−0.13", 17.1) + hb("용산·동작구", "−0.08", 10.5) + """
  <div class="bigcap" style="margin-top:22px">하락한 구 <b class="gtx" style="white-space:nowrap">8곳 → 10곳</b></div>
  <div class="note" style="margin-top:12px">※ 한국부동산원 주간 동향 12/17 발표</div>
</div>""" + foot()

cards["03-deals"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">최고가보다 6억~14억 아래</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">최고가 대비 최근 실거래 (억원)</div>
""" + hb("대치 한보미도 191㎡ · 72억 → 58억", "−14", 100, hi=True, inside=True) + hb("압구정 현대 84㎡ · 66억 → 52.6억", "−13.4", 95.7, hi=True, inside=True) + hb("잠실엘스 84㎡ · 37억 → 31억", "−6", 42.9, inside=True) + """
  <div class="bigcap" style="margin-top:22px">비율로는 <b class="gtx" style="white-space:nowrap">16~20% 하락</b></div>
  <div class="note" style="margin-top:12px">※ 국토부 실거래가 인용 보도(2026년 11~12월)</div>
</div>""" + foot()

cards["04-index"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">−0.76%는 내 집 값이 아니다</h1>
  <div class="tl">""" + tlrows([
    ("주간 지수", "−0.76%", "표본 단지의 평균 흐름"),
    ("실거래가", "31억", "잠실엘스 84㎡ · 실제로 계약된 값"),
    ("호가", "28.9억", "집주인이 부른 값 · 팔린 값 아님"),
]) + """</div>
  <div class="note" style="margin-top:18px">※ 실거래는 계약 뒤 30일 안에 신고 · 시차가 있다</div>
</div>""" + foot()

cards["05-outer"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:6px">서울이 둘로 갈렸다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:8px">같은 주 변동률</div>
  <div class="duo">
    <div class="box"><div class="dl">노원구 매매</div><div class="dv gtx">+0.09%</div><div class="ds">서울 최고 상승 · 오름폭은 절반 아래로</div></div>
    <div class="box"><div class="dl">서울 전세</div><div class="dv gtx">+0.06%</div><div class="ds">97주 연속 상승</div></div>
  </div>
  <div class="bigcap" style="margin-top:26px">경기 <b style="white-space:nowrap">+0.07%</b> · 전국 <b style="white-space:nowrap">0.00%</b></div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">송파 집 보러 가기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("실거래가", "지수 대신 같은 면적 최근 거래 서너 건"),
    ("신고 날짜", "계약일과 신고일이 최대 30일 벌어진다"),
    ("전세 시세", "매매가 내려도 전셋값은 97주째 상승"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">송파 집값, 이번 주 얼마나?</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">송파 아파트값<br>한 주에 −0.76%</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">서울에서 가장 많이 내렸어요</span><br>
    <span style="white-space:nowrap">서울 전체도 3주째 하락</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마나 · 실제 값 · 헷갈리는 점</div>
</div>""" + foot()

insta["02-money"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">30억 집이라면, 한 주에</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">−2,280만원</div>
  <div class="bigcap">지수만큼 움직였다고 치면</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    최근 3주를 더하면 <b>약 5,730만원</b>.
    다만 실제 값은 거래가 있어야 알아요.</div>
</div>""" + foot()

insta["03-real"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"실제로 얼마에 팔렸어요?"</div>
    <div class="a gtx">잠실엘스 84㎡, 31억이요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해 2월 가장 비쌀 때 <b>37억</b>.
    그보다 6억 낮게 팔렸어요.</div>
</div>""" + foot()

insta["04-ask"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"28.9억 매물도 있던데요?"</div>
    <div class="a gtx">그건 부른 값이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    집주인이 내놓은 값과 <b>실제로 팔린 값</b>은 달라요.
    팔린 값은 한 달쯤 늦게 올라와요.</div>
</div>""" + foot()

insta["05-jeonse"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">그런데 전세는</div>
  <div style="font-size:80px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">97주째 올라요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    집값이 내려도 전셋값은 그대로 오르는 중.
    갱신 앞두면 같은 단지 전세 거래부터 봐요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("실제로 팔린 값", "같은 평수 최근 거래 서너 건"),
    ("올라온 날짜", "한 달 전 계약일 수 있어요"),
    ("전세 시세", "집값과 따로 움직여요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
