# -*- coding: utf-8 -*-
"""2026-12-23 #168 청년 버팀목 전세대출 39세. 수치는 gen_example_168.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "yb39"
DATEK = "2026-12-23"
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
ART = os.path.exists("/home/user/mynews/images/cards/art/2026-12-23-youth-beotimmok-39-cover.jpg")

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-23-youth-beotimmok-39") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">12월 22일 발표 · 2027 경제정책방향</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">청년 버팀목 전세대출<br>39세까지</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">수도권 전셋집 보증금 3억 → 4억</span><br>
    <span style="white-space:nowrap">한도는 그대로 · 시행일 미정</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">나이 · 보증금 · 보증비율 · 일정 · 체크</div>
</div>""" + foot()

cards["02-age"] = top("02") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">청년 버팀목, 몇 살까지 되나</h1>
  <div style="font-size:30px;color:var(--mute)">나이 상한</div>
  <div class="bignum gtx">만 39세</div>
  <div class="duo">
    <div class="box"><div class="dl">지금</div><div class="dv">만 34세</div><div class="ds">35세면 청년 상품에서 빠짐</div></div>
    <div class="box"><div class="dl">새로 들어오는 나이</div><div class="dv gtx">35~39세</div><div class="ds">전세 · 보증부 월세 모두</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 소득 · 자산 기준이 바뀐다는 내용은 발표에 없음</div>
</div>""" + foot()

cards["03-deposit"] = top("03") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">대상 전셋집 보증금, 1억씩 오른다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">버팀목 전세대출 대상 보증금 상한</div>
""" + hb("수도권 바뀐 뒤", "4억", 100, hi=True, inside=True) + hb("수도권 지금", "3억", 75, inside=True) + hb("지방 바뀐 뒤", "3억", 75, hi=True, inside=True) + hb("지방 지금", "2억", 50, inside=True) + """
  <div style="font-size:32px;font-weight:700;margin-top:20px;word-break:keep-all">집 보증금 기준일 뿐, <span class="gtx">대출 한도는 그대로</span></div>
  <div class="note" style="margin-top:12px">※ 지방 적용 기준은 시행 공고로 확인 필요</div>
</div>""" + foot()

cards["04-guarantee"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1월 1일, 보증비율 10%p 낮아진다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">1주택자 전세대출 보증비율 (버팀목과 별개)</div>
""" + hb("수도권 · 규제지역 지금", "80%", 88.9, inside=True) + hb("수도권 · 규제지역 1월", "70%", 77.8, hi=True, inside=True) + hb("그 외 지역 지금", "90%", 100, inside=True) + hb("그 외 지역 1월", "80%", 88.9, hi=True, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">2억 빌리면 보증 몫</div><div class="dv gtx">1.6억 → 1.4억</div><div class="ds">한도가 그만큼 준다는 뜻은 아님</div></div>
  </div>
</div>""" + foot()

cards["05-when"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">언제부터 신청하나</h1>
  <div class="tl">""" + tlrows([
    ("12월 22일", "39세 확대 발표", "2027 경제정책방향 국무회의"),
    ("1월 1일", "1주택자 보증비율 인하", "수도권 80 → 70% · 버팀목과 별개"),
    ("1월 1일", "비거주 1주택자 보증 제한", "수도권 · 규제지역 아파트 세 놓은 경우"),
    ("미정", "청년 버팀목 39세 · 4억", "시행일 아직 발표 안 됨"),
], pad=16) + """</div>
  <div class="note" style="margin-top:14px">※ 잔금이 1~2월이면 지금 기준으로 심사</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">청년 버팀목 신청 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("시행일", "12월 22일은 발표일, 적용 시점은 시행 공고로"),
    ("소득 · 자산 기준", "나이만 넓어졌다, 기금e든든 · 취급 은행 확인"),
    ("보증금과 한도", "4억은 집 기준, 한도는 지금 그대로"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 대출 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">30대 후반 전세 사는 사람이라면</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">청년 버팀목 대출<br>39살까지 된다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">수도권 4억 전셋집도 대상</span><br>
    <span style="white-space:nowrap">아직 신청 날짜는 미정</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">누가 · 얼마 · 언제</div>
</div>""" + foot()

insta["02-who"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"저 37살인데 청년 대출 돼요?"</div>
    <div class="a gtx">시행되면 돼요. 지금은 34살까지예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    12월 22일 정부가 나이 기준을 <b>39살</b>로 올리기로 했어요.
    월세 대출도 같이 바뀌어요.</div>
</div>""" + foot()

insta["03-house"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">수도권에서 고를 수 있는 전셋집</div>
  <div class="bignum gtx" style="margin-top:10px">4억까지</div>
  <div class="bigcap">지금은 3억까지예요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    3억5,000만원 전셋집도 <b>대상</b>이 돼요.
    지방은 2억에서 3억으로 올라요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"그럼 4억까지 빌려줘요?"</div>
    <div class="a gtx">아니에요. 빌리는 돈은 그대로예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    4억은 <b>집 보증금 기준</b>이에요.
    모자란 돈은 내 돈이나 다른 대출로 채워야 해요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">언제부터 신청해요?</div>
  <div class="bignum gtx" style="margin-top:10px">아직 미정</div>
  <div class="bigcap">발표만 났고 날짜는 안 나왔어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    잔금이 1~2월이면 <b>지금 기준</b>으로 봐야 해요.
    봄 이후라면 공고를 기다려 볼 만해요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전셋집 보러 가기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("소득 기준은 그대로", "나이만 넓어졌어요, 은행에서 확인"),
    ("집 한 채 있으면 다른 얘기", "1월부터 전세대출 보증이 줄어요"),
    ("신청 날짜 공고 챙기기", "주택도시기금 누리집에 나와요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
