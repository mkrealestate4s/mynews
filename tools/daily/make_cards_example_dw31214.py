# -*- coding: utf-8 -*-
"""2026-12-14 #159 12월 셋째 주 청약 일정. 수치는 gen159.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "dw31214"
DATEK = "2026-12-14"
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
ART = ai_cover.cover_art_html("2026-12-14-cheongyak-dec-wk3")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 14일~20일 · 전국 8곳</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">12월 셋째 주<br>청약 1,821가구</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    서울은 <span class="gtx" style="white-space:nowrap">서초 한 곳뿐</span><br>
    <span style="white-space:nowrap">아트팰리스 146가구</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">달력 · 타입 · 분양가 · 물량 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이번 주 청약, 날짜순으로</h1>
  <div style="font-size:27px;color:var(--mute)">12월 셋째 주 · 주요 일정</div>
  <div class="tl">""" + tlrows([
    ("14일 월", "아트팰리스 특별공급", "서초 롯데캐슬 아트팰리스"),
    ("15일 화", "1순위 해당지역", "서울 2년 이상 거주"),
    ("16일 수", "1순위 기타지역", "경기·인천 · 17일 2순위"),
    ("17일 목", "반포124 공고 (예정)", "디에이치 반포124"),
    ("18일 금", "견본주택 4곳 개관", "평택·부산·울산·익산"),
], pad=12) + """</div>
  <div class="note" style="margin-top:8px">※ 아트팰리스 발표 23일 · 계약 내년 1월 4~6일</div>
</div>""" + foot()

cards["03-types"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">아트팰리스 146가구, 6개 타입</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">전용 35~46㎡ 소형만 · 59㎡·84㎡ 없음</div>
""" + hb("37㎡B", "31", 100, hi=True, inside=True) + hb("39㎡B", "31", 100, hi=True, inside=True) + hb("35㎡", "24", 77.4, inside=True) + hb("37㎡A", "24", 77.4, inside=True) + hb("37㎡C", "22", 71, inside=True) + hb("46㎡", "14", 45.2, inside=True) + """
  <div class="note" style="margin-top:10px">※ 특공 포함 · 보도 정리 기준, 공고문 확인</div>
</div>""" + foot()

cards["04-half"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3.3㎡당 5,029만원, 서초 평균의 52%</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">분양가상한제 적용 · 3.3㎡당 가격</div>
""" + hb("서초구 평균 매매", "9,616만", 100, inside=True) + hb("아트팰리스 분양가", "5,029만", 52.3, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:22px">46㎡ 잔금 90% <b class="gtx" style="font-size:52px;white-space:nowrap">10억5,606만</b></div>
  <div class="note" style="margin-top:12px">※ 46㎡ 11억7,340만 기준 · 중도금 없음 · 서초구 평균은 롯데건설 제시</div>
</div>""" + foot()

cards["05-week"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이번 주 1,821가구, 전주의 5분의 1</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">최근 4주 전국 청약 물량 (가구)</div>
""" + hb("12월 둘째 주", "9,666", 100, inside=True) + hb("11월 넷째 주", "6,295", 65.1, inside=True) + hb("12월 첫째 주", "4,215", 43.6, inside=True) + hb("12월 셋째 주", "1,821", 18.8, hi=True) + """
  <div class="note" style="margin-top:14px">※ 리얼투데이 주간 집계 · 이번 주 수도권 1,671가구(91.8%)</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">이번 주 청약, 넣기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내 접수일", "특공 14일 · 서울 2년 거주 15일 · 경기·인천 16일"),
    ("잔금 90%", "중도금 없이 한 번에 · 46㎡면 10억원 넘는다"),
    ("반포124와 겹침", "재당첨 제한이 걸리는지 17일 공고문 확인"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">이번 주 청약 넣을 분</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">서울은 이번 주<br>서초 한 곳</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">서초 평균 값의</span><br>
    <span style="white-space:nowrap">절반쯤에 나와요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 크기 · 내 돈 · 반포124</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"나는 언제 넣어요?"</div>
    <div class="a gtx">서울 2년 넘게 살았으면 15일이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    특별공급은 <b>14일</b>, 경기·인천은 <b>16일</b>이에요.
    발표는 23일이에요.</div>
</div>""" + foot()

insta["03-size"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">나오는 집 146채, 가장 큰 집이</div>
  <div class="bignum gtx" style="margin-top:10px">46㎡</div>
  <div class="bigcap">1~2인 가구에 맞춘 작은 크기예요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    100채 중 <b>60채는 추첨</b>이라
    점수가 낮아도 기회가 있어요.</div>
</div>""" + foot()

insta["04-money"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"돈은 언제 얼마나 들어요?"</div>
    <div class="a gtx">계약 때 10%, 입주 전에 90%예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    46㎡가 11억7,340만원이면 계약 때 <b style="white-space:nowrap">1억1,734만원</b>,
    입주 전에 <b style="white-space:nowrap">10억5,606만원</b>이에요.</div>
</div>""" + foot()

insta["05-banpo"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">같은 서초, 반포 새 아파트는</div>
  <div style="font-size:84px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">17일 공고</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    3.3㎡당 값이 <b>두 배 가까이</b> 비싸요.
    둘 다 넣을 생각이면 당첨 뒤 제한이 있는지
    공고문에서 꼭 봐요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">청약 넣기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("내가 넣는 날", "특공·서울·경기인천 날이 달라요"),
    ("입주 전 큰돈", "중도금 없이 90%를 한 번에"),
    ("비슷한 크기 거래", "구 평균 말고 같은 크기 값을 봐요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
