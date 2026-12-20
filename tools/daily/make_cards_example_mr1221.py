# -*- coding: utf-8 -*-
"""2026-12-21 #166 미리내집 823가구 · 12월 넷째 주 청약. 수치는 gen166.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "mr1221"
DATEK = "2026-12-21"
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
import os
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-21-mirinae-823-dec-week4-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-21-mirinae-823-dec-week4") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">21일 공고 · 접수 1월 4~6일</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">미리내집 823가구<br>오늘 공고 나온다</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">역대 최대 · 마곡엠밸리16단지 240가구</span><br>
    <span style="white-space:nowrap">이번 주 전국 청약 3,929가구</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">달력 · 구성 · 보증금 · 이번 주 · 체크</div>
</div>""" + foot()

cards["02-calendar"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">이번 주 청약 달력, 날짜순으로</h1>
  <div class="tl">""" + tlrows([
    ("21일 (월)", "미리내집 공고 · 특별공급", "SH 공고문 게시, 일반 단지 특공 접수"),
    ("22일 (화)", "1순위 접수", "성남 남한산성입구역 · 평택 고덕 등"),
    ("23일 (수)", "2순위 · 아트팰리스 발표", "서초 롯데캐슬 아트팰리스 당첨자"),
    ("24일 (목)", "일반주택형 미리내집 공고", "예정 · 반포124 공고는 빨라야 이날"),
    ("1월 4~6일", "미리내집 접수", "SH 인터넷청약시스템"),
], pad=13) + """</div>
  <div class="note" style="margin-top:14px">※ 리얼투데이 집계·서울시 발표 보도 · 단지별로 다를 수 있음</div>
</div>""" + foot()

cards["03-mix"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">미리내집 823가구, 신규 387 · 재공급 436</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">미리내집 9차 모집 구성 (가구)</div>
""" + hb("재공급 · 기존 81개 단지", "436", 100, hi=True, inside=True) + hb("신규 · 6개 단지", "387", 88.8, inside=True) + hb("그중 마곡엠밸리16단지", "240", 55.0, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">단지 수</div><div class="dv gtx">87곳</div><div class="ds">마곡 · 방배 등 5개 구 신규</div></div>
    <div class="box"><div class="dl">누적 공급</div><div class="dv gtx">8,928</div><div class="ds">2024년 첫 공급 이후</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 서울시 발표(헤럴드경제·이투데이 보도)</div>
</div>""" + foot()

cards["04-deposit"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">마곡엠밸리16단지, 입주 때 얼마</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">전세보증금과 분할납부 때 입주금 (원)</div>
""" + hb("84㎡ 보증금", "6억1,932만", 100, hi=True, inside=True) + hb("59㎡ 보증금", "4억8,360만", 78.1, inside=True) + hb("84㎡ · 70%만 내고 입주", "4억3,352만", 70.0, inside=True) + hb("59㎡ · 70%만 내고 입주", "3억3,852만", 54.7, inside=True) + """
  <div class="bigcap" style="margin-top:20px">시세 80% 이하 · 분할 땐 입주금 <b class="gtx" style="white-space:nowrap">시세 56% 이하</b></div>
  <div class="note" style="margin-top:10px">※ 미룬 30%에는 이자가 붙는다 · 최장 10년, 출산 시 20년</div>
</div>""" + foot()

cards["05-weekly"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">이번 주 전국 3,929가구, 서울은 0</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:8px">주간 전국 청약 물량 (가구)</div>
""" + hb("12월 둘째 주", "9,666", 100, inside=True) + hb("12월 셋째 주", "1,821", 18.8) + hb("12월 넷째 주 · 10곳", "3,929", 40.6, hi=True) + """
  <div class="duo" style="margin-top:12px">
    <div class="box"><div class="dl">평택 고덕</div><div class="dv gtx">약 2,000</div><div class="ds">공공분양 · 이번 주 절반 넘게</div></div>
    <div class="box"><div class="dl">서울 · 인천</div><div class="dv gtx">0곳</div><div class="ds">견본주택도 전국 1곳</div></div>
  </div>
  <div class="note" style="margin-top:6px">※ 리얼투데이 집계 보도 · 미리내집은 별도</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">미리내집 신청 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("혼인 7년 안", "예비신혼부부는 입주 전까지 혼인 증명"),
    ("공고일 서울 거주", "무주택 세대 구성원이어야 한다"),
    ("분할납부 이자", "미룬 30% 이자 vs 전세대출 이자"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">신혼부부라면 이번 주 이것부터</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">미리내집 823가구<br>오늘 공고 나와요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">시세보다 싸게, 최장 20년</span><br>
    <span style="white-space:nowrap">신청은 1월 4~6일</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">어디 · 얼마 · 누가</div>
</div>""" + foot()

insta["02-what"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"미리내집이 뭐예요?"</div>
    <div class="a gtx">신혼부부가 전세로 길게 사는 집이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    보증금은 주변 전세의 <b>80% 이하</b>.
    기본 10년, 아이를 낳으면 <b>20년</b>까지 살 수 있어요.</div>
</div>""" + foot()

insta["03-where"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">이번에 새로 나오는 집</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">387가구</div>
  <div class="bigcap">그중 마곡엠밸리16단지 240가구</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    방배·성수·둔촌·공덕도 있어요.
    이미 있는 단지 빈 집 <b>436가구</b>까지 합치면 823가구예요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">마곡 59㎡, 들어갈 때 내는 돈</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:110px">3억3,852만원</div>
  <div class="bigcap">보증금 4억8,360만원의 70%만 낼 때</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    나머지 30%는 나갈 때까지 미룰 수 있어요.
    대신 미룬 돈에는 <b>이자</b>가 붙어요.</div>
</div>""" + foot()

insta["05-who"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리도 넣을 수 있어요?"</div>
    <div class="a gtx">결혼 7년 안, 서울 사는 무주택이면요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    결혼 예정이어도 돼요. 입주 전까지 <b>혼인신고</b>만 하면요.
    소득·자산 기준은 공고문 표로 꼭 보세요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">신청하기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("날짜 저장", "1월 4~6일, SH 누리집에서 신청"),
    ("우리 집 기준 확인", "소득·자산 표를 공고문에서"),
    ("입주금 계산", "70%만 낼지, 이자까지 따져 보기"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
