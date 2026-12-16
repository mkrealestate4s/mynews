# -*- coding: utf-8 -*-
"""2026-12-17 #162 서초 롯데캐슬 아트팰리스 청약 결과. 수치는 gen162.py 와 같다. AI 표지는 사용자가 다른 도구로 만든 그림을 넣었다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "sap1217"
DATEK = "2026-12-17"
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

cards["01-cover"] = ai_cover.cover_art_html("2026-12-17-seocho-artpalace-result") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 15일 1순위 · 청약홈 집계</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">서초 롯데캐슬<br>아트팰리스 1순위 마감</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    평균 <span class="gtx" style="white-space:nowrap">24.5대 1</span>, 46㎡는 <span style="white-space:nowrap">64.1대 1</span><br>
    <span style="white-space:nowrap">당첨자 발표 12월 23일</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">특공 · 타입 · 분양가 · 비교 · 체크</div>
</div>""" + foot()

cards["02-special"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">특공은 생애최초에 몰렸다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">특별공급 유형별 경쟁률 (대 1)</div>
""" + hb("39㎡B 생애최초 (2가구)", "372.5", 100, hi=True, inside=True) + hb("생애최초 전체 (7가구)", "210.7", 56.6, hi=True, inside=True) + hb("특공 평균 (54가구)", "38.1", 10.2) + hb("신혼부부 (19가구)", "20.1", 5.4) + """
  <div class="bigcap" style="margin-top:22px">신청 2,056건 중 <b class="gtx" style="white-space:nowrap">72%가 생애최초</b></div>
  <div class="note" style="margin-top:12px">※ 청약홈 집계 보도 12/15 기준</div>
</div>""" + foot()

cards["03-types"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">방 두 개 46㎡가 64대 1</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">1순위 주택형별 경쟁률 (대 1)</div>
""" + hb("46㎡ (9가구 · 577명)", "64.1", 100, hi=True, inside=True) + hb("39㎡B", "39.8", 62.1, inside=True) + hb("1순위 평균 (92가구)", "24.5", 38.2, inside=True) + hb("37㎡B", "22.4", 34.9, inside=True) + hb("37㎡C", "6.0", 9.4) + """
  <div class="note" style="margin-top:12px">※ 35㎡·37㎡A는 보도에서 확인 안 됨</div>
</div>""" + foot()

cards["04-price"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">서초구 평균의 절반 값</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">3.3㎡당 가격 (만원)</div>
""" + hb("디에이치 반포124 분양가", "9,768", 100, inside=True) + hb("서초구 평균 매매가", "9,616", 98.4, inside=True) + hb("아트팰리스 분양가", "5,029", 51.5, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">46㎡ 분양가 <b class="gtx" style="white-space:nowrap">11억7,340만원</b></div>
  <div class="note" style="margin-top:12px">※ 서초구 평균은 롯데건설 제시값 · 주변 같은 면적 비교 아님</div>
</div>""" + foot()

cards["05-compare"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">올해 평균의 2.6배</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">청약 경쟁률 비교 (대 1)</div>
""" + hb("아트팰리스 특공", "38.1", 100, hi=True, inside=True) + hb("아트팰리스 1순위", "24.5", 64.3, hi=True, inside=True) + hb("10대 건설사 1순위 평균 (1~11월)", "9.27", 24.3, inside=True) + hb("세종 엘 수자인 1순위", "7.99", 21.0, inside=True) + """
  <div class="note" style="margin-top:12px">※ 10대 건설사 평균은 파이낸셜뉴스 12/14 보도</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">아트팰리스 청약자, 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("12월 23일 발표", "청약홈에서 당첨 여부와 가점 커트라인"),
    ("계약금 1억1,734만원", "46㎡ 기준 · 1월 4~6일 계약 · 잔금 90%"),
    ("반포124 공고", "재당첨 제한이 걸리는지 공고문 확인"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">서초 반값 분양, 결과 나왔어요</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">서초 롯데캐슬<br>아트팰리스</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">92집에 2,257명</span><br>
    <span style="white-space:nowrap">발표는 12월 23일</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">몇 명 · 어느 평수 · 얼마 · 다음</div>
</div>""" + foot()

insta["02-people"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">100명이 넣으면 붙는 사람</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">약 4명</div>
  <div class="bigcap">일반 청약 평균으로 보면</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    가장 넓은 46㎡는 <b>100명 중 1.6명</b>.
    방 두 개 나오는 평수에 몰렸어요.</div>
</div>""" + foot()

insta["03-first"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"누가 제일 많이 넣었어요?"</div>
    <div class="a gtx">집 처음 사는 사람이요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    생애최초 7집에 <b>1,475명</b>이 넣었어요.
    한 집에 210명꼴이에요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"얼마 있어야 해요?"</div>
    <div class="a gtx">46㎡면 계약 때 1억1,734만원.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    나머지 <b>10억5,606만원</b>은 입주 때 한 번에 내요.
    중간에 나눠 내는 돈이 없어요.</div>
</div>""" + foot()

insta["05-next"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">다음 서초 청약은</div>
  <div style="font-size:80px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">반포124</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    오늘 공고 예정, 28일 특별공급(보도 기준).
    아트팰리스 붙으면 넣을 수 있는지 공고문에서 봐요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("12월 23일", "청약홈에서 당첨 확인"),
    ("잔금 계획", "입주 때 90%를 한 번에 내요"),
    ("반값의 기준", "서초구 전체 평균과 비교한 값이에요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
