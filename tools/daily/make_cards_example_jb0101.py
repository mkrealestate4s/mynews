# -*- coding: utf-8 -*-
"""2027-01-01 #177 종부세 실거주 14억 공제 시행. 수치는 gen_example_177.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jb01"
DATEK = "2027-01-01"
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
ART = (BASE / "art/2027-01-01-jongbu-14-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2027-01-01-jongbu-14") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">2027년 1월 1일 시행 · 오늘부터</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">종부세 14억 공제,<br>안 사는 집은 12억</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">직접 사는 1주택자만 +2억</span><br>
    <span style="white-space:nowrap">비율 하한 60% → 70%</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">대상 · 계산 · 비율 · 일정 · 체크</div>
</div>""" + foot()

cards["02-who"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">14억은 직접 사는 1주택자만</h1>
  <div class="tl">
""" + tlrows([
    ("실거주", "기본공제 14억원", "12억원에서 2억원 상향"),
    ("비거주", "기본공제 12억원 그대로", "정부 원안 9억원은 철회"),
    ("예외", "불가피한 사유 최대 4년", "취학 · 근무 · 질병 (정부안 3년)"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 종부세법 개정안 국회 통과(2026년 12월 2일) 보도 · 세부 요건은 시행령</div>
</div>""" + foot()

cards["03-calc"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">공시가 16억, 과세표준이 갈린다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">(공시가 − 공제) × 공정시장가액비율</div>
""" + hb("2026년 · 공제 12억 × 60%", "2억4,000만", 85.7, inside=True) + hb("2027 실거주 · 14억 × 70%", "1억4,000만", 50, hi=True) + hb("2027 비거주 · 12억 × 70%", "2억8,000만", 100, hi=True, inside=True) + """
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">같은 집, 실거주와 비거주가 <span class="gtx">두 배</span></div>
  <div class="note" style="margin-top:10px">※ 2027년 비율은 법정 하한 70% 가정 · 세액이 아닌 과세표준</div>
</div>""" + foot()

cards["04-ratio"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:20px">공정시장가액비율 하한 70%</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">지금까지 하한</div><div class="dv">60%</div><div class="ds">공시가 30억 실거주 9억6,000만</div></div>
    <div class="box"><div class="dl">개정 뒤 하한</div><div class="dv gtx">70%</div><div class="ds">같은 집 11억2,000만</div></div>
  </div>
  <div class="qbox">
    <div class="q">그래서 세금이 줄까?</div>
    <div class="a">비싼 집일수록 <span class="gtx" style="white-space:nowrap">공제 효과 상쇄</span></div>
  </div>
  <div class="note" style="margin-top:16px">※ 과세표준 단순 계산 · 연도별 실제 비율은 시행령</div>
</div>""" + foot()

cards["05-when"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">고지서는 6월 1일 기준이다</h1>
  <div class="tl">
""" + tlrows([
    ("1월 1일", "개정 종부세법 시행", "오늘부터"),
    ("3~4월", "공동주택 공시가격", "열람안 확인 · 의견 제출"),
    ("6월 1일", "과세기준일", "이날 가진 집 · 실거주로 판단"),
    ("12월", "고지서 · 납부", "1~15일 납부"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 양도세 장기보유특별공제는 2028년부터 거주 중심(보도)</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">종부세 6월 1일 전에 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("실거주 여부", "직접 사는지 · 떠났다면 사유와 기간이 4년 안인지"),
    ("공시가격 열람", "3월 열람안에서 내 집 가격 확인 · 이견은 의견 제출"),
    ("시행령 비율", "올해 비율 · 실거주 요건이 정해지면 다시 계산"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 세무 자문이 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2027 · 1월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">집 한 채 가진 분</div>
  <h1 class="serif gtx" style="font-size:64px;margin:16px 0 28px;line-height:1.22">종부세<br>오늘부터 바뀌어요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">직접 살면 14억까지 빼 줘요</span><br>
    <span style="white-space:nowrap">세 준 집은 12억 그대로</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 얼마나 · 언제</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"집 한 채면 다 14억이에요?"</div>
    <div class="a gtx">아니요, 직접 살아야 해요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    집을 <b>세 주고</b> 다른 곳에 살면 예전처럼 <b>12억</b>까지만 빼 줘요.</div>
</div>""" + foot()

insta["03-calc"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">16억짜리 집이라면 세금 매기는 돈이</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">두 배</div>
  <div class="bigcap">사는 집 1억4천 · 세 준 집 2억8천</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    같은 집인데 <b>사느냐 안 사느냐</b>로 갈려요.</div>
</div>""" + foot()

insta["04-ratio"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">그런데 세금 매기는 비율도</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">60→70%</div>
  <div class="bigcap">최소 기준이 올라가요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    비싼 집일수록 <b>덜 줄어들 수</b> 있어요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 언제부터 덜 내요?"</div>
    <div class="a gtx">올해 12월 고지서부터요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    <b>6월 1일</b>에 누가 어떤 집을 가졌는지로 정해요.
    작년에 낸 세금은 예전 기준이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">6월 1일 전에 체크</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("직접 사나", "세 줬다면 12억 기준"),
    ("내 집 공시가격", "3월에 미리 확인"),
    ("집 사고팔 날짜", "6월 1일 전후로 갈려요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
