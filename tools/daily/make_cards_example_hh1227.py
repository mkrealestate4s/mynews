# -*- coding: utf-8 -*-
"""2026-12-27 #172 SH 행복주택 3차 486가구 · 면적별 보증금·월세 · 서울 전세. 수치는 gen_example_172.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "hh27"
DATEK = "2026-12-27"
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
ART = (BASE / "art/2026-12-27-sh-happy-house-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-27-sh-happy-house") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">SH 2026년 3차 · 1월 11~13일 접수</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">SH 행복주택 486가구<br>월 24만원부터</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">빈집 121 + 예비 365가구</span><br>
    <span style="white-space:nowrap">서울 전셋값은 98주째 상승</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">임대료 · 일정 · 자격 · 전세 · 체크</div>
</div>""" + foot()

cards["02-rent"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">29㎡ 월 24만원, 59㎡ 월 65만원</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">면적별 평균 보증금 · 월 임대료</div>
""" + hb("59㎡ 이하 · 월 65만", "1억7,000만", 100, hi=True, inside=True) + hb("49㎡ 이하 · 월 52만", "1억3,600만", 80, inside=True) + hb("39㎡ 이하 · 월 46만", "1억2,200만", 71.8, inside=True) + hb("29㎡ 이하 · 월 24만", "6,100만", 35.9) + """
  <div style="font-size:30px;font-weight:700;margin-top:14px">39㎡ 1년 월세 <span class="gtx" style="white-space:nowrap">552만원</span></div>
  <div class="note" style="margin-top:10px">※ 보도된 면적별 평균 · 단지별 금액은 공고문 확인</div>
</div>""" + foot()

cards["03-schedule"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">1월 11일 접수, 5월 28일 당첨</h1>
  <div class="tl">""" + tlrows([
    ("12월 23일", "모집 공고", "SH 누리집 게시"),
    ("1월 11~13일", "청약 접수", "인터넷 · 방문은 12~13일(고령자·장애인)"),
    ("1월 26일", "서류심사 대상 발표", "소득 · 자산 서류 제출"),
    ("5월 28일", "당첨 발표", "입주는 7월부터 · 단지별 다름"),
], pad=16) + """</div>
  <div class="note" style="margin-top:14px">※ 접수 첫날까지 보름 · 인증서 미리 준비</div>
</div>""" + foot()

cards["04-qualify"] = top("04") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">신청 자격, 기본은 4가지</h1>
  <div class="flow" style="gap:14px">
    <div class="fbox"><span class="n gtx">주택</span><div><div class="t">무주택 세대 구성원</div><div class="s">공고일 12월 23일 기준</div></div></div>
    <div class="fbox"><span class="n gtx">소득</span><div><div class="t">월평균 소득 100% 이하</div><div class="s">도시근로자 가구원 수별</div></div></div>
  </div>
  <div class="duo">
    <div class="box"><div class="dl">총자산</div><div class="dv gtx">3.45억</div><div class="ds">3억4,500만원 이하</div></div>
    <div class="box"><div class="dl">자동차</div><div class="dv">4,542만</div><div class="ds">가액 기준 이하</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 청년 · 신혼 · 고령자 세부 기준은 공고문 표로</div>
</div>""" + foot()

cards["05-jeonse"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">서울 아파트 전셋값</div>
  <div class="bignum gtx" style="margin-top:10px">98주째</div>
  <div class="bigcap">연속 상승 · 12월 셋째 주 +0.03%</div>
  <div class="duo">
    <div class="box"><div class="dl">올해 전세</div><div class="dv gtx">+9.88%</div><div class="ds">5억 전세면 약 +4,940만</div></div>
    <div class="box"><div class="dl">올해 매매</div><div class="dv">+8.64%</div><div class="ds">최근 4주는 하락</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 한국부동산원 주간 동향(12월 24일 발표) 기준</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">SH 행복주택 넣기 전 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공가인지 예비인지", "바로 입주는 121가구 · 예비는 순번 대기"),
    ("내 대상 소득표", "청년 · 신혼 · 고령자 기준이 다름"),
    ("인증서 미리", "1월 11~13일 인터넷 접수"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">SH 행복주택, 서울에서 월세 얼마?</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">SH 행복주택<br>486집 새로 뽑아요</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">작은 집은 월 24만원 정도</span><br>
    <span style="white-space:nowrap">신청은 1월 11일부터</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마 · 언제 · 누가</div>
</div>""" + foot()

insta["02-price"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"한 달에 얼마 내요?"</div>
    <div class="a gtx">원룸 크기는 평균 월 24만원이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    보증금은 6,100만원 정도예요. 방 두 개짜리(59㎡)는
    <b>보증금 1억7,000만원에 월 65만원</b> 정도예요.</div>
</div>""" + foot()

insta["03-when"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">인터넷으로 신청하는 날</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">1월 11~13일</div>
  <div class="bigcap">오늘부터 보름 남았어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    당첨 발표는 <b>5월 28일</b>, 이사는 7월부터예요.</div>
</div>""" + foot()

insta["04-who"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"저도 넣을 수 있어요?"</div>
    <div class="a gtx">집이 없고, 재산이 3억4,500만원 아래면요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    소득 기준과 차 값(4,542만원 이하)도 봐요.
    청년 · 신혼부부 · 어르신마다 기준이 조금씩 달라요.</div>
</div>""" + foot()

insta["05-jeonse"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">요즘 서울 전세는요?</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">98주째</div>
  <div class="bigcap">한 주도 안 쉬고 올랐어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해만 5억 전세가 <b>약 4,940만원</b> 오른 셈이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">신청하기 전에 볼 것</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("바로 들어가는 집은 121집", "나머지 365집은 순서를 기다려요"),
    ("내 소득 표 찾아보기", "가족 수마다 기준이 달라요"),
    ("인증서 미리 만들기", "신청은 인터넷으로만 받아요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
