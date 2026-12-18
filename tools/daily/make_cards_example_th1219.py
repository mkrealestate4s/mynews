# -*- coding: utf-8 -*-
"""2026-12-18 #164 토지거래허가구역 연장. 수치는 gen164.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "th1219"
DATEK = "2026-12-19"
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
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-19-toheo-extension-6m-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-19-toheo-extension-6m") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 18일 · 국토교통부 발표</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">토지거래허가구역 연장<br>내년 6월 말까지</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">서울 25개 구 · 경기 12곳</span><br>
    <span style="white-space:nowrap">규제지역도 그대로</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">날짜 · 범위 · 허가 신청 · 집값 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">날짜로 보는 토허구역 연장</h1>
  <div class="tl">""" + tlrows([
    ("12월 17일", "심의·의결", "주거정책심의위원회 · 중앙도시계획위원회"),
    ("12월 18일", "국토교통부 발표", "규제지역 유지도 함께"),
    ("1월 1일", "연장 시작", "끊김 없이 이어진다"),
    ("6월 30일", "새 만료일", "2027년 · 6개월 연장"),
]) + """</div>
  <div class="note" style="margin-top:18px">※ 서울시 별도 지정 구역은 기간이 다를 수 있다</div>
</div>""" + foot()

cards["03-area"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:6px">우리 동네도 묶일까</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:8px">아파트와 같은 단지 안 연립·다세대</div>
  <div class="duo">
    <div class="box"><div class="dl">서울</div><div class="dv gtx">25개 구</div><div class="ds">서울 전역</div></div>
    <div class="box"><div class="dl">경기</div><div class="dv gtx">12곳</div><div class="ds">과천·광명·의왕·하남, 분당·수지 등</div></div>
  </div>
  <div class="bigcap" style="margin-top:26px">동탄·기흥·구리는 따로 <b style="white-space:nowrap">2027년 말까지</b></div>
  <div class="note" style="margin-top:12px">※ 주소별 지정은 토지이음(eum.go.kr)에서</div>
</div>""" + foot()

cards["04-permit"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">허가 신청, 4월의 절반도 안 된다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">서울 토지거래허가 신청 (건)</div>
""" + hb("4월", "8,886", 100, inside=True) + hb("8월", "2,939", 33.1, inside=True) + hb("9월", "3,649", 41.1, inside=True) + hb("10월", "3,947", 44.4, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">10월은 4월의 <b class="gtx" style="white-space:nowrap">44%</b></div>
  <div class="note" style="margin-top:12px">※ 서울시 2026년 11월 발표</div>
</div>""" + foot()

cards["05-price"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">그래도 연장, 엇갈린 집값</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">12월 둘째 주 아파트값 하락률 (%)</div>
""" + hb("송파구", "−0.76", 100, hi=True, inside=True) + hb("강남구", "−0.45", 59.2, inside=True) + hb("서초구", "−0.27", 35.5, inside=True) + hb("서울 전체", "−0.10", 13.2) + """
  <div class="bigcap" style="margin-top:22px">같은 주 노원 <b class="gtx" style="white-space:nowrap">+0.09%</b> · 전세 97주째 상승</div>
  <div class="note" style="margin-top:12px">※ 한국부동산원 주간 동향 12/17 발표</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">토허구역 집 보기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 동네 지정", "토지이음에서 주소로 지정·만료일 확인"),
    ("계약 순서", "구청 허가가 먼저, 안 나면 계약 효력 없음"),
    ("실거주 유예", "세입자 있는 집이면 구청에 먼저 문의"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">토지거래허가구역, 풀릴까 했는데</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">토허구역 연장<br>내년 6월 말까지</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">서울은 25개 구 전부</span><br>
    <span style="white-space:nowrap">6개월 더 그대로예요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제까지 · 우리 동네 · 내 돈</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"1월엔 풀리는 거 아니었어요?"</div>
    <div class="a gtx">아니요, 1월 1일부터 그대로예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    12월 31일에 끝날 예정이었는데 <b>2027년 6월 30일</b>까지 늘었어요.
    풀리는 날은 하루도 없어요.</div>
</div>""" + foot()

insta["03-where"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">묶인 곳은</div>
  <div style="font-size:80px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">서울 전부</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    경기는 과천·광명·의왕·하남, 분당·수지 등 12곳.
    동탄·기흥·구리는 따로 <b>2027년 말까지</b>예요.</div>
</div>""" + foot()

insta["04-money"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">10억 집에 전세 6억이 있다면</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">4억 → 10억</div>
  <div class="bigcap">내 돈이 이만큼 필요해요 (대출 빼고)</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    산 사람이 <b>2년 동안 직접 살아야</b> 해서
    세입자를 내보내고 들어가야 해요.</div>
</div>""" + foot()

insta["05-wait"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"세입자 있는 집은 못 사요?"</div>
    <div class="a gtx">유예가 될 수도 있어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세입자 계약이 끝날 때까지 입주를 미뤄 주는 제도예요.
    신청은 <b>2027년 말까지</b>, 대상인지는 구청에 물어봐요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("우리 동네 확인", "토지이음에 주소 넣어 보기"),
    ("허가가 먼저", "구청 허가 나야 계약이 살아요"),
    ("세입자 있는 집", "유예 되는지 구청에 먼저"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
