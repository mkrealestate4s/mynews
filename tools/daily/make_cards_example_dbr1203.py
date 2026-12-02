# -*- coding: utf-8 -*-
"""2026-12-03 #147 디에이치 반포124 분양가 재심의 D-1. 수치는 gen_example_147.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "dbr"
DATEK = "2026-12-03"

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
  <div style="font-size:33px;color:var(--mute);font-weight:500">서초구 분양가심의위원회 · 12월 4일 오후 2시</div>
  <h1 class="serif gtx" style="font-size:70px;margin:14px 0 28px;line-height:1.2">디에이치 반포124<br>분양가 내일 재심의</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    조합 요구 3.3㎡당 <span class="gtx" style="white-space:nowrap">1억원 이상</span><br>
    모집공고 <span style="white-space:nowrap">아직 미정</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">비교 · 흐름 · 평형 · 자금 · 체크</div>
</div>""" + foot()

cards["02-vs"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">어느 값이든 옆 단지 절반 아래</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">전용 84㎡ 가격 비교 · 억원</div>
""" + hb("원베일리 실거래 (2025.6)", "72억", 100, inside=True) + hb("원베일리 실거래 (2025.3)", "70억", 97.2, inside=True) + hb("반포124 · 3.3㎡당 1억 (조합 요구)", "34억", 47.2, hi=True, inside=True) + hb("반포124 · 3.3㎡당 9,000만", "30.6억", 42.5, hi=True, inside=True) + hb("반포124 · 3.3㎡당 8,000만 (시장 전망)", "27.2억", 37.8, hi=True, inside=True) + """
  <div class="note" style="margin-top:10px">※ 반포124는 가정 계산 · 분양가 확정 전</div>
</div>""" + foot()

cards["03-when"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">보류에서 재심의까지</h1>
  <div style="font-size:27px;color:var(--mute)">디에이치 반포124 분양가 심의 흐름</div>
  <div class="tl">""" + tlrows([
    ("11월 18일", "첫 심의, 결론 보류", "가산비용 추가 검토 · 소명자료 요청"),
    ("11월 27일", "모집공고 예정일", "보류로 미뤄졌다"),
    ("12월 4일", "재심의 오후 2시", "여기서 3.3㎡당 상한이 나온다"),
    ("미정", "공고 · 특공 · 1순위", "재심의 뒤 다시 잡힌다"),
], pad=14) + """</div>
</div>""" + foot()

cards["04-gap"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1,000만원 차이가 84㎡에선</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:10px">3.3㎡당 단가가 1,000만원 움직이면</div>
  <div class="duo" style="flex-direction:column;gap:18px">
    <div class="box"><div class="dl">84㎡ (34평 가정)</div><div class="dv gtx">+3억4,000만</div>
      <div class="ds">8,000만~1억이면 27.2억~34억</div></div>
    <div class="box"><div class="dl">59㎡ (25평 가정)</div><div class="dv">+2억5,000만</div>
      <div class="ds">8,000만~1억이면 20억~25억</div></div>
  </div>
</div>""" + foot()

cards["05-cash"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">대출은 2억, 나머지는 내 돈</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">84㎡ 자기 돈 · 억원 (잔금 대출 2억 뺀 값)</div>
""" + hb("3.3㎡당 1억", "32억", 100, hi=True, inside=True) + hb("3.3㎡당 9,000만", "28.6억", 89.4, hi=True, inside=True) + hb("3.3㎡당 8,000만", "25.2억", 78.8, hi=True, inside=True) + """
  <div class="note" style="margin-top:14px">※ 분양가 25억 초과 시 주담대 2억 (보도) · 개인 한도는 은행</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:48px;margin-bottom:24px">재심의 뒤, 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("12월 4일 확정 단가", "3.3㎡당 얼마인지, 또 보류인지"),
    ("새 공고 날짜", "공고부터 1순위까지 열흘 남짓"),
    ("내 평형 자기 돈", "84㎡는 어느 값이든 대출 2억"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">반포 새 아파트 청약</div>
  <h1 class="serif gtx" style="font-size:70px;margin:16px 0 28px;line-height:1.22">가격이<br>내일 정해져요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">디에이치 반포124</span><br>
    <span style="white-space:nowrap">12월 4일 다시 심사</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">가격 · 날짜 · 필요한 돈</div>
</div>""" + foot()

insta["02-why"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 아직 안 나왔어요?"</div>
    <div class="a gtx">11월 심사에서 결론이 안 났어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    구청이 공사비 일부를 더 따져 보겠다고 했어요.
    그래서 <b>청약 날짜도 아직 없어요.</b></div>
</div>""" + foot()

insta["03-price"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">방 3개(84㎡) 예상 가격</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">27~34억</div>
  <div class="bigcap">어디서 정해지느냐에 따라 7억 차이</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    조합은 높게, 시장은 조금 낮게 봐요.
    내일 숫자가 <b>최고 가격</b>이 돼요.</div>
</div>""" + foot()

insta["04-next"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">바로 옆 원베일리 같은 크기</div>
  <div class="bignum gtx" style="margin-top:10px">70억대</div>
  <div class="bigcap">작년에 실제로 팔린 값이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    어느 쪽으로 정해져도 <b>절반이 안 돼요.</b>
    다만 1년 전 거래라 지금 값은 달라요.</div>
</div>""" + foot()

insta["05-cash"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">25억 넘는 집, 은행에서 빌릴 수 있는 돈</div>
  <div class="bignum gtx" style="margin-top:10px">2억</div>
  <div class="bigcap">방 3개면 25억 넘게 내 돈이 필요해요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    작은 집(59㎡)은 25억 아래면 <b>4억까지</b>라고 해요.
    내 한도는 은행에 꼭 물어봐요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">청약 준비하며 볼 것</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내일 가격 발표", "또 미뤄지는지도 같이 봐요"),
    ("내 돈 계산", "대출 빼고 얼마 있는지"),
    ("통장·집 확인", "통장 2년, 집 없는지 미리"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
