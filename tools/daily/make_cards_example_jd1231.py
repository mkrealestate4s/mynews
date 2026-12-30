# -*- coding: utf-8 -*-
"""2026-12-31 #176 전세대출 비거주 1주택자 D-1. 수치는 gen_example_176.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jd31"
DATEK = "2026-12-31"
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
ART = (BASE / "art/2026-12-31-jeonse-loan-d1-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-31-jeonse-loan-d1") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">2027년 1월 1일 시행 · D-1</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">전세대출, 내일부터<br>비거주 1주택자 막힌다</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">새 대출 · 만기 연장 모두 제한</span><br>
    <span style="white-space:nowrap">보증비율 80% → 70%</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">대상 · 오늘과 내일 · 보증비율 · 계산 · 체크</div>
</div>""" + foot()

cards["02-who"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이 세 가지가 겹치면 막힌다</h1>
  <div class="tl">
""" + tlrows([
    ("조건 1", "수도권·규제지역 아파트 1채", "부부 합산 기준"),
    ("조건 2", "그 집을 세 줬다", "가족에게 세 준 경우는 제외"),
    ("조건 3", "부부 모두 산 적이 없다", "하루라도 살았으면 대상 아님"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 빌라 · 오피스텔 · 지방 아파트는 대상 아님 · 금융위 8·13 대책</div>
</div>""" + foot()

cards["03-when"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">오늘과 내일, 무엇이 갈리나</h1>
  <div class="tl">
""" + tlrows([
    ("12월 31일", "종전 기준 마지막 날", "갱신계약서는 사본까지 챙기기"),
    ("1월 1일", "제한 시행", "신규 대출 · 만기 연장 막힘"),
    ("퇴거 예정", "최대 6개월 단기 연장", "들어갈 날짜를 맞추는 동안"),
    ("임대차 승계", "그 계약 끝날 때까지 연장", "세입자 낀 채로 산 경우"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 갱신계약 경과조치는 보도 인용 · 거래 은행에서 확인</div>
</div>""" + foot()

cards["04-ratio"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1주택자 보증비율, 10%p 낮아진다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">보증기관이 책임지는 몫</div>
""" + hb("수도권 · 12월까지", "80%", 80) + hb("수도권 · 1월부터", "70%", 70, hi=True, inside=True) + hb("지방 · 12월까지", "90%", 90) + hb("지방 · 1월부터", "80%", 80, hi=True, inside=True) + """
  <div style="font-size:30px;font-weight:700;margin-top:16px;word-break:keep-all">무주택자는 <span class="gtx">그대로</span></div>
  <div class="note" style="margin-top:10px">※ 금융위원회 금융 종합대책(2026년 8월 13일)</div>
</div>""" + foot()

cards["05-calc"] = top("05") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:20px">4억 빌리면 은행 몫 +4천만원</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">12월까지 (80%)</div><div class="dv">8,000만</div><div class="ds">보증 3억2천만원</div></div>
    <div class="box"><div class="dl">1월부터 (70%)</div><div class="dv gtx">1억2,000만</div><div class="ds">보증 2억8천만원</div></div>
  </div>
  <div class="qbox">
    <div class="q">그래서 내 대출은?</div>
    <div class="a">금리 · 한도 변화는 <span class="gtx" style="white-space:nowrap">은행마다 다름</span></div>
  </div>
  <div class="note" style="margin-top:16px">※ 수도권 1주택자 4억원 가정 · 보증비율만 곱한 단순 계산</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전세대출 1월 1일 전에 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("세 조건이 겹치는지", "수도권 아파트 · 세 줬는지 · 부부 모두 산 적 없는지"),
    ("갱신계약서와 만기일", "오늘까지 쓴 계약서 챙기고 은행에 종전 기준 묻기"),
    ("실거주 이력 서류", "하루라도 살았다면 주민등록초본 준비"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 금융 자문이 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">집 한 채 세 주고 전세 사는 분</div>
  <h1 class="serif gtx" style="font-size:64px;margin:16px 0 28px;line-height:1.22">전세대출<br>내일부터 바뀌어요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">1월 1일부터</span><br>
    <span style="white-space:nowrap">새로 받기도, 연장도 막혀요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 언제 · 얼마나</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"저도 해당돼요?"</div>
    <div class="a gtx">세 가지가 다 맞으면요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    서울·수도권에 <b>아파트 한 채</b>가 있고, 그 집을 <b>세 줬고</b>,
    부부 둘 다 <b>그 집에 산 적이 없을 때</b>예요.</div>
</div>""" + foot()

insta["03-live"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">그 집에 산 적이 있다면</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">하루라도</div>
  <div class="bigcap">살았으면 대상이 아니에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    빌라·오피스텔, 지방 아파트도 <b>대상이 아니에요.</b></div>
</div>""" + foot()

insta["04-ratio"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">해당 안 되는 집 한 채 주인도</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">80→70%</div>
  <div class="bigcap">보증해 주는 몫이 줄어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    4억 빌리면 은행이 떠안는 돈이 <b>4천만원</b> 늘어요.</div>
</div>""" + foot()

insta["05-today"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"오늘 갱신했는데요?"</div>
    <div class="a gtx">계약서 꼭 챙기고, 은행에 먼저 물어보세요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해 안에 갱신하면 <b>예전 기준</b>을 적용받을 수 있다는 보도가 있어요.
    은행마다 다를 수 있어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전세 연장 전에 체크</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("세 가지가 다 맞나", "아파트 한 채 · 세 줬나 · 산 적 없나"),
    ("만기가 언제인가", "가까우면 은행 상담부터"),
    ("산 적이 있나", "그 기간 주민등록초본 준비"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
