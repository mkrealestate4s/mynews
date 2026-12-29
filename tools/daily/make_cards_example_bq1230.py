# -*- coding: utf-8 -*-
"""2026-12-30 #175 디에이치 반포124 청약 Q&A. 수치는 gen_example_175.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "bq30"
DATEK = "2026-12-30"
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
ART = (BASE / "art/2026-12-30-banpo124-qna-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-30-banpo124-qna") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">1월 4일 특공 · 5일 서울 1순위</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">디에이치 반포124<br>59㎡냐 84㎡냐</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">물량은 84㎡ 1,358가구</span><br>
    <span style="white-space:nowrap">추첨 비율은 59㎡가 두 배</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">일정 · 면적 · 추첨 · 현금 · 체크</div>
</div>""" + foot()

cards["02-when"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">디에이치 반포124 청약 일정</h1>
  <div class="tl">
""" + tlrows([
    ("1월 4일", "특별공급 930가구", "신혼부부 · 생애최초 · 다자녀 등"),
    ("1월 5일", "1순위 서울", "서울 2년 이상 거주자 우선"),
    ("1월 6일", "1순위 기타지역", "경기 · 인천 거주자"),
    ("1월 13일", "당첨자 발표", "재당첨 제한 10년"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 2순위 1월 7일 · 보도 기준, 공고문으로 확인</div>
</div>""" + foot()

cards["03-size"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">물량은 84㎡가 다섯 배</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">일반분양 1,801가구 중 면적별</div>
""" + hb("84㎡", "1,358가구", 100, hi=True, inside=True) + hb("59㎡", "279가구", 20.5) + """
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">추첨 <span class="gtx">비율</span>은 59㎡가 84㎡의 약 두 배</div>
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">추첨 <span class="gtx">가구 수</span>는 84㎡가 약 2.5배</div>
  <div class="note" style="margin-top:10px">※ 파이낸셜뉴스 · 뉴시스(12월 24~25일) 보도 기준</div>
</div>""" + foot()

cards["04-draw"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:8px">가점이 낮으면 추첨 280가구</h1>
  <div style="font-size:27px;color:var(--mute)">일반공급 871가구의 나눔</div>
  <div class="duo">
    <div class="box"><div class="dl">추첨</div><div class="dv gtx">280가구</div><div class="ds">일반공급의 약 3분의 1</div></div>
    <div class="box"><div class="dl">가점 커트라인 전망</div><div class="dv">69점</div><div class="ds">4인 가구 만점 수준</div></div>
  </div>
  <div style="font-size:30px;font-weight:700;margin-top:26px;word-break:keep-all">1주택자 추첨 조건은 <span class="gtx">공고문 원문</span>으로</div>
  <div class="note" style="margin-top:14px">※ 커트라인은 보도 속 전망 · 확정 아님</div>
</div>""" + foot()

cards["05-cash"] = top("05") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">계약금만 6억원대</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">84㎡ 분양가</div><div class="dv">31.6~34.8억</div><div class="ds">층 · 타입별 범위</div></div>
    <div class="box"><div class="dl">계약금 20%</div><div class="dv gtx">6.3~7.0억</div><div class="ds">당첨 직후 계약 때</div></div>
  </div>
  <div class="qbox">
    <div class="q">대출 2억이 나와도</div>
    <div class="a">최저가 기준 <span class="gtx" style="white-space:nowrap">29억6,040만원</span>은 내 돈</div>
  </div>
  <div class="note" style="margin-top:16px">※ 후분양 · 내년 말 준공 전 잔금 · 25억 초과 주담대 2억</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">디에이치 반포124 청약 전 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내 순위와 거주 기간", "서울 2년 이상 5일 · 경기 · 인천 6일"),
    ("넣을 면적과 내 가점", "가점이 낮으면 추첨 280가구 · 세대 중복 주의"),
    ("계약금과 잔금 마련", "84㎡ 계약금 6억원대 · 내년 말 전 잔금"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">반포 청약 넣을 분, 닷새 남았어요</div>
  <h1 class="serif gtx" style="font-size:64px;margin:16px 0 28px;line-height:1.22">디에이치 반포124<br>어디에 넣을까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">1월 4일 특공, 5일 서울 1순위</span><br>
    <span style="white-space:nowrap">발표는 1월 13일</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">면적 · 추첨 · 돈</div>
</div>""" + foot()

insta["02-size"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"59㎡랑 84㎡, 어디가 많아요?"</div>
    <div class="a gtx">84㎡가 1,358집, 59㎡는 279집이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    두 면적만 놓고 100집이면 <b>84㎡가 83집</b>, 59㎡는 17집꼴이에요.
    그래서 59㎡는 경쟁이 더 셀 수도 있어요.</div>
</div>""" + foot()

insta["03-draw"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">점수 말고 뽑기로 정하는 집</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">280집</div>
  <div class="bigcap">일반공급의 약 3분의 1이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    점수로 뽑는 쪽은 <b>4인 가족 만점(69점)</b>은 돼야 한다는 전망이에요.</div>
</div>""" + foot()

insta["04-cash"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">84㎡ 당첨되면 바로 내는 돈</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:110px">6억원대</div>
  <div class="bigcap">분양가 31.6억~34.8억의 20%예요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    대출은 <b>2억까지</b>라 나머지는 거의 내 돈이에요.</div>
</div>""" + foot()

insta["05-rule"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"일단 넣고 안 하면 되죠?"</div>
    <div class="a gtx">당첨되면 10년 동안 다른 청약 당첨이 막혀요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    포기해도 당첨 기록은 남아요.
    <b>돈 계획</b>부터 세우고 넣는 게 좋아요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">반포124 넣기 전에 체크</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("서울 2년 넘게 살았나", "그럼 5일, 아니면 6일 접수예요"),
    ("내 점수는 몇 점인가", "낮으면 뽑기 280집을 노려요"),
    ("계약금 6억원대 있나", "내년 말 전에 잔금까지 내야 해요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
