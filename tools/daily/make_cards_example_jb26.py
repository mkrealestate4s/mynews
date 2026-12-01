# -*- coding: utf-8 -*-
"""2026-12-01 #145 (x1) 2026 종부세 고지, 작년 대비 상승률."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jb26"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">11월 26일 고지 · 납부 12월 15일까지</div>
  <h1 class="serif gtx" style="font-size:66px;margin:14px 0 28px;line-height:1.2">2026 종부세,<br>작년보다 얼마나?</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    주택분 <span class="gtx" style="white-space:nowrap">72만6천명 · 2조3천억</span><br>
    <span style="white-space:nowrap">1주택자 세액 +118%</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">대상자 · 세액 · 서울 · 2027년 · 분납</div>
</div>""" + foot()

cards["02-people"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1년 새 18만7천명 늘었다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">주택분 종부세 고지 인원</div>
""" + hb("주택분 2026", "72만6천명", 100, hi=True, inside=True) + hb("주택분 2025", "54만명", 74.4, inside=True) + hb("1세대 1주택 2026", "23만1천명", 31.8, hi=True) + hb("1세대 1주택 2025", "약 15만1천명", 20.8) + """
  <div class="note" style="margin-top:12px">※ 재정경제부 11/26 발표 보도 · 2025 1주택은 증가율 53.0%로 역산</div>
</div>""" + foot()

cards["03-rate"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1주택자 세금이 가장 많이 늘었다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">작년 대비 고지세액 증가율</div>
""" + hb("1세대 1주택 (3,660억)", "+118%", 100, hi=True, inside=True) + hb("서울 주택분 (1조3,390억)", "+62.2%", 52.7, inside=True) + hb("다주택자 (9,670억)", "+60.1%", 50.9, inside=True) + hb("주택분 전체 (2조3천억)", "+35.3%", 29.9) + """
  <div class="note" style="margin-top:12px">※ 집단 합계 비교 · 1주택자 1인당 평균은 158만6천원(+42.4%)</div>
</div>""" + foot()

cards["04-seoul"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">늘어난 몫은 대부분 서울</h1>
  <div style="font-size:27px;color:var(--mute)">서울 주택분 종부세 (2026년 고지)</div>
  <div class="tl">""" + tlrows([
    ("45만9천명", "서울 고지 인원", "작년보다 40.1%↑ · 약 13만명 증가"),
    ("1조3,390억", "서울 고지 세액", "8,253억에서 62.2%↑"),
    ("9천명", "과세표준 25억 초과", "121.7%↑ · 세액 96.3%↑"),
], pad=18) + """</div>
  <div class="note" style="margin-top:12px">※ 서울 공동주택 공시가격 올해 18.6% 상승</div>
</div>""" + foot()

cards["05-2027"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">2027년, 공시가 26억이 갈림길</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">실거주 1주택 과세표준 · 공시가격 그대로 가정</div>
""" + hb("공시 30억 · 내년 (14억·70%)", "11억2천만", 100, hi=True, inside=True) + hb("공시 30억 · 올해 (12억·60%)", "10억8천만", 96.4, inside=True) + hb("공시 16억 · 올해", "2억4천만", 21.4) + hb("공시 16억 · 내년", "1억4천만", 12.5, hi=True) + """
  <div class="note" style="margin-top:12px">※ 11/30 상임위 통과안 · 본회의 전 · 세율·세액공제 제외</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:48px;margin-bottom:24px">종부세 고지서, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("분납은 250만원 초과", "12월 15일까지 신청, 나머지는 2027년 6월 15일"),
    ("주택 수와 공시가격", "1세대 1주택 여부·합산배제 대상 확인"),
    ("내년 공제는 본회의 뒤", "실거주 14억·비거주 12억·비율 70%"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 세무 자문이 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">2026 종부세 고지서</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">올해 종부세,<br>얼마나 늘었나</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">받은 사람 18만7천명 더</span><br>
    <span style="white-space:nowrap">12월 15일까지 내요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 얼마 · 왜 · 내년 · 볼 것</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"집 한 채인데 나도 내요?"</div>
    <div class="a gtx">한 채만 가진 사람도 8만명 늘었어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    작년 약 15만명 → 올해 <b style="white-space:nowrap">23만1천명</b>.
    나라가 매긴 집값이 12억원을 넘으면 받아요.</div>
</div>""" + foot()

insta["03-howmuch"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">집 한 채 가진 사람 평균</div>
  <div class="bignum gtx" style="margin-top:10px">158만</div>
  <div class="bigcap">6천원이에요 (작년 111만원쯤)</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    한 달로 치면 <b style="white-space:nowrap">13만원</b>쯤 나가는 셈이에요.</div>
</div>""" + foot()

insta["04-why"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 이렇게 늘었어요?"</div>
    <div class="a gtx">나라가 매기는 집값이 올랐어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    서울은 올해 <b>18.6%</b> 올랐어요.
    고지서 받은 100명 중 <b style="white-space:nowrap">63명이 서울</b>이에요.</div>
</div>""" + foot()

insta["05-next"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">내년, 직접 사는 집 한 채라면</div>
  <div class="bignum gtx" style="margin-top:10px">14억</div>
  <div class="bigcap">까지는 빼고 계산해요 (지금 12억)</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    다만 매기는 비율이 60%에서 70%로 올라
    <b>아주 비싼 집</b>은 더 낼 수 있어요. 국회 표결이 남았어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">고지서 받으면 이것부터</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("나눠 낼 수 있는지", "250만원 넘으면 12월 15일까지 신청"),
    ("집 수가 맞는지", "잘못 잡히면 세금이 달라져요"),
    ("내는 날", "12월 15일까지, 늦으면 가산세"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
