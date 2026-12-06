# -*- coding: utf-8 -*-
"""2026-12-07 #152 12월 둘째 주 청약 일정. 수치는 gen152.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "dw21207"
DATEK = "2026-12-07"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 7일~11일 · 전국 12곳</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">12월 둘째 주<br>청약 9,666가구</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    15일 발표 <span class="gtx" style="white-space:nowrap">6곳이 겹친다</span><br>
    <span style="white-space:nowrap">같은 날이면 한 곳만</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">달력 · 대단지 · 반포124 · 분양가 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이번 주 청약, 날짜순으로</h1>
  <div style="font-size:27px;color:var(--mute)">12월 둘째 주 · 주요 단지</div>
  <div class="tl">""" + tlrows([
    ("7일 월", "청라 아크원 푸르지오", "인천 청라"),
    ("8일 화", "세종 엘 수자인 1순위", "위례 호반써밋 · 송도 대광로제비앙"),
    ("9일 수", "용인 동일하이빌 파크밸리 2단지", "1순위 · 661가구"),
    ("11일 금", "브릭스 방배", "청년안심주택(임대)"),
    ("15일 화", "당첨자 발표 6곳", "같은 날 발표, 중복 주의"),
], pad=12) + """</div>
  <div class="note" style="margin-top:8px">※ 특공·1순위 날짜는 단지마다 달라요 · 청약홈 확인</div>
</div>""" + foot()

cards["03-big"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">대단지 3곳이 5,324가구</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">이번 주 9,666가구의 절반 넘게</div>
""" + hb("세종스마트시티 엘 수자인", "2,191", 100, hi=True, inside=True) + hb("일광 THE S (부산 기장)", "1,968", 89.8, inside=True) + hb("경북도청 푸르지오 퍼스티온", "1,165", 53.2, inside=True) + hb("용인 동일하이빌 파크밸리 2단지", "661", 30.2) + """
  <div class="note" style="margin-top:14px">※ 리얼투데이 집계(12/5) · 세종은 아파트만, 오피스텔 125실 별도</div>
</div>""" + foot()

cards["04-banpo"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">디에이치 반포124, 17일 공고 예정</h1>
  <div style="font-size:27px;color:var(--mute)">일반분양 1,801가구 · 이번 주 접수는 없다</div>
  <div class="tl">""" + tlrows([
    ("12월 4일", "분양가 확정", "3.3㎡당 9,768만원"),
    ("17일", "입주자모집공고 (예정)", "1순위 날짜는 공고에서"),
    ("28일", "특별공급 접수 (예정)", "서초구청과 협의 중"),
], pad=16) + """</div>
  <div class="note" style="margin-top:10px">※ 특공 930 + 일반 871 · 84㎡가 75.4% · 보도 기준</div>
</div>""" + foot()

cards["05-record"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3.3㎡당 9,768만원, 역대 최고</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">분양가상한제 단지 3.3㎡당 분양가</div>
""" + hb("디에이치 반포124", "9,768만", 100, hi=True, inside=True) + hb("래미안 트리니원 (종전 최고)", "8,484만", 86.9, inside=True) + """
  <div class="bigcap" style="margin-top:22px">84㎡ 약 <b class="gtx" style="font-size:52px;white-space:nowrap">33억2,000만</b></div>
  <div class="note" style="margin-top:12px">※ 25억 넘는 집 대출 한도 2억 → 자기 돈 약 31억2,000만</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">이번 주 청약, 넣기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("발표일 겹침", "15일 발표 6곳은 한 곳만 · 블록이 달라도 따로 센다"),
    ("접수 단계", "특공·해당지역·기타지역 날짜가 다르다"),
    ("상품 종류", "'실'로 나오는 위례, 임대인 브릭스 방배는 조건이 다르다"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">이번 주 청약 넣을 분</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">15일 발표,<br>6곳이 겹쳐요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">두 곳 넣으면</span><br>
    <span style="white-space:nowrap">둘 다 무효될 수 있어요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 어디 · 반포124 · 볼 것</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"이번 주 제일 바쁜 날은?"</div>
    <div class="a gtx">8일 화요일이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    <b>세종·위례·송도</b>가 같은 날 받아요.
    9일 용인, 11일 방배 청년 임대가 이어져요.</div>
</div>""" + foot()

insta["03-size"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">이번 주 전국에서 나오는 집</div>
  <div class="bignum gtx" style="margin-top:10px">9,666</div>
  <div class="bigcap">100채 중 55채는 세종·부산·경북 세 단지</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세종은 <b>전국 어디 살아도</b>
    넣을 수 있어요.</div>
</div>""" + foot()

insta["04-same"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"여러 곳 넣어도 돼요?"</div>
    <div class="a gtx">발표 날이 같으면 한 곳만 넣어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    15일 발표가 <b>6곳</b>이에요.
    같은 세종이라도 <b>블록이 다르면</b> 따로 세요.</div>
</div>""" + foot()

insta["05-banpo"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">반포 새 아파트 84㎡</div>
  <div style="font-size:84px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">약 33억</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    대출은 <b>2억까지</b>라 나머지
    31억은 내 돈이에요.
    공고는 <b>17일</b> 예정이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">청약 넣기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("발표 날짜", "같은 날이면 한 곳만"),
    ("내가 넣는 날", "특공·1순위 날이 달라요"),
    ("아파트가 맞는지", "'실'이나 임대는 조건이 달라요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
