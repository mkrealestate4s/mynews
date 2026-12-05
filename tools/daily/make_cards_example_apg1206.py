# -*- coding: utf-8 -*-
"""2026-12-06 #151 압구정 현대 185억 실거래 공개 누락. 수치는 gen151.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "apg1206"
DATEK = "2026-12-06"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">압구정 현대7차 245.2㎡ · 7월 4일 계약</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">압구정 185억,<br>151일 만에 공개</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    신고 기한은 <span class="gtx" style="white-space:nowrap">계약 후 30일</span><br>
    <span style="white-space:nowrap">원인은 아직 확인 전</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">흐름 · 현대2차 · 3.3㎡당 · 이유 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">계약부터 공개까지 151일</h1>
  <div style="font-size:27px;color:var(--mute)">압구정 현대7차 245.2㎡ 12층 · 185억원</div>
  <div class="tl">""" + tlrows([
    ("7월 4일", "매매계약", "토지거래허가 받은 뒤 계약"),
    ("10월 30일", "소유권이전등기 접수", "구청 신고필증 발급"),
    ("12월 1일", "누락 보도", "공개시스템에 없었다"),
    ("12월 2일", "공개", "보도 하루 뒤 (후속 보도)"),
], pad=14) + """</div>
  <div class="note" style="margin-top:10px">※ 헤럴드경제 보도(12/1~2) 기준</div>
</div>""" + foot()

cards["03-hd2"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">현대2차, 넉 달 만에 +18억5,000만</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">10동 196.84㎡ 15층 · 같은 동·면적·층</div>
""" + hb("5월 22일", "102억", 84.6, inside=True) + hb("9월 14일", "120억5,000만", 100, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">넉 달 사이 <b class="gtx" style="font-size:52px;white-space:nowrap">18.1%</b> 높아졌다</div>
  <div class="note" style="margin-top:12px">※ 9월 거래도 공개시스템 미반영 보도 · 공개 여부 확인 못 함</div>
</div>""" + foot()

cards["04-pyeong"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3.3㎡당으로 바꾸면</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">전용면적 기준 단순 계산</div>
""" + hb("현대7차 7월 · 185억", "2억4,900만", 100, hi=True, inside=True) + hb("현대2차 9월 · 120억5,000만", "2억200만", 81.1, inside=True) + hb("현대2차 5월 · 102억", "1억7,100만", 68.7, inside=True) + """
  <div class="bigcap" style="margin-top:18px">185억이면 취득세 등만 <b class="gtx" style="font-size:44px;white-space:nowrap">약 6억4,750만</b></div>
  <div class="note" style="margin-top:10px">※ 1주택 85㎡ 초과 3.5% 예시 · 공급면적 시세와 다름</div>
</div>""" + foot()

cards["05-why"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">실거래가가 늦게 뜨는 이유</h1>
  <div style="font-size:27px;color:var(--mute)">국토부 해명 · 보도 기준</div>
  <div class="tl">""" + tlrows([
    ("신고 기한", "계약일로부터 30일", "공개 날짜도 계약일 기준"),
    ("국토부 설명", "같은 지번 여러 단지", "연계(매핑) 오류 가능성"),
    ("확인 안 됨", "실제 원인", "어떤 정보가 어긋났는지"),
    ("통계", "부동산원 반영 여부", "불분명 (보도)"),
], pad=14) + """</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">실거래가, 보기 전에 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("계약일 기준", "최근 두세 달 거래는 아직 덜 들어왔을 수 있다"),
    ("같은 동·면적·층", "대형 평형은 한 건이 시세를 흔든다"),
    ("해제 여부", "해제 사유 발생일 칸을 함께 본다"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">압구정 아파트 한 채가</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">185억에<br>팔렸는데</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">다섯 달 가까이</span><br>
    <span style="white-space:nowrap">아무도 몰랐어요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">왜 · 얼마나 · 내 동네는 · 볼 것</div>
</div>""" + foot()

insta["02-why"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 안 보였어요?"</div>
    <div class="a gtx">신고는 됐는데 공개 사이트에만 안 떴어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    정부는 <b>전산 연결 오류</b>일 수 있다고 했어요.
    진짜 이유는 아직 <b>확인 중</b>이에요.</div>
</div>""" + foot()

insta["03-days"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">계약하고 공개되기까지</div>
  <div class="bignum gtx" style="margin-top:10px">151일</div>
  <div class="bigcap">원래는 30일 안에 신고해요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    7월에 팔린 집이 <b>12월</b>에야
    사이트에 나타났어요.</div>
</div>""" + foot()

insta["04-jump"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"옆 단지는요?"</div>
    <div class="a gtx">같은 집이 넉 달 만에 18억 넘게 올랐어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    현대2차 같은 층·같은 크기가
    <b>102억 → 120억5,000만</b>이 됐어요.</div>
</div>""" + foot()

insta["05-mine"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">우리 동네 시세 볼 때</div>
  <div style="font-size:56px;font-weight:900;line-height:1.35;margin-top:14px" class="gtx">최근 두세 달은<br>덜 들어왔을 수 있어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    신고는 <b>30일</b> 안에 하고,
    취소도 <b>나중에</b> 붙어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("언제 계약했는지", "사이트 날짜는 계약한 날이에요"),
    ("같은 크기·층인지", "조건이 같아야 비교돼요"),
    ("취소된 거래인지", "취소 표시를 꼭 봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
