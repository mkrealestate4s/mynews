# -*- coding: utf-8 -*-
"""2026-11-30 #143 12월 첫째 주 청약 일정 · 왕숙 한신더휴 센텀. 수치는 gen_example_143.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "dw1"
DATEK = "2026-11-30"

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
  <div style="font-size:33px;color:var(--mute);font-weight:500">11월 30일~12월 4일 · 이번 주 청약</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">12월 첫째 주 청약,<br>왕숙 오늘 특공</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    전국 <span class="gtx" style="white-space:nowrap">4,215가구</span>, 12곳 접수<br>
    <span style="white-space:nowrap">왕숙 59㎡ 최고 6억750만</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">달력 · 왕숙 · 대단지 · 서초 · 체크</div>
</div>""" + foot()

cards["02-cal"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이번 주 청약 달력</h1>
  <div style="font-size:27px;color:var(--mute)">2026년 11월 30일~12월 4일</div>
  <div class="tl">""" + tlrows([
    ("30일 월", "왕숙 한신더휴 센텀 특공", "LH청약플러스 접수"),
    ("1일 화", "왕숙 · 천안라크원 1순위", "접수 창구가 다르다"),
    ("2일 수", "왕숙 2순위", "1순위 마감 땐 생략될 수 있음"),
    ("3일 목", "영주 트리븐 가흥 1순위", "765가구"),
    ("4일 금", "서초 아트팰리스 견본주택", "반포124 재심의 보도"),
], pad=13) + """</div>
</div>""" + foot()

cards["03-wangsuk"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">왕숙 379가구, 전부 59㎡</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">남양주 왕숙 A-17블록 · 타입별 가구</div>
""" + hb("59㎡A", "241가구", 100, hi=True, inside=True) + hb("59㎡C", "75가구", 31.1) + hb("59㎡B", "63가구", 26.1) + """
  <div class="note" style="margin-top:14px">※ 최고 6억750만 · 환매·이익공유 의무 없음 · 발표 12월 8일</div>
</div>""" + foot()

cards["04-size"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">물량은 천안이 가장 크다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">이번 주 주요 단지 청약 물량</div>
""" + hb("더샵 천안라크원 · 1일", "1,032", 100, hi=True, inside=True) + hb("고창 데시앙 2·3블록", "888", 86.0, inside=True) + hb("영주 트리븐 가흥 · 3일", "765", 74.1, inside=True) + hb("왕숙 한신더휴 센텀 · 1일", "379", 36.7) + """
  <div class="note" style="margin-top:14px">※ 리얼투데이 집계 보도 · 천안은 일반분양 물량</div>
</div>""" + foot()

cards["05-seocho"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">서초 롯데캐슬 아트팰리스 · 4일 견본주택</div>
  <div class="bignum gtx" style="margin-top:10px">146가구</div>
  <div class="bigcap">835가구 중 일반분양, 전용 35~46㎡ 소형</div>
  <div class="duo"><div class="box"><div class="dl">추첨 비율</div><div class="dv">60%</div></div>
    <div class="box"><div class="dl">3.3㎡당 예상</div><div class="dv">5,100만</div></div></div>
  <div class="note" style="margin-top:22px">※ 분양가는 업계 예상 · 청약 날짜는 공고로 확인</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:48px;margin-bottom:24px">이번 주 청약, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("접수 창구", "왕숙은 LH청약플러스 · 나머지는 청약홈"),
    ("공공분양 자격", "무주택 세대구성원 · 소득·자산 공고 확인"),
    ("계약 시점", "왕숙 발표 12월 8일 · 계약 2027년 2월"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 11월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">12월 첫째 주 청약</div>
  <h1 class="serif gtx" style="font-size:70px;margin:16px 0 28px;line-height:1.22">남양주 왕숙<br>오늘부터 접수</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">24평 379집, 6억 안팎</span><br>
    <span style="white-space:nowrap">이번 주 전국 4,215집</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">요일 · 얼마 · 어디 · 볼 것</div>
</div>""" + foot()

insta["02-days"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">요일별로 보면</h1>
  <div class="tl">""" + tlrows([
    ("월", "남양주 왕숙", "특별공급 (오늘)"),
    ("화", "왕숙 · 천안", "일반 1순위"),
    ("목", "영주", "1순위 765집"),
    ("금", "서초 견본주택", "구경은 이날부터"),
], pad=17) + """</div>
</div>""" + foot()

insta["03-price"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왕숙은 얼마예요?"</div>
    <div class="a gtx">24평 가장 비싼 집이 6억750만원.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    나중에 팔 때 <b>LH에 되팔지 않아도 되고</b>,
    오른 값을 나누지 않아도 돼요.</div>
</div>""" + foot()

insta["04-who"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"누가 넣을 수 있어요?"</div>
    <div class="a gtx">집 없는 세대만 넣어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    소득·자산 기준은 공고문에 있어요.
    당첨 발표는 <b>12월 8일</b>, 계약은 <b>내년 2월</b>.</div>
</div>""" + foot()

insta["05-seocho"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">서울은 서초 한 곳</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">146집</div>
  <div class="bigcap">서초 롯데캐슬 아트팰리스, 10평대 소형</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    100집 중 <b>60집은 추첨</b>이라 점수가 낮아도 기회가 있어요.
    값은 아직 안 정해졌어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">청약 넣기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("어디서 넣는지", "왕숙은 LH청약플러스예요"),
    ("집이 없는지", "세대원 모두 무주택이어야 해요"),
    ("돈 내는 날", "계약금은 내년 2월이에요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
