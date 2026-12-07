# -*- coding: utf-8 -*-
"""2026-12-08 #153 목동8단지 재건축 총회 D-4. 수치는 gen153.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "mk81208"
DATEK = "2026-12-08"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 12일 시공사 선정 총회</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">목동8단지 재건축<br>총회 D-4</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    대우건설 <span class="gtx" style="white-space:nowrap">단독, 3.3㎡당 954만</span><br>
    <span style="white-space:nowrap">분담금 최대 6년 유예 제안</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">흐름 · 공사비 · 유예 · 계획 · 체크</div>
</div>""" + foot()

cards["02-flow"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">12일 총회가 마지막 단계</h1>
  <div style="font-size:27px;color:var(--mute)">목동8단지 시공사 선정 흐름</div>
  <div class="tl">""" + tlrows([
    ("9월", "입찰 마감", "대우건설 단독 응찰 · 유찰"),
    ("10월", "우선협상대상자", "대우건설과 협상 시작"),
    ("12월 12일", "시공사 선정 총회", "조합원 투표로 최종 결정"),
    ("그다음", "도급 본계약", "공사비·금융조건 확정"),
], pad=16) + """</div>
  <div class="note" style="margin-top:10px">※ 10단지 95.9% · 13단지 95.7% 찬성으로 선정</div>
</div>""" + foot()

cards["03-cost"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3.3㎡당 954만원, 목동 최저</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">목동 재건축 3.3㎡당 공사비 (만원)</div>
""" + hb("4단지", "1,010", 100, inside=True) + hb("12·13·9단지", "980", 97, inside=True) + hb("8단지 조합 예정가", "965", 95.5, inside=True) + hb("8단지 대우건설 제안", "954", 94.5, hi=True, inside=True) + """
  <div class="note" style="margin-top:14px">※ 예정가보다 11만원 낮다 · 단순 환산 약 127억, 가구당 약 690만</div>
</div>""" + foot()

cards["04-defer"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">분담금 유예, 8단지만 6년</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">입주 뒤 분담금을 미룰 수 있는 기간</div>
""" + hb("8단지 대우건설 제안", "최대 6년", 100, hi=True, inside=True) + hb("6·12단지", "최대 4년", 66.7, inside=True) + hb("10·13단지", "조건 없음", 2) + """
  <div class="note" style="margin-top:18px">※ 유예는 면제가 아니다 · 이자 부담은 본계약에서 확인</div>
</div>""" + foot()

cards["05-plan"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1,847가구 49층, 공사비 1.1조</h1>
  <div style="font-size:27px;color:var(--mute)">목동8단지 재건축 계획 (확정 전)</div>
  <div class="tl">""" + tlrows([
    ("1,847가구", "10개 동", "심의 단계에서 바뀔 수 있다"),
    ("49층", "지하 4층 ~ 지상 49층", "써밋 디아보 목동(제안명)"),
    ("1.1조", "예정 공사비 약 1조1,119억", "가구당 약 6억원"),
    ("500억", "물가 상승분 부담", "착공 전까지, 대우 제안"),
], pad=16) + """</div>
  <div class="note" style="margin-top:10px">※ 12단지 가구당 약 6억3,700만 · 단순 나눗셈</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">목동8단지 총회 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("제안과 계약", "954만원·6년 유예는 제안 · 본계약에 들어가는지"),
    ("유예 이자", "미룬 분담금 이자는 누가 · 팔면 어떻게 되는지"),
    ("계획 변경", "1,847가구·49층은 심의에서 바뀔 수 있다"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">목동8단지 재건축</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">이번 주 금요일,<br>시공사 정해요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">분담금을 입주 뒤</span><br>
    <span style="white-space:nowrap">최대 6년 미루는 제안</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 얼마 · 미루기 · 볼 것</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"언제 정해져요?"</div>
    <div class="a gtx">12일 금요일 총회에서요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    입찰에 <b>대우건설 한 곳</b>만 들어왔어요.
    조합원 투표로 최종 결정해요.</div>
</div>""" + foot()

insta["03-cost"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">3.3㎡(1평) 짓는 데 드는 돈</div>
  <div class="bignum gtx" style="margin-top:10px">954만</div>
  <div class="bigcap">목동에서 나온 제안 중 가장 낮아요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    다른 단지는 <b>980만~1,010만</b>이었어요.</div>
</div>""" + foot()

insta["04-defer"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"분담금 6년 유예가 뭐예요?"</div>
    <div class="a gtx">입주 때 안 내고 나중에 내요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    옆 단지는 <b>4년</b>이거나 없었어요.
    다만 <b>면제는 아니에요</b>.</div>
</div>""" + foot()

insta["05-size"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">다시 지으면 (계획)</div>
  <div style="font-size:84px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">1,847가구</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    가장 높은 동은 <b>49층</b>이에요.
    심의에서 <b>바뀔 수 있어요</b>.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">목동 집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("제안인지 계약인지", "총회 뒤 본계약에서 정해져요"),
    ("미룬 돈의 이자", "누가 내는지 확인해요"),
    ("이사 시점", "이주는 아직 멀었어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
