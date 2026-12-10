# -*- coding: utf-8 -*-
"""2026-12-10 #156 주담대 위험가중치. 수치는 gen156.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "mrw"
DATEK = "2026-12-11"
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
ART = ai_cover.cover_art_html("2026-12-11-mortgage-riskweight")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute);font-weight:500">금융위 12월 10일 발표 · 2027년 1분기부터</div>
  <h1 class="serif gtx" style="margin:12px 0 22px;line-height:1.2">주담대 위험가중치<br>최대 4배</h1>
  <div style="font-size:33px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">은행 자본 계산 기준이 바뀐다</span><br>
    <span class="gtx" style="white-space:nowrap">내 한도가 바로 줄진 않는다</span></div>
</div>""" + foot()

cards["02-rule"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이런 주담대가 고위험으로</h1>
  <div style="font-size:27px;color:var(--mute)">조건을 함께 넘을 때 적용되는 배수</div>
  <div class="tl">""" + tlrows([
    ("3배", "대출 4억 초과 + DSR 35% 초과", "지금 2배에서 올라간다"),
    ("4배", "집값 25억 초과 + LTV 40% 초과", "가장 높은 배수"),
    ("3배", "집값 15억~25억 + LTV 40% 초과", "15억 이하는 LTV 60% 초과 때 2배"),
    ("2.5배", "3주택 이상 보유자", "새로 받는 대출에만"),
], pad=16) + """</div>
</div>""" + foot()

cards["03-income"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">5억 빌리면 연소득 8,184만원이 경계</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">DSR 35%가 되는 연소득 (예시 계산)</div>
""" + hb("4억 대출", "6,547만원", 50) + hb("5억 대출", "8,184만원", 62.5, hi=True) + hb("6억 대출", "9,821만원", 75) + hb("8억 대출", "1억3,095만원", 100, inside=True) + """
  <div class="note" style="margin-top:14px">※ 금리 4%·30년 원리금균등·다른 대출 없음 가정 · 실제 DSR은 은행 상담으로</div>
</div>""" + foot()

cards["04-limit"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"내 대출 한도도 줄어요?"</div>
    <div class="a gtx">한도·금리는 그대로.</div>
  </div>
  <div style="font-size:30px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    바뀌는 건 <b>은행이 쌓을 자본</b>이다.<br>다만 은행이 고액 대출을 <b>덜 내주거나</b><br>심사를 <b>깐깐하게</b> 할 수는 있다.</div>
</div>""" + foot()

cards["05-next"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">언제부터, 무엇이 남았나</h1>
  <div style="font-size:27px;color:var(--mute)">주담대 위험가중치 강화 일정</div>
  <div class="tl">""" + tlrows([
    ("12월 10일", "금융위 발표", "8·13 대책 후속"),
    ("그다음", "시행세칙 개정", "은행업 감독업무 시행세칙"),
    ("2027년 1분기", "은행 업무보고서부터", "기존 대출 잔액에도 계산"),
    ("상반기까지", "지방 스트레스 DSR", "2단계 그대로 유지"),
], pad=16) + """</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">주담대 받기 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내 DSR", "다른 대출까지 넣어 35% 넘는지"),
    ("대출 4억원 넘는지", "4억 아래면 고위험 기준을 피한다"),
    ("은행별 승인 조건", "한도 규정이 같아도 심사는 다를 수 있다"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">주담대 위험가중치 뉴스</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">대출 규제 기사,<br>내 대출도 줄까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">은행이 쌓을 돈이 늘고</span><br>
    <span style="white-space:nowrap">내 한도는 그대로예요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 내 연봉 · 한도 · 볼 것</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"누구 대출이 위험하대요?"</div>
    <div class="a gtx">4억 넘게, 빠듯하게.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    <b>4억원 넘게</b> 빌리면서 1년 갚는 돈이
    연봉의 <b>35%를 넘는</b> 대출이에요.</div>
</div>""" + foot()

insta["03-salary"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">내 연봉이면 어디까지?</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">35% 선에 딱 맞는 연봉 (예시)</div>
""" + hb("4억 빌리면", "6,547만원", 50) + hb("5억 빌리면", "8,184만원", 62.5, hi=True) + hb("6억 빌리면", "9,821만원", 75) + """
  <div class="note" style="margin-top:14px">금리 4%, 30년, 다른 빚 없을 때 계산이에요</div>
</div>""" + foot()

insta["04-limit"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 내 대출이 줄어요?"</div>
    <div class="a gtx">바로 줄진 않아요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금 갚는 대출 금리도 <b>그대로</b>예요.
    다만 은행이 큰 대출을 <b>덜 내줄 수</b> 있어요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"언제부터예요?"</div>
    <div class="a gtx">내년 1~3월부터.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    은행이 <b>2027년 1분기</b>부터 새 기준으로 계산해요.
    지방 대출 계산은 <b>상반기까지</b> 그대로예요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">대출 상담 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("1년에 갚는 돈", "연봉의 35% 넘는지 물어봐요"),
    ("빌릴 금액", "4억원 아래로 맞출 수 있나 봐요"),
    ("은행 두세 곳", "같은 조건도 승인이 다를 수 있어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
