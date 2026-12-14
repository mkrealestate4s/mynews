# -*- coding: utf-8 -*-
"""2026-12-15 #160 목동8단지 재건축 대우건설 확정. 수치는 gen160.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "mk81215"
DATEK = "2026-12-15"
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
ART = ai_cover.cover_art_html("2026-12-15-mokdong8-sinwol-daewoo")

cards["01-cover"] = ART + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 12일 총회 · 양천구</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">목동8단지 재건축<br>대우건설 확정</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    같은 날 <span class="gtx" style="white-space:nowrap">신월시영도 대우</span><br>
    <span style="white-space:nowrap">천호8구역은 두산</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">투표 · 가구 · 공사비 · 다음 단계 · 체크</div>
</div>""" + foot()

cards["02-vote"] = top("02") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">목동8단지 총회, 찬성 1,054표</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:10px">12월 12일 시공사 선정 총회</div>
  <div class="tl">""" + tlrows([
    ("1,337명", "재적 조합원", "목동신시가지 8단지 재건축조합"),
    ("1,126명", "참석 (84%)", "양정고 강당"),
    ("1,054표", "찬성", "반대 47표 · 참석자의 90% 넘게 찬성"),
]) + """</div>
  <div class="note" style="margin-top:10px">※ 머니투데이방송 12/12 보도 기준 · 정확한 집계는 조합 공지</div>
</div>""" + foot()

cards["03-homes"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">다시 지으면 이만큼 늘어난다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">지금 가구 → 계획 가구</div>
""" + hb("목동8단지 지금 (15층)", "1,352", 42.9, inside=True) + hb("목동8단지 계획 (49층)", "1,881", 59.6, hi=True, inside=True) + hb("신월시영 지금", "2,256", 71.5, inside=True) + hb("신월시영 계획 (21층)", "3,155", 100, hi=True, inside=True) + """
  <div class="note" style="margin-top:12px">※ 계획 기준 · 심의에서 바뀔 수 있다 · 목동8단지 이전 보도 1,847가구</div>
</div>""" + foot()

cards["04-cost"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">3.3㎡당 공사비, 세 곳 비교</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:22px">12월 12일 시공사를 정한 곳 (만원)</div>
""" + hb("천호8구역 · 두산 · 43층", "960", 100, inside=True) + hb("목동8단지 · 대우 · 49층", "954", 99.4, hi=True, inside=True) + hb("신월시영 · 대우 · 21층", "850", 88.5, inside=True) + """
  <div class="bigcap" style="margin-top:22px">목동8단지 가구당 약 <b class="gtx" style="font-size:52px;white-space:nowrap">5억9,000만</b></div>
  <div class="note" style="margin-top:12px">※ 공사비 1조1,119억 ÷ 1,881가구 · 목동8단지는 대우 제안가</div>
</div>""" + foot()

cards["05-next"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">시공사 선정 다음은 본계약</h1>
  <div style="font-size:27px;color:var(--mute)">목동8단지 남은 단계</div>
  <div class="tl">""" + tlrows([
    ("다음", "도급 본계약", "954만원 · 6년 유예가 계약서에"),
    ("그다음", "건축심의 · 사업시행인가", "가구 수·층수가 다시 정해진다"),
    ("분담금", "조합원 분양신청", "내 분담금이 처음 숫자로"),
    ("이주", "관리처분계획인가 뒤", "세입자 이주는 아직 멀다"),
]) + """</div>
  <div class="note" style="margin-top:8px">※ 일반적인 재건축 절차 · 날짜는 아직 없다</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">목동8단지, 지금 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("본계약 조건", "954만원 · 6년 유예가 그대로 들어가는지"),
    ("계획 가구", "1,847가구와 1,881가구, 최신 숫자는 조합 공지로"),
    ("유예 이자", "미룬 분담금 이자는 누가, 팔면 어떻게"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + ai_cover.COVER_ART_CSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">목동 재건축 궁금한 분</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">목동8단지<br>시공사 정해졌어요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">대우건설, 49층</span><br>
    <span style="white-space:nowrap">1,881가구 계획</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">투표 · 크기 · 돈 · 다음</div>
</div>""" + foot()

insta["02-people"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">총회에 온 조합원 100명 중</div>
  <div class="bignum gtx" style="margin-top:10px">93명</div>
  <div class="bigcap">이 대우건설에 찬성했어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    찬성 1,054표, 반대 47표.
    같은 날 옆 동네 <b>신월시영</b>도 대우건설을 골랐어요.</div>
</div>""" + foot()

insta["03-size"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"집이 얼마나 늘어요?"</div>
    <div class="a gtx">1,352가구가 1,881가구가 돼요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    지금 15층이 <b>49층</b>까지 올라가요.
    다만 아직 계획이라 심의에서 바뀔 수 있어요.</div>
</div>""" + foot()

insta["04-money"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"조합원 돈 부담은요?"</div>
    <div class="a gtx">입주 뒤 최대 6년 미룰 수 있게 한대요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    옆 단지들은 <b>4년</b>이었어요.
    아직 약속 단계라 계약서에 들어가는지 봐야 해요.</div>
</div>""" + foot()

insta["05-next"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">시공사 다음 순서는</div>
  <div style="font-size:84px;font-weight:900;line-height:1.2;margin-top:14px;white-space:nowrap" class="gtx">본계약</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    그다음 심의·인가를 거쳐야
    내 분담금이 숫자로 나와요.
    세입자 이사는 아직 한참 뒤예요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">목동 집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("몇 단지인지", "단지마다 시공사·속도가 달라요"),
    ("계획은 바뀌어요", "층수·가구 수는 심의 뒤 확정"),
    ("돈 조건", "분담금 미루기, 이자는 누가 내는지"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
