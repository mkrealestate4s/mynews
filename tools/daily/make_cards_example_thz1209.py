# -*- coding: utf-8 -*-
"""2026-12-09 #154 토지거래허가구역 연장. 수치는 gen154.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "thz"
DATEK = "2026-12-09"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 31일 만료, 연장은 발표 전</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">토지거래허가구역<br>연장 D-22</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">서울 25개 구 + 경기 12곳</span><br>
    <span class="gtx" style="white-space:nowrap">정부는 연장 가닥, 확정 아님</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">지정 · 규칙 · 집값 · 유예 · 체크</div>
</div>""" + foot()

cards["02-where"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">서울 전역과 경기 12곳</h1>
  <div style="font-size:27px;color:var(--mute)">지금 토지거래허가구역으로 묶인 곳</div>
  <div class="tl">""" + tlrows([
    ("서울", "25개 구 전역", "아파트 + 같은 단지 연립·다세대"),
    ("경기", "12곳", "과천·광명·의왕·하남·분당·수지 등"),
    ("시작", "2025년 10월 20일", "10·15 대책으로 지정"),
    ("끝", "2026년 12월 31일", "연장 여부는 이달 발표"),
], pad=16) + """</div>
  <div class="note" style="margin-top:10px">※ 서울시 별도 지정 구역은 기간이 다를 수 있다</div>
</div>""" + foot()

cards["03-rule"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">허가구역에서 집 사면</h1>
  <div style="font-size:27px;color:var(--mute)">달라지는 3가지</div>
  <div class="tl">""" + tlrows([
    ("계약 전", "구청 허가 먼저", "허가가 있어야 계약이 효력을 갖는다"),
    ("산 뒤", "2년 직접 거주", "산 사람이 들어가 살아야 한다"),
    ("그래서", "세 낀 매수 막힘", "10억 집·전세 6억이면 6억을 더 마련"),
], pad=20) + """</div>
  <div class="note" style="margin-top:10px">※ 입주 기한·예외는 구청 토지거래허가 담당 확인</div>
</div>""" + foot()

cards["04-price"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">강남3구는 내리기 시작했다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">서울 아파트값 주간 하락폭 (11월 30일 기준, %)</div>
""" + hb("송파", "−0.57", 100, hi=True, inside=True) + hb("강남", "−0.35", 61.4, inside=True) + hb("서초", "−0.28", 49.1, inside=True) + hb("서울 전체", "−0.01", 1.8) + """
  <div class="note" style="margin-top:14px">※ 같은 주 노원 +0.21 · 성북 +0.20 · 허가 신청은 두 달째 증가</div>
</div>""" + foot()

cards["05-grace"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">실거주 유예 신청 기한</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">2027년 말</div>
  <div class="bigcap">올해 말이던 기한을 1년 늘렸다 (10월 1일 시행)</div>
  <div style="font-size:30px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세입자 <b>갱신계약도 1회, 최대 2년</b>까지 인정.<br>구역 연장과는 <b>다른 발표</b>다.</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">연장 발표 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 동네 지정", "토지이음에서 주소로 지정·만료일 확인"),
    ("계약일과 허가", "연말 전후 계약이면 발표 뒤 다시 확인"),
    ("실거주 유예", "세입자 있는 집이면 구청에 먼저 묻기"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">토지거래허가구역 연장</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">서울 집 살 때 규칙,<br>연말에 끝날까요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">12월 31일 만료</span><br>
    <span style="white-space:nowrap">연장 쪽이라는 보도</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">어디 · 규칙 · 미루기 · 볼 것</div>
</div>""" + foot()

insta["02-where"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리 동네도 해당돼요?"</div>
    <div class="a gtx">서울이면 전부요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    서울 <b>25개 구</b> 아파트 전부,
    경기는 과천·분당 등 <b>12곳</b>이에요.</div>
</div>""" + foot()

insta["03-rule"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">허가 받고 산 집은</div>
  <div class="bignum gtx" style="margin-top:10px">2년</div>
  <div class="bigcap">내가 직접 들어가 살아야 해요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    그래서 <b>전세 끼고 사기</b>는 안 돼요.</div>
</div>""" + foot()

insta["04-when"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"언제 정해져요?"</div>
    <div class="a gtx">이번 달 안에 발표해요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    연장 쪽이라는 기사가 나왔지만
    <b>아직 확정은 아니에요</b>.</div>
</div>""" + foot()

insta["05-grace"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"세입자 있는 집은요?"</div>
    <div class="a gtx">들어가는 걸 미룰 수 있어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    신청은 <b>2027년 말까지</b>로 늘었어요.
    되는지는 <b>구청에 먼저</b> 물어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">서울 집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 동네 지정", "토지이음에 주소를 넣어 봐요"),
    ("계약 날짜", "발표 뒤 규칙이 바뀌는지 봐요"),
    ("세입자 있는 집", "미루기 되는지 구청에 물어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
