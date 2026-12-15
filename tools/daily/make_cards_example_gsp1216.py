# -*- coding: utf-8 -*-
"""2026-12-16 #161 2027 공시가격 열람. 수치는 gen161.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "gsp1216"
DATEK = "2026-12-16"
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
ART = ai_cover.cover_art_html("2026-12-16-gongsi-2027-standard")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 16일 열람 시작 · 국토교통부</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">2027 공시가격<br>오늘부터 열람</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    서울 단독주택 <span class="gtx" style="white-space:nowrap">5.45% 상승</span><br>
    <span style="white-space:nowrap">의견제출은 1월 4일까지</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">전국 · 시도 · 일정 · 예시 · 체크</div>
</div>""" + foot()

cards["02-rise"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">주택도 땅도, 작년보다 더 올랐다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">전국 공시가격 상승률 (%)</div>
""" + hb("표준주택 2026", "2.51", 69.0, inside=True) + hb("표준주택 2027", "2.83", 77.7, hi=True, inside=True) + hb("표준지(땅) 2026", "3.35", 92.0, inside=True) + hb("표준지(땅) 2027", "3.64", 100, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">시세반영률은 그대로, <b class="gtx" style="white-space:nowrap">오른 건 시세</b></div>
  <div class="note" style="margin-top:12px">※ 2027년은 국토부 발표 '안' · 1월 22일 확정</div>
</div>""" + foot()

cards["03-region"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">서울 단독주택, 전국의 두 배</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">시도별 표준주택 상승률 (%)</div>
""" + hb("서울", "5.45", 100, hi=True, inside=True) + hb("전국", "2.83", 51.9, inside=True) + hb("경기", "2.59", 47.5, inside=True) + hb("부산", "1.76", 32.3) + hb("인천", "1.36", 25.0) + """
  <div class="note" style="margin-top:12px">※ 땅값(표준지)도 서울 5.37%로 1위</div>
</div>""" + foot()

cards["04-date"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">열람·의견제출, 1월 4일까지</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:10px">2027 표준 공시가격 일정</div>
  <div class="tl">""" + tlrows([
    ("12월 16일", "열람 시작", "공시가격알리미 · 구청 민원실"),
    ("1월 4일", "의견제출 마감", "근거 자료와 함께"),
    ("1월 22일", "확정 공시", "심의 뒤 관보"),
    ("봄", "내 집 개별 가격 · 아파트", "다시 열람 기회"),
]) + """</div>
  <div class="note" style="margin-top:10px">※ 국토교통부 보도자료 12/15 기준</div>
</div>""" + foot()

cards["05-example"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">공시가 5억 집이면, 이만큼</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">평균 상승률을 그대로 적용하면</div>
""" + hb("서울 5.45%", "+2,725만", 100, hi=True, inside=True) + hb("전국 2.83%", "+1,415만", 51.9, inside=True) + hb("경기 2.59%", "+1,295만", 47.5, inside=True) + hb("부산 1.76%", "+880만", 32.3) + """
  <div class="note" style="margin-top:12px">※ 단순 예시 계산 · 실제 가격은 집마다 다르다</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">2027 공시가격, 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("열람", "공시가격알리미에서 주변 표준 가격 보기"),
    ("의견제출", "시세와 다르면 근거와 함께 1월 4일까지"),
    ("봄 개별 공시", "내 집 가격 · 아파트는 봄에 다시 열람"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 세무 상담이 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">단독주택 · 땅 가진 분</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">2027 공시가격<br>오늘 나왔어요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">서울 단독주택 5.45%</span><br>
    <span style="white-space:nowrap">1월 4일까지 확인</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마 · 어디 · 언제 · 내 집</div>
</div>""" + foot()

insta["02-people"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">작년에 1억이던 서울 단독주택 공시가가</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">+545만원</div>
  <div class="bigcap">올라요 (평균으로 보면)</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    전국 평균은 <b>+283만원</b>.
    서울이 두 배 가까이 더 올랐어요.</div>
</div>""" + foot()

insta["03-why"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 또 올라요?"</div>
    <div class="a gtx">시세가 올라서예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    정부는 시세의 몇 %로 매길지(반영률)는 <b>그대로</b> 뒀어요.
    집값이 오른 만큼만 따라 올랐어요.</div>
</div>""" + foot()

insta["04-where"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"어디서 봐요?"</div>
    <div class="a gtx">공시가격알리미에서 주소로 검색해요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    너무 높다 싶으면 <b>1월 4일</b>까지 의견을 낼 수 있어요.
    구청 민원실에서도 돼요.</div>
</div>""" + foot()

insta["05-apt"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">아파트 공시가격은</div>
  <div style="font-size:84px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">3월에 따로</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    이번엔 단독주택과 땅만 나왔어요.
    내 집 개별 가격도 봄에 다시 볼 수 있어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공시가 확인", "세금은 시세가 아니라 공시가로 매겨요"),
    ("단독은 낮게", "같은 값 아파트보다 공시가가 낮아요"),
    ("1월 22일", "확정 가격은 이날 나와요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
