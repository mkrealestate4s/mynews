# -*- coding: utf-8 -*-
"""2026-12-02 #146 비거주 1주택자 전세대출, 2027-01-01부터 제한."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "jsl"
DATEK = "2026-12-02"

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
  <div style="font-size:33px;color:var(--mute);font-weight:500">2027년 1월 1일 시행 · 오늘 D-30</div>
  <h1 class="serif gtx" style="font-size:62px;margin:14px 0 28px;line-height:1.2">비거주 1주택자<br>전세대출, 막힌다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">새 대출도, 만기 연장도</span><br>
    <span class="gtx" style="white-space:nowrap">영향권 6만건 · 9조3천억</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">대상 · 보증비율 · 기존 대출 · 예시 · 예외</div>
</div>""" + foot()

cards["02-who"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이 세 가지가 겹치면 막힌다</h1>
  <div style="font-size:27px;color:var(--mute)">하나라도 빠지면 이번 제한과 무관</div>
  <div class="tl">""" + tlrows([
    ("수도권", "수도권·규제지역 아파트 1채", "부부 합산으로 본다"),
    ("세 줌", "남에게 전월세로 줬다", "가족에게 준 임대는 빼고 본다"),
    ("0번", "부부 모두 산 적이 없다", "한 번이라도 살았으면 제외"),
], pad=20) + """</div>
  <div class="note" style="margin-top:12px">※ 금융위 8/13 금융 종합대책 보도 기준</div>
</div>""" + foot()

cards["03-ratio"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1주택자 보증비율, 10%P 낮아진다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">전세대출 중 보증기관이 책임지는 몫</div>
""" + hb("지방 · 지금", "90%", 100, inside=True) + hb("지방 · 1월부터", "80%", 88.9, hi=True, inside=True) + hb("수도권·규제 · 지금", "80%", 88.9, inside=True) + hb("수도권·규제 · 1월부터", "70%", 77.8, hi=True, inside=True) + """
  <div class="note" style="margin-top:12px">※ 무주택자는 지금 비율 그대로 · 비거주 여부와 무관하게 적용</div>
</div>""" + foot()

cards["04-when"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">시행까지 30일, 영향권 6만건</h1>
  <div style="font-size:27px;color:var(--mute)">이미 받은 대출도 만기 때 연장 제한</div>
  <div class="tl">""" + tlrows([
    ("1월 1일", "2027년 시행", "12월 2일 기준 30일 남음"),
    ("6만건", "영향받는 대출", "잔액 9조3천억 · 1건 평균 약 1억5,500만"),
    ("6개월", "퇴거 일정 조정", "세입자 나가면 들어갈 계획일 때 단기 연장"),
], pad=18) + """</div>
  <div class="note" style="margin-top:12px">※ 임대차 승계 매입은 그 임대차 끝날 때까지 연장</div>
</div>""" + foot()

cards["05-example"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:4px">4억 빌리면 은행 몫 +4천만</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">수도권 1주택자 전세대출 4억원 예시</div>
""" + hb("보증 몫 · 지금 80%", "3억2천만", 100, inside=True) + hb("보증 몫 · 1월 70%", "2억8천만", 87.5, hi=True, inside=True) + hb("은행 몫 · 1월 70%", "1억2천만", 37.5, hi=True) + hb("은행 몫 · 지금 80%", "8천만", 25) + """
  <div class="note" style="margin-top:12px">※ 단순 계산 · 금리·한도 변화는 은행마다 다름</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:48px;margin-bottom:24px">12월에 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("세 조건이 겹치는지", "수도권·규제 아파트 · 세 줌 · 부부 모두 산 적 없음"),
    ("전세 만기가 언제인지", "2027년 상반기 만기면 이번 달 은행 상담"),
    ("실거주 이력 서류", "살았던 기간 주민등록초본 미리 준비"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 금융 자문이 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">비거주 1주택자 전세대출</div>
  <h1 class="serif gtx" style="font-size:64px;margin:16px 0 28px;line-height:1.22">집 사 두고 전세 사는<br>사람, 1월부터 막혀요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">남은 날 30일</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 언제 · 얼마 · 예외 · 볼 것</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"나도 해당돼요?"</div>
    <div class="a gtx">세 가지가 다 맞으면요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    수도권 아파트 한 채, 남에게 세를 줬고,
    부부 둘 다 <b>그 집에 산 적이 없을 때</b>예요.</div>
</div>""" + foot()

insta["03-old"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"이미 받은 대출은요?"</div>
    <div class="a gtx">만기 때 연장이 막혀요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세입자가 나가면 들어갈 계획이라면
    <b style="white-space:nowrap">6개월 안</b>으로 짧게 늘릴 수 있어요.</div>
</div>""" + foot()

insta["04-many"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">걸리는 대출</div>
  <div class="bignum gtx" style="margin-top:10px">6만건</div>
  <div class="bigcap">빌린 돈은 모두 9조3천억원이에요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    한 건에 평균 <b style="white-space:nowrap">1억5천만원</b>쯤이에요.</div>
</div>""" + foot()

insta["05-ok"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"신혼 때 살다 나왔는데요?"</div>
    <div class="a gtx">한 번이라도 살았으면 괜찮아요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    다만 집 한 채 있는 사람은 은행이 떠안는 몫이
    커져서 <b>금리가 달라질 수</b> 있어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전세 만기 전에 이것부터</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("만기 날짜", "내년 상반기면 이번 달 은행에"),
    ("살았던 기록", "주민등록초본 미리 떼 두기"),
    ("금리 비교", "1월 뒤 조건이 같은지 확인"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
