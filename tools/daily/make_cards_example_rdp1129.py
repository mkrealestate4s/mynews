# -*- coding: utf-8 -*-
"""2026-11-29 #142 래미안대치팰리스 전세 1년 새 4억. 수치는 gen_example_142.py 와 같다."""
import pathlib
import make_cards as base

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "rdp"
DATEK = "2026-11-29"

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
  <div style="font-size:33px;color:var(--mute);font-weight:500">래미안대치팰리스 84㎡ · 신규 전세</div>
  <h1 class="serif gtx" style="font-size:68px;margin:14px 0 28px;line-height:1.2">전세는 1년 새<br>4억 올랐다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.55">
    래대팰 전세 <span class="gtx" style="white-space:nowrap">18억5천 → 22억5천</span><br>
    잠실 엘스 매매 <span style="white-space:nowrap">37억 → 31억</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:26px">래대팰 · 도곡렉슬 · 엘스 · 전세가율 · 체크</div>
</div>""" + foot()

cards["02-raedaepal"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">래대팰 전세, 1년 새 +4억</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">래미안대치팰리스 84㎡ 신규 전세 (억원)</div>
""" + hb("올해 초", "18.5", 82.2, inside=True) + hb("10월", "22.5", 100, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:20px">갱신이면 상한 <b class="gtx" style="font-size:44px;white-space:nowrap">19억4,250만</b></div>
  <div class="note" style="margin-top:14px">※ 18억5천 × 5% 상한 · 신규 계약과 3억 넘게 차이</div>
</div>""" + foot()

cards["03-dogok"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">도곡렉슬 84㎡ · 11월 14일 신규 전세</div>
  <div class="bignum gtx" style="margin-top:10px">17억5천</div>
  <div class="bigcap">약 4년 만에 가장 높은 전세</div>
  <div class="duo">
    <div class="box"><div class="dl">2022년 10월 최고</div><div class="dv">18억</div><div class="ds">5,000만원 차이</div></div>
    <div class="box"><div class="dl">매매 1년 변화</div><div class="dv gtx">−3억5천</div><div class="ds">매매는 내렸다</div></div>
  </div>
</div>""" + foot()

cards["04-els"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">잠실 엘스 매매는 6억 내렸다</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:26px">잠실 엘스 84㎡ 매매 실거래 (억원)</div>
""" + hb("2월 최고가", "37", 100, inside=True) + hb("11월", "31", 83.8, hi=True, inside=True) + """
  <div class="bigcap" style="margin-top:20px">9개월 만에 <b class="gtx" style="font-size:44px;white-space:nowrap">−16.2%</b></div>
  <div class="note" style="margin-top:14px">※ 25억 초과 아파트는 주택담보대출 2억까지</div>
</div>""" + foot()

cards["05-ratio"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">강남구 아파트 전세가율 · 11월</div>
  <div class="bignum gtx" style="margin-top:10px">39.22%</div>
  <div class="bigcap">17개월 만에 가장 높다</div>
  <div class="duo">
    <div class="box"><div class="dl">직전 고점</div><div class="dv">39.44%</div><div class="ds">2025년 6월</div></div>
    <div class="box"><div class="dl">30억 아파트면</div><div class="dv gtx">11.8억</div><div class="ds">전세가율 대입</div></div>
  </div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">강남 전세 구하기 전, 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("신규와 갱신은 다르다", "실거래 기록은 계약 구분까지 같이"),
    ("갱신청구권 남았나", "한 번, 인상률 5% 이내"),
    ("은마 이주 일정", "내년 상반기는 목표, 확정 아님"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS, themes=["report", "white", "editorial"],
            eyebrow="2026 · 11월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">대치동 래미안대치팰리스</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">집값은 내리는데<br>전세는 4억 올랐다</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">84㎡ 전세 1년도 안 돼 +4억</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마나 · 왜 · 내 계약은 · 볼 것</div>
</div>""" + foot()

insta["02-howmuch"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"얼마나 올랐어요?"</div>
    <div class="a gtx">18억5천이던 전세가 22억5천에 나갔어요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    올해 초에서 10월까지, <b>1년도 안 걸렸어요.</b>
    100만원이 122만원이 된 셈이에요.</div>
</div>""" + foot()

insta["03-why"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 전세만 올라요?"</div>
    <div class="a gtx">나온 전세가 적어서예요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    사려는 사람은 <b>더 내리길 기다리고</b>,
    기다리는 동안 전세로 살아요. 근처 은마도 내년 이사를 준비해요.</div>
</div>""" + foot()

insta["04-els"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">같은 때 잠실 엘스 84㎡ 집값</div>
  <div class="bignum gtx" style="margin-top:10px">−6억</div>
  <div class="bigcap">37억에서 31억으로, 9개월 만에</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    강남 집값은 <b>몇 달째 내리는데</b>
    전세는 거꾸로 가고 있어요.</div>
</div>""" + foot()

insta["05-renew"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"지금 사는 집은요?"</div>
    <div class="a gtx">한 번은 5%까지만 올려 줘도 돼요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    18억5천이면 <b>19억4,250만까지.</b>
    새로 들어가는 사람과 3억 넘게 차이가 나요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">전세 구하기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("새 계약인지 연장인지", "같은 집도 값이 크게 달라요"),
    ("연장 카드 남았나", "한 번 쓸 수 있어요"),
    ("만기 6개월 전", "옆 단지 전세값부터 봐 둬요"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
