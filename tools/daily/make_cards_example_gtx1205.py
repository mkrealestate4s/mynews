# -*- coding: utf-8 -*-
"""2026-12-05 #150 (x1) GTX-D·E 노선, 우리 동네 지나갈까. 수치는 gen150.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "gtx1205"
DATEK = "2026-12-05"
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
  <div style="font-size:33px;color:var(--mute);font-weight:500">5차 국가철도망 수립안 · 12월 4일 공청회</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">GTX-D·E,<br>어디를 지나나</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    세 노선 사업비 <span class="gtx" style="white-space:nowrap">21조6,000억</span><br>
    <span style="white-space:nowrap">역 위치·개통 시기는 아직</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">일정 · D노선 · E·F노선 · 시간 · 체크</div>
</div>""" + foot()

cards["02-dates"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">지금은 확정 전 계획안</h1>
  <div style="font-size:27px;color:var(--mute)">제5차 국가철도망 구축계획 (2026~2035)</div>
  <div class="tl">""" + tlrows([
    ("12월 2일", "당정협의, GTX-D·E 반영", "노선도는 공개하지 않았다"),
    ("12월 4일", "공청회, 수립안 공개", "신규 사업비 103조6,000억원"),
    ("12월 중", "철도산업위원회 심의·고시", "예정 · 날짜 미정"),
    ("그다음", "노선별 예비타당성조사", "통과해야 설계·착공"),
], pad=14) + """</div>
  <div class="note" style="margin-top:10px">※ 국토교통부 공청회·보도 기준</div>
</div>""" + foot()

cards["03-route-d"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">GTX-D 노선이 지나는 곳</h1>
  <div style="font-size:27px;color:var(--mute)">서쪽 → 동쪽 · 수립안 기준</div>
  <div class="tl">""" + tlrows([
    ("서쪽 출발", "김포 · 인천공항", "두 갈래로 출발"),
    ("합류", "부천 대장", "3기 신도시"),
    ("서울", "강남권", "강동 경유 보도"),
    ("동쪽", "하남 교산 → 팔당·원주", "경기 동부·강원 방향"),
], pad=14) + """</div>
  <div class="note" style="margin-top:10px">※ 정거장 위치·역 이름은 확정되지 않았다</div>
</div>""" + foot()

cards["04-route-ef"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">GTX-E는 연신내, F는 한 바퀴</h1>
  <div style="font-size:27px;color:var(--mute)">수립안 기준 경유 지역</div>
  <div class="tl">""" + tlrows([
    ("GTX-E", "인천공항 → 부천 대장", "D와 서쪽 일부를 함께 쓴다"),
    ("GTX-E", "연신내 → 남양주 덕소", "강남은 지나지 않는다"),
    ("GTX-F", "대곡·의정부·왕숙", "수도권 외곽 순환"),
    ("GTX-F", "교산·수원·부천", "경기 도시끼리 잇는다"),
], pad=14) + """</div>
  <div class="note" style="margin-top:10px">※ 구간별 1·2단계 구분은 확정 고시로 확인</div>
</div>""" + foot()

cards["05-time"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">출퇴근, 이만큼 줄어든다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">이동 시간 추산 (분)</div>
""" + hb("김포~강동 지금", "78분", 100, inside=True) + hb("김포~강동 이후", "35분", 44.9, hi=True) + hb("부천~강남 지금", "55분", 70.5, inside=True) + hb("부천~강남 이후", "18분", 23.1, hi=True) + """
  <div class="bigcap" style="margin-top:16px">부천~강남 왕복 <b class="gtx" style="font-size:44px;white-space:nowrap">하루 74분</b> 아낀다</div>
  <div class="note" style="margin-top:10px">※ 한국교통연구원 추산 · 역에서 역까지 기준</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">GTX 호재, 보기 전에 이 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("확정 고시", "지금은 공청회 수립안 · 12월 중 고시 확인"),
    ("역 위치", "정거장은 아직 없다 · '역 예정지' 근거 확인"),
    ("예타·개통 시기", "계획 반영은 출발선 · 개통 날짜 미정"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">새 GTX 노선이 발표됐어요</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">우리 동네<br>지나갈까?</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">GTX-D·E·F 세 노선</span><br>
    <span style="white-space:nowrap">아직 정해진 건 아니에요</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 어디 · 얼마나 · 볼 것</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"이제 확정된 거예요?"</div>
    <div class="a gtx">아직이에요. 12월 중에 정부가 확정해요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금은 <b>계획안</b>을 공개한 단계예요.
    그 뒤에도 사업마다 <b>심사</b>를 통과해야 공사를 시작해요.</div>
</div>""" + foot()

insta["03-d"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">GTX-D가 지나는 동네</div>
  <div style="font-size:56px;font-weight:900;line-height:1.35;margin-top:14px" class="gtx">김포 · 부천 대장<br>강남 · 하남 교산</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    인천공항 쪽에서도 출발하고,
    동쪽 끝은 <b>팔당·원주</b> 방향이에요.</div>
</div>""" + foot()

insta["04-ef"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"E랑 F는 어디로 가요?"</div>
    <div class="a gtx">E는 인천공항에서 연신내 지나 덕소까지 가요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    F는 <b>대곡·의정부·왕숙·교산·수원·부천</b>을
    한 바퀴 도는 노선이에요.</div>
</div>""" + foot()

insta["05-time"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">부천에서 강남까지</div>
  <div class="bignum gtx" style="margin-top:10px">55→18분</div>
  <div class="bigcap">이렇게 줄어든다고 내다봤어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    매일 출퇴근하면 <b>하루 74분</b>,
    한 달이면 <b>약 26시간</b>이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("확정됐는지", "12월 정부 발표를 봐요"),
    ("역이 어디인지", "아직 안 정해졌어요"),
    ("언제 타는지", "개통 날짜는 아직 없어요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
