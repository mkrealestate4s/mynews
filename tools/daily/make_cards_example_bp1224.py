# -*- coding: utf-8 -*-
"""2026-12-24 #169 디에이치 반포124. 수치는 gen_example_169.py 와 같다."""
import pathlib
import make_cards as base
import ai_cover

BASE = pathlib.Path(__file__).parent
TOTAL = "06"
SLUG = "bp24"
DATEK = "2026-12-24"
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
ART = (BASE / "art/2026-12-24-banpo124-cash-cover.jpg").exists()

cards["01-cover"] = (ai_cover.cover_art_html("2026-12-24-banpo124-cash") if ART else "") + top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:33px;color:var(--mute);font-weight:500">서초구 반포동 · 분양가 확정 · 공고 대기</div>
  <h1 class="serif gtx" style="font-size:72px;margin:14px 0 28px;line-height:1.2">디에이치 반포124<br>대출은 2억뿐</h1>
  <div style="font-size:38px;color:var(--ink);font-weight:700;line-height:1.55">
    <span style="white-space:nowrap">84㎡ 약 33억2,000만원</span><br>
    <span style="white-space:nowrap">자기 돈 31억 넘게 필요</span></div>
  <div style="font-size:28px;color:var(--mute);margin-top:30px">비교 · 자금 · 일정 · 물량 · 체크</div>
</div>""" + foot()

cards["02-compare"] = top("02") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">84㎡ 분양가, 원베일리의 절반</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">전용 84㎡ 가격 (원)</div>
""" + hb("원베일리 실거래 · 2025년 6월", "72억", 100, inside=True) + hb("원베일리 실거래 · 2025년 3월", "70억", 97.2, inside=True) + hb("반포124 분양가 · 추산", "33억2,000만", 46.1, hi=True) + """
  <div class="duo">
    <div class="box"><div class="dl">3.3㎡당 분양가</div><div class="dv gtx">9,768만</div><div class="ds">종전 최고 트리니원 8,484만</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 원베일리는 2025년 거래 · 지금 시세 아님</div>
</div>""" + foot()

cards["03-cash"] = top("03") + """
<div class="mid" style="justify-content:center">
  <h1 class="serif" style="font-size:48px;margin-bottom:20px">대출 2억이면, 자기 돈 31억</h1>
  <div style="font-size:30px;color:var(--mute)">84㎡ 당첨 시 자기 돈</div>
  <div class="bignum gtx" style="font-size:130px">31.2억</div>
  <div class="duo">
    <div class="box"><div class="dl">분양가</div><div class="dv">33.2억</div><div class="ds">옵션 · 세금 제외</div></div>
    <div class="box"><div class="dl">주담대 상한</div><div class="dv gtx">2억</div><div class="ds">시가 25억 초과 주택</div></div>
  </div>
  <div class="note" style="margin-top:18px">※ 10·15 대책 기준 예시 · 실제 한도는 은행 심사</div>
</div>""" + foot()

cards["04-when"] = top("04") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:12px">모집공고 또 연기, 청약은 1월</h1>
  <div class="tl">""" + tlrows([
    ("12월 4일", "분양가 확정", "3.3㎡당 9,768만원"),
    ("12월 18일", "공고 또 연기", "서류 보완 · 17일 공고 무산"),
    ("24일 이후", "모집공고 전망", "업계 관측 · 확정 아님"),
    ("1월", "특별공급 · 1순위", "연내 청약은 어려울 전망"),
], pad=16) + """</div>
  <div class="note" style="margin-top:14px">※ SBS Biz · 딜사이트(12/18) 보도 · 청약홈 공고로 확인</div>
</div>""" + foot()

cards["05-supply"] = top("05") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:4px">1,801가구, 특공이 절반</h1>
  <div style="font-size:27px;color:var(--mute);margin-bottom:18px">디에이치 반포124 분양 물량 (가구)</div>
""" + hb("전체", "1,801", 100, inside=True) + hb("특별공급", "930", 51.6, hi=True, inside=True) + hb("일반공급", "871", 48.4, inside=True) + """
  <div class="duo">
    <div class="box"><div class="dl">장애인 기관추천</div><div class="dv gtx">12세대</div><div class="ds">서울시 안내 기준</div></div>
  </div>
  <div class="note" style="margin-top:14px">※ 보도 기준 · 최종 물량은 모집공고로 확인</div>
</div>""" + foot()

