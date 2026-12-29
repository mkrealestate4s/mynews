# -*- coding: utf-8 -*-
"""2026-12-29 #174 GTX-A 삼성역 보강. 수치는 gen_example_174.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "gx29"
DATEK = "2026-12-29"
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
ART = (BASE / "art/2026-12-29-gtx-a-samsung-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-29-gtx-a-samsung") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">기둥 80개 전부 보강 · 12월 21일 정부 발표</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">GTX 삼성역<br>내년엔 서지 않는다</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">5~6월 운정~동탄 전 구간 연결</span><br>
    <span style="white-space:nowrap">삼성역 정차는 2028년 이후</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">일정 · 원인 · 운행 · 비용 · 체크</div>
</div>""" + foot()

cards["02-when"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">GTX-A 전 구간, 이렇게 이어진다</h1>
  <div class="tl">
""" + tlrows([
    ("2025.10", "철근 누락 발견", "시공사 자체 점검 · 11월 서울시에 보고"),
    ("2026.12.21", "기둥 80개 전부 보강", "정부합동점검 결과 발표"),
    ("2027.5~6월", "운정~동탄 한 줄로", "삼성역은 무정차 통과"),
    ("2028.10 이후", "삼성역 정차 개통", "당초 목표보다 늦어질 전망"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 보도 기준 · 연결 시기는 보도마다 조금씩 다름</div>
</div>""" + foot()

cards["03-rebar"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">철근이 절반만 들어갔다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">기둥 철근, 설계를 100으로 보면</div>
""" + hb("설계", "100", 100, inside=True) + hb("실제 시공", "50", 50, hi=True, inside=True) + """
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">도면 축척 <span class="gtx">80분의 1</span>, 철근 두 개가 점 하나로 그려졌다</div>
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">보강은 <span class="gtx">모르타르로 키우고 강판 결합</span>, 80개 전부</div>
  <div class="note" style="margin-top:10px">※ 정부합동점검(12월 21일) 보도 기준</div>
</div>""" + foot()

cards["04-now"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:8px">지금은 두 구간, 내년엔 한 줄</h1>
  <div style="font-size:27px;color:var(--mute)">GTX-A 운행 구간</div>
  <div class="duo">
    <div class="box"><div class="dl">지금</div><div class="dv">2개 구간</div><div class="ds">운정중앙~서울역 · 수서~동탄</div></div>
    <div class="box"><div class="dl">내년 5~6월</div><div class="dv gtx">1개 노선</div><div class="ds">운정~동탄, 삼성역은 통과만</div></div>
  </div>
  <div style="font-size:30px;font-weight:700;margin-top:26px;word-break:keep-all">서울역~수서역이 이어진다. <span class="gtx">삼성역 승하차는 아직</span></div>
  <div class="note" style="margin-top:14px">※ 배차 · 요금은 연결 때 공지</div>
</div>""" + foot()

cards["05-money"] = top("05") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">늦어진 값은 누가 내나</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">보강 공사비</div><div class="dv">시공사</div><div class="ds">현대건설 부담</div></div>
    <div class="box"><div class="dl">운영 손실보전금</div><div class="dv gtx">약 1,500억</div><div class="ds">서울시에 구상권</div></div>
  </div>
  <div class="qbox">
    <div class="q">설계 · 시공 · 감리</div>
    <div class="a">세 단계 모두 잘못, <span class="gtx" style="white-space:nowrap">영업정지 · 벌점</span> 요청</div>
  </div>
  <div class="note" style="margin-top:16px">※ 보도 기준 · 금액 확정 전</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">GTX-A 이용 전 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("무정차 연결 날짜", "내년 5~6월 예정 · 공식 개통 공지로 확인"),
    ("삼성역 정차는 2028년 이후", "새 날짜는 아직 발표 전"),
    ("내 역 운행 간격", "배차 · 요금이 정해져야 출퇴근 계산 가능"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">GTX 타는 분들, 일정 바뀌었어요</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">GTX 삼성역<br>내년엔 그냥 지나가요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">운정~동탄은 내년 5~6월 연결</span><br>
    <span style="white-space:nowrap">삼성역에서 타는 건 그 뒤</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">왜 · 언제 · 어떻게</div>
</div>""" + foot()

insta["02-why"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 늦어져요?"</div>
    <div class="a gtx">기둥 80개에 철근이 절반만 들어갔어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    도면이 작아 철근 두 개가 점 하나로 그려졌대요.
    정부는 기둥을 <b>헐지 않고 전부 보강</b>하기로 했어요.</div>
</div>""" + foot()

insta["03-when"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">운정에서 동탄까지 한 번에 가는 때</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">내년 5~6월</div>
  <div class="bigcap">삼성역은 서지 않고 지나가요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금은 <b>운정~서울역, 수서~동탄</b> 두 토막이에요.</div>
</div>""" + foot()

insta["04-samsung"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"삼성역에선 언제 타요?"</div>
    <div class="a gtx">원래 2028년 10월이었는데, 더 늦어질 것 같아요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    새 날짜는 아직 안 나왔어요.
    삼성동이 목적지라면 당분간 지금처럼 갈아타야 해요.</div>
</div>""" + foot()

insta["05-money"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">늦어져서 운영사에 준 돈</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">약 1,500억</div>
  <div class="bigcap">정부가 서울시에 받아 내겠다는 금액이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    보강 공사비는 <b>시공사</b>가 낸대요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">GTX 보고 집 볼 때 체크</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내년 연결은 서울역~수서역", "운정 · 동탄 쪽이 먼저 편해져요"),
    ("삼성역은 2028년 이후로", "삼성역 기대는 길게 보세요"),
    ("배차 · 요금 공지 기다리기", "출퇴근 시간은 그때 계산해요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
