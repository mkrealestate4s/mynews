# -*- coding: utf-8 -*-
"""2027-01-02 #178 미리내집 9차 823가구 접수 D-2. 수치는 gen_example_178.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "mr02"
DATEK = "2027-01-02"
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
ART = (BASE / "art/2027-01-02-mirinae-d2-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2027-01-02-mirinae-d2") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">1월 4일(월) ~ 6일 · SH 인터넷청약</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">미리내집 823가구,<br>월요일부터 접수</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">신혼 7년 · 서울 거주 · 무주택</span><br>
    <span style="white-space:nowrap">입주 때 보증금 70%만</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">일정 · 자격 · 보증금 · 분할납부 · 체크</div>
</div>""" + foot()

cards["02-when"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">접수는 사흘, 발표는 5월 31일</h1>
  <div class="tl">
""" + tlrows([
    ("12월 21일", "모집 공고", "자격 판단 기준일"),
    ("1월 4~6일", "접수 (월~수)", "SH 인터넷청약시스템"),
    ("5월 31일", "당첨자 발표", "서류 심사 뒤"),
    ("거주", "최장 10년", "아이를 낳으면 최장 20년"),
]) + """
  </div>
  <div class="note" style="margin-top:10px">※ 서울시 제9차 미리내집 모집 발표(2026년 12월 20~21일) 보도</div>
</div>""" + foot()

cards["03-who"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">신혼 7년, 서울 거주, 무주택</h1>
  <div class="flow" style="gap:18px;margin-top:22px">
""" + checks([
    ("혼인신고 7년 안", "예비신혼부부는 입주 전까지 혼인신고"),
    ("공고일 현재 서울 거주", "기준일은 접수일이 아니라 12월 21일"),
    ("부부 모두 무주택", "최근 5년 주택 소유 이력 없음(보도)"),
]) + """
  </div>
  <div class="note" style="margin-top:18px">※ 면적별 소득 · 부동산 · 자동차 기준은 공고문 14~19쪽 표</div>
</div>""" + foot()

cards["04-deposit"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">같은 59㎡, 보증금 1억6천 차이</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">보증금은 주변 전세 시세의 80% 이하</div>
""" + hb("마곡엠밸리16단지 59㎡", "4억8,360만", 74.8, hi=True, inside=True) + hb("오티에르 포레 59㎡", "약 5억1,324만", 79.4, inside=True) + hb("아크로 리츠카운티 44㎡", "6억450만", 93.5, inside=True) + hb("힐스테이트 마포더퍼스트 59㎡", "6억4,662만", 100, inside=True) + """
  <div class="note" style="margin-top:12px">※ 서울시 발표 보도 기준 · 단지별 금액은 SH 공고문으로 확인</div>
</div>""" + foot()

cards["05-split"] = top("05") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:46px;margin-bottom:20px">입주 때는 보증금의 70%만</h1>
  <div class="duo" style="margin-top:6px">
    <div class="box"><div class="dl">마곡16 59㎡</div><div class="dv gtx">3억3,852만</div><div class="ds">보증금 4억8,360만의 70%</div></div>
    <div class="box"><div class="dl">마곡16 84㎡</div><div class="dv">4억3,352만</div><div class="ds">보증금 6억1,932만의 70%</div></div>
  </div>
  <div class="qbox">
    <div class="q">나머지 30%는?</div>
    <div class="a">나갈 때까지 미루고 <span class="gtx" style="white-space:nowrap">이자를 낸다</span></div>
  </div>
  <div class="note" style="margin-top:16px">※ 단순 계산 · 이자율과 조건은 공고문 기준</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">미리내집 접수 전 확인할 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공고일 기준 자격", "12월 21일 서울 거주 · 무주택 · 혼인 7년 안"),
    ("면적별 소득 · 자산 표", "공고문 14~19쪽에서 신청 면적 기준 확인"),
    ("보증금 마련 계획", "분할납부 70%와 전세대출 한도를 함께 보기"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2027 · 1월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">서울 사는 신혼부부라면</div>
  <h1 class="serif gtx" style="font-size:64px;margin:16px 0 28px;line-height:1.22">미리내집<br>월요일부터 신청</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">시세보다 싼 전세, 823집</span><br>
    <span style="white-space:nowrap">아이 낳으면 20년까지</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">언제 · 누가 · 얼마</div>
</div>""" + foot()

insta["02-when"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"언제 넣어요?"</div>
    <div class="a gtx">1월 4일 월요일부터 사흘이요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    청약홈이 아니라 <b>SH 인터넷청약</b>에서 받아요.
    발표는 <b>5월 31일</b>이에요.</div>
</div>""" + foot()

insta["03-who"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"우리도 돼요?"</div>
    <div class="a gtx">결혼 7년 안, 서울 살고, 집 없으면요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    결혼 예정인 커플도 돼요. 기준 날짜는 <b>12월 21일</b>이에요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">마곡 59㎡ 전세 보증금</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:110px">4억8천</div>
  <div class="bigcap">주변 전세의 80% 이하예요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    같은 크기도 마포는 <b>6억5천</b> 가까이. 동네마다 달라요.</div>
</div>""" + foot()

insta["05-split"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">들어갈 때 내는 돈은</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:120px">70%</div>
  <div class="bigcap">마곡 59㎡면 3억4천 정도</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    나머지는 나갈 때 내요. 대신 <b>이자</b>가 붙어요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">신청 전에 체크</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("12월 21일에 서울 살았나", "이날 기준으로 봐요"),
    ("우리 소득 · 자산", "공고문 표에서 확인"),
    ("보증금 어떻게 마련할까", "대출 한도 미리 물어보기"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