cards["06-check"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:46px;margin-bottom:24px">반포124 청약 전 볼 3가지</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공고일", "24일은 전망 · 공고일이 자격 · 가점 기준일"),
    ("자기 돈", "84㎡는 대출 2억 빼도 31억 넘게 · 세금 별도"),
    ("실거주 의무 · 전매 제한", "세입자 파이낸싱 생각하면 공고문부터"),
]) + """
  </div>
  <div class="note" style="margin-top:22px">※ 정보 제공 목적이며 투자 권유가 아닙니다.</div>
</div>""" + foot()

base.render(SLUG, cards, extra_css=COLCSS + (ai_cover.COVER_ART_CSS if ART else ""), themes=["report", "white", "editorial"],
            eyebrow="2026 · 12월 부동산 키워드 리포트")

insta = {}

insta["01-cover"] = top("01") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:36px;color:var(--mute);font-weight:500">반포 30억 로또, 진짜일까</div>
  <h1 class="serif gtx" style="font-size:66px;margin:16px 0 28px;line-height:1.22">디에이치 반포124<br>현금이 얼마나 필요할까</h1>
  <div style="font-size:35px;color:var(--ink);font-weight:700;line-height:1.5">
    <span style="white-space:nowrap">84㎡ 약 33억원</span><br>
    <span style="white-space:nowrap">빌릴 수 있는 돈은 2억원</span></div>
  <div style="font-size:29px;color:var(--mute);margin-top:28px">얼마 · 언제 · 주의할 점</div>
</div>""" + foot()

insta["02-price"] = top("02") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"왜 다들 로또라고 해요?"</div>
    <div class="a gtx">옆 단지가 70억대에 팔렸거든요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    같은 84㎡인데 분양가는 <b>절반이 안 돼요.</b>
    다만 옆 단지 값은 작년 거래라 지금 값은 아니에요.</div>
</div>""" + foot()

insta["03-cash"] = top("03") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">당첨되면 내 돈으로 내야 하는 몫</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">31억</div>
  <div class="bigcap">33억 집에 대출은 2억까지라서</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세금이랑 옵션은 <b>따로</b> 들어요.</div>
</div>""" + foot()

insta["04-budget"] = top("04") + """
<div class="mid" style="justify-content:center">
  <div class="qbox">
    <div class="q">"돈 빌려준다는 광고 봤어요"</div>
    <div class="a gtx">10억을 연 7%면, 한 달 이자 약 583만원이에요.</div>
  </div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    세입자 돈으로 메우는 방법도 돌지만
    <b>바로 세를 놓을 수 있는지</b>부터 확인해야 해요.</div>
</div>""" + foot()

insta["05-when"] = top("05") + """
<div class="mid" style="justify-content:center">
  <div style="font-size:31px;color:var(--mute)">청약은 언제?</div>
  <div class="bignum gtx" style="margin-top:10px;font-size:130px">1월</div>
  <div class="bigcap">공고가 또 밀렸어요</div>
  <div style="font-size:31px;color:var(--body);margin-top:26px;line-height:1.62;word-break:keep-all">
    빨라야 <b>24일 공고</b>라는 얘기가 있어요.
    100가구 중 52가구는 특별공급이에요.</div>
</div>""" + foot()

insta["06-tip"] = top("06") + """
<div class="mid">
  <h1 class="serif" style="font-size:44px;margin-bottom:24px">반포124 넣기 전에</h1>
  <div class="flow" style="gap:18px">
""" + checks([
    ("공고 날짜 확인", "그날 기준으로 자격이랑 점수를 따져요"),
    ("내 돈 계산", "대출 2억 빼고 세금까지 더해 보기"),
    ("살아야 하는 기간", "바로 세 놓을 수 있는지 공고문에서"),
], fs=26) + """
  </div>
  <div class="note" style="margin-top:22px">저장해 두고 보세요</div>
</div>""" + foot()

base.render(SLUG, insta, extra_css=COLCSS, themes=["insta"])
