# -*- coding: utf-8 -*-
"""리포트 #162 (2026-12-17 목 · 청약 비교형) 서초 롯데캐슬 아트팰리스 청약 결과. #161 포스트에 얹었다.

메인 검색어: 서초 롯데캐슬 아트팰리스
글 종류: 목요일 청약 단지 비교형. #159(12/14) 후속, 새 숫자 = 특공·1순위 경쟁률.
핫이슈 훑기: 아트팰리스 1순위 24.5대 1(뉴스1·파이낸셜포스트·한국경제TV·뉴스프라임 12/15~16) → 오늘 씀. 반포124 공고 12/17 예정은 특공 D-1(12/27)에 씀.
정책 공지: 국토부 12/15(공시가격·도시정비법 시행령 입법예고)는 #161에서 씀 → 새 건 없음.

수치와 검산
  사건일과 오늘의 간격: 특공 12/14 → 3일 · 1순위 12/15 → 2일 · 결과 보도 12/15~16 → 1~2일.
  특공 54가구 2,056건 → 38.07 ✓ · 생애최초 7가구 1,475건 → 210.71 ✓ · 39B 생애최초 2가구 745 → 372.5 ✓ · 신혼 19가구 381 → 20.05 ✓
  특공 타입: 39B 13가구 964 → 74.15 ✓ · 35 42.38 · 46 38.8 · 37B 35.75 · 37C 9.63 · 37A 6.63
  1순위 92가구 2,257명 → 24.53 ✓ · 46㎡ 9가구 577 → 64.11 ✓ · 39B 39.8 · 37B 22.4 · 37C 6.0
  합계 2,056 + 2,257 = 4,313 / 146 = 29.5 ✓
  비교: 10대 건설사 1~11월 평균 9.27대 1(파이낸셜뉴스 12/14) · 세종 엘 수자인 1순위 7.99(#155)
  대시보드 세로(38.07 → 86%): 24.5 → 55.3 · 9.27 → 20.9 · 7.99 → 18.0
  카드2(372.5 → 100): 210.7 → 56.6 · 38.1 → 10.2 · 20.1 → 5.4
  카드3(64.1 → 100): 39.8 → 62.1 · 24.5 → 38.2 · 22.4 → 34.9 · 6.0 → 9.4
  카드4(9,768 → 100): 9,616 → 98.4 · 5,029 → 51.5
  카드5(38.1 → 100): 24.5 → 64.3 · 9.27 → 24.3 · 7.99 → 21.0
  46㎡ 11억7,340만 · 계약금 1억1,734만 · 잔금 10억5,606만 ✓ · LTV 40% 4억6,936만 · 자기 돈 7억404만 ✓
  100명 기준: 46㎡ 9/577 = 1.56% · 1순위 평균 92/2,257 = 4.1%

단정하지 않은 것
  · 1순위 24.5대 1이 해당지역만인지 기타지역 포함인지 → 보도 기준 '1순위'로만 씀
  · 가점 커트라인은 23일 발표 뒤에 나옴
  · 재당첨 제한이 반포124 청약에 어떻게 걸리는지 → 공고문
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-16-gongsi-2027-standard.html"
SLUG, PRE = "2026-12-17-seocho-artpalace-result", "sap1217"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 162, "2026-12-17"
PREV_SLUG = "gongsi-2027-standard"
BANNED = ["공시가격알리미", "5.45%", "표준지"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "서초 롯데캐슬 아트팰리스 1순위 마감, 46㎡는 64대 1"
DESC = ("서초 롯데캐슬 아트팰리스 1순위 청약이 92가구에 2,257명이 몰려 평균 24.5대 1로 전 주택형 마감됐습니다. 전용 46㎡는 64.1대 1, "
        "특별공급 생애최초는 210.7대 1이었습니다. 올해 10대 건설사 평균과 비교하고 23일 발표, 1월 계약 자금을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="서초 롯데캐슬 아트팰리스 1순위 24.5대 1, 특공 38.1대 1. 46㎡는 64.1대 1, 생애최초는 210.7대 1. 발표 12월 23일.">
<meta property="og:type" content="article">
<meta property="og:image" content="{OG}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{URL}">
<link rel="canonical" href="{URL}">
<link rel="alternate" type="application/rss+xml" title="부동산 인사이트 RSS" href="../feed.xml">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"NewsArticle",
 "headline":"{TITLE}",
 "description":"{DESC}",
 "image":"{OG}",
 "datePublished":"{DATE}","dateModified":"{DATE}",
 "author":{{"@type":"Organization","name":"부동산 인사이트"}},
 "publisher":{{"@type":"Organization","name":"부동산 인사이트"}},
 "mainEntityOfPage":"{URL}","inLanguage":"ko"}}
</script>'''

HEADER = f'''<header>
  <div class="eyebrow">2026 · 12월 부동산 키워드 리포트 #{NO}</div>
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">아트팰리스 1순위,<br>24.5대 1 마감</h1>
  <p class="sub"><strong>서초 롯데캐슬 아트팰리스</strong> 1순위 청약이 전 주택형 마감됐습니다. 92가구에 2,257명, 전용 46㎡는 64.1대 1이었습니다. <span class="mark">당첨자 발표는 12월 23일, 계약은 1월 4일부터입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/15 1순위</div><div class="kw">24.5대 1</div>
      <p>92가구에 <strong>2,257명</strong>.</p></div>
    <div class="kcard"><div class="hot">특별공급</div><div class="kw">38.1대 1</div>
      <p>54가구에 <strong>2,056건</strong>.</p></div>
    <div class="kcard"><div class="hot">생애최초</div><div class="kw">210.7대 1</div>
      <p>7가구에 <strong>1,475건</strong>.</p></div>
    <div class="kcard"><div class="hot">당첨자 발표</div><div class="kw">12월 23일</div>
      <p>계약은 <strong>1월 4~6일</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>청약 경쟁률 비교 (대 1)</h3>
    <span class="badge">올해 평균의 2.6배</span>
    <div class="cols">
      <div class="col"><div class="v" style="--h:86%">38.1</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v" style="--h:55.3%">24.5</div><div class="barv" style="--h:55.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:20.9%">9.27</div><div class="barv" style="--h:20.9%"></div></div>
      <div class="col dim"><div class="v" style="--h:18%">7.99</div><div class="barv" style="--h:18%"></div></div>
    </div>
    <div class="collbl"><span>아트팰리스 특공</span><span>아트팰리스 1순위</span><span>10대 건설사 평균</span><span>세종 엘 수자인</span></div>
    <p class="cap">한국부동산원 청약홈 집계 보도(2026년 12월 15일) 기준입니다. 10대 건설사 평균은 올해 1~11월 1순위 평균(파이낸셜뉴스 12월 14일), 세종 엘 수자인은 12월 1순위 결과입니다. 막대 길이는 38.1을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 서초 롯데캐슬 아트팰리스 1순위 마감"),
    ("02-special", "특공 생애최초 210.7대 1"),
    ("03-types", "1순위 타입별, 46㎡ 64.1대 1"),
    ("04-price", "3.3㎡당 5,029만원, 서초구 평균의 절반"),
    ("05-compare", "올해 평균 9.27대 1의 2.6배"),
    ("06-check", "아트팰리스 청약자, 지금 확인할 3가지"),
]

imgs = "\n".join(
    f'    <img class="card-art" data-file="{PRE}-{n}.png" src="../images/cards/report/{PRE}-{n}.png"'
    f' alt="카드뉴스 {i}/6 · {d}" loading="lazy" width="1080" height="1080">'
    for i, (n, d) in enumerate(CARDNAMES, 1))
CARDS = f'''<section id="cards">
  <h2>카드뉴스로 한눈에</h2>
  <p class="cards-hint">옆으로 넘기며 핵심만. 이미지를 저장해 활용하셔도 좋습니다.</p>
  <div class="ilabel"><span class="s">현재 테마의 카드 6장</span><button class="allbtn" type="button" data-all="theme" data-fn="cards" data-count="6">⬇ 6장 전체 저장</button></div>
  <div class="cards">
{imgs}
  </div>
</section>'''

ARTICLE = '''<article data-tags="서초 롯데캐슬 아트팰리스,아트팰리스 경쟁률,서초 청약,청약 경쟁률,분양가상한제,생애최초 특별공급,서초구 분양,롯데건설,디에이치 반포124,청약 당첨자 발표">
  <h2>서초 롯데캐슬 아트팰리스 1순위 마감, 46㎡는 64대 1</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 서초 롯데캐슬 아트팰리스 1순위 마감"></span>

  <p><strong>3줄 요약</strong><br>서초 롯데캐슬 아트팰리스 1순위 청약에 92가구 모집, 2,257명이 신청해 평균 24.5대 1로 전 주택형이 마감됐습니다.<br>하루 전 특별공급은 54가구에 2,056건으로 38.1대 1이었고, 생애최초는 7가구에 1,475건이 몰려 210.7대 1이었습니다.<br>당첨자 발표는 12월 23일, 계약은 2027년 1월 4~6일이고 46㎡ 기준 계약금은 1억1,734만원입니다.</p>

  <p>서초 롯데캐슬 아트팰리스 청약 결과가 나왔습니다. 한국부동산원 청약홈 집계에 따르면 15일 1순위 청약에서 92가구 모집에 2,257명이 신청해 평균 24.5대 1을 기록했고, 미달 없이 모든 주택형이 마감됐습니다. 14일 특별공급까지 합치면 146가구에 4,313건이 들어왔습니다. 한 가구에 약 29.5명꼴입니다.</p>
  <p>이 단지는 서초구 서초동 1448번지 일대를 재건축해 지하 5층에서 지상 최고 36층, 2개 동 835가구로 짓습니다. 일반분양은 전용 35~46㎡ 소형 6개 타입 146가구뿐이고, 남부터미널역 바로 앞입니다. 분양가상한제가 적용돼 3.3㎡당 평균 분양가가 5,029만원으로 정해졌고, 롯데건설은 서초구 평균 매매가의 절반 수준이라고 홍보했습니다.</p>

  <h3>서초 롯데캐슬 아트팰리스 특공, 생애최초만 210대 1</h3>
  <div class="chart" data-img="카드뉴스 2번 · 특공 생애최초 210.7대 1">
    <h3>특별공급 유형별 경쟁률 (대 1)</h3>
    <div class="bar"><label>39B 생애최초</label>
      <div class="rail"><div class="fill" style="width:100%">372.5</div></div></div>
    <div class="bar"><label>생애최초 전체</label>
      <div class="rail"><div class="fill" style="width:56.6%">210.7</div></div></div>
    <div class="bar"><label>특공 평균</label>
      <div class="rail"><div class="fill gray" style="width:10.2%"></div><span class="railval">38.1</span></div></div>
    <div class="bar"><label>신혼부부</label>
      <div class="rail"><div class="fill gray" style="width:5.4%"></div><span class="railval">20.1</span></div></div>
    <p class="cap">청약홈 집계 보도(2026년 12월 15일) 기준입니다. 막대 길이는 372.5를 기준으로 맞췄습니다.</p>
  </div>
  <p>특별공급 54가구에는 2,056건이 들어와 평균 38.1대 1이었습니다. 이 가운데 생애최초가 7가구에 1,475건으로 신청의 72%를 차지했습니다. 경쟁률은 210.7대 1이고, 전용 39㎡B 생애최초 2가구에는 745건이 몰려 372.5대 1까지 올라갔습니다.</p>
  <p>반대로 신혼부부는 19가구에 381건, 20.1대 1이었습니다. 물량이 생애최초의 2.7배였는데 신청은 4분의 1 수준이었습니다. 전용 35~46㎡ 소형이라 아이가 있는 신혼부부보다 1~2인 가구가 많은 생애최초 수요에 더 맞았다는 해석이 나옵니다. 주택형별로는 39㎡B가 13가구에 964건(74.2대 1)으로 가장 높았고, 35㎡ 42.4대 1, 46㎡ 38.8대 1, 37㎡B 35.8대 1 순이었습니다. 37㎡C(9.6대 1)와 37㎡A(6.6대 1)는 한 자릿수에 그쳤습니다.</p>
  <p>특공에서 떨어진 사람도 일반공급 1순위에 다시 넣을 수 있었기 때문에 두 숫자를 단순히 더한 4,313건이 모두 다른 사람은 아닙니다. 그래도 특공 신청자가 1순위 신청자와 비슷한 규모였다는 점은 무주택 실수요자가 이 단지에 얼마나 몰렸는지 보여 줍니다.</p>

  <h3>1순위 타입별 경쟁률, 46㎡가 64대 1</h3>
  <div class="chart" data-img="카드뉴스 3번 · 1순위 타입별, 46㎡ 64.1대 1">
    <h3>1순위 주택형별 경쟁률 (대 1)</h3>
    <div class="bar"><label>46㎡</label>
      <div class="rail"><div class="fill" style="width:100%">64.1</div></div></div>
    <div class="bar"><label>39㎡B</label>
      <div class="rail"><div class="fill gray" style="width:62.1%">39.8</div></div></div>
    <div class="bar"><label>1순위 평균</label>
      <div class="rail"><div class="fill gray" style="width:38.2%">24.5</div></div></div>
    <div class="bar"><label>37㎡B</label>
      <div class="rail"><div class="fill gray" style="width:34.9%">22.4</div></div></div>
    <div class="bar"><label>37㎡C</label>
      <div class="rail"><div class="fill gray" style="width:9.4%"></div><span class="railval">6.0</span></div></div>
    <p class="cap">청약홈 집계 보도(2026년 12월 15일) 기준입니다. 35㎡·37㎡A 1순위 경쟁률은 보도에서 확인되지 않아 뺐습니다. 막대 길이는 64.1을 기준으로 맞췄습니다.</p>
  </div>
  <p>가장 큰 전용 46㎡가 9가구에 577명이 신청해 64.1대 1로 1순위 최고였습니다. 100명이 넣으면 1.6명만 붙는 셈입니다. 이어 39㎡B 39.8대 1, 37㎡B 22.4대 1이었고, 37㎡C가 6.0대 1로 가장 낮았습니다. 1순위 평균 24.5대 1로 보면 100명 가운데 약 4명이 당첨됩니다.</p>
  <p>46㎡에 사람이 몰린 이유는 단순합니다. 이 단지에서 방 두 개가 제대로 나오는 거의 유일한 면적이기 때문입니다. 35~39㎡는 원룸이나 1.5룸에 가까워 실거주보다는 첫 집, 혹은 나중에 갈아타기 위한 발판으로 보는 사람이 많습니다. 같은 단지 안에서도 면적이 조금 크다는 이유로 경쟁률이 10배 이상 벌어졌습니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 경쟁률이 낮은 타입이 꼭 당첨되기 쉬운 것은 아닙니다. 전용 60㎡ 이하라 일반공급 일부를 가점으로, 나머지를 추첨으로 뽑는데, 가점이 높은 사람은 경쟁률과 상관없이 먼저 자리를 가져갑니다. 커트라인 가점은 23일 당첨자 발표 뒤 청약홈에서 확인할 수 있습니다.</p>

  <h3>서초 롯데캐슬 아트팰리스 분양가, 서초구 평균의 절반</h3>
  <div class="chart" data-img="카드뉴스 4번 · 3.3㎡당 5,029만원, 서초구 평균의 절반">
    <h3>3.3㎡당 가격 비교 (만원)</h3>
    <div class="bar"><label>반포124 분양가</label>
      <div class="rail"><div class="fill gray" style="width:100%">9,768</div></div></div>
    <div class="bar"><label>서초구 평균 매매</label>
      <div class="rail"><div class="fill gray" style="width:98.4%">9,616</div></div></div>
    <div class="bar"><label>아트팰리스 분양가</label>
      <div class="rail"><div class="fill" style="width:51.5%">5,029</div></div></div>
    <p class="cap">아트팰리스는 분양가 평균, 서초구 평균은 롯데건설 제시값, 반포124는 서초구 분양가심사위원회 확정값(2026년 12월 4일)입니다. 막대 길이는 9,768만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>사람이 몰린 가장 큰 이유는 값입니다. 아트팰리스 3.3㎡당 평균 분양가 5,029만원은 롯데건설이 제시한 서초구 평균 매매가 9,616만원의 52.3%입니다. 같은 서초구에서 오늘 입주자모집공고가 예정된 디에이치 반포124의 9,768만원과 비교하면 4,739만원 낮습니다.</p>
  <p>다만 이 비교는 서초구 전체 평균과의 비교입니다. 서초구 평균에는 반포·잠원의 큰 평형 신축이 섞여 있어서, 남부터미널역 주변 같은 면적 아파트와 직접 견준 값은 아닙니다. 주변 소형 실거래가는 국토교통부 실거래가 공개시스템에서 단지별로 따로 확인해야 하고, 이번 글에서는 시세 차익을 숫자로 단정하지 않았습니다.</p>
  <p>집 한 채 값으로 바꾸면 전용 46㎡ 분양가는 11억7,340만원입니다. 계약금 10% 1억1,734만원을 1월 계약 때 내고, 나머지 90%인 10억5,606만원은 입주 때 잔금으로 냅니다. 중도금이 없는 대신 잔금이 한 번에 몰리는 구조입니다. 잔금 때 시가 기준 담보인정비율 40%를 가정하면 대출은 4억6,936만원이고, 나머지 7억404만원은 자기 돈으로 마련해야 합니다. 실제 대출 한도는 입주 시점 규제와 소득에 따라 달라집니다.</p>
  <p>분양가상한제 단지라 당첨 뒤 지켜야 할 조건도 있습니다. 전매 제한과 실거주 의무가 붙을 수 있고, 기간은 지역과 단지에 따라 다르므로 입주자모집공고문의 해당 조항을 먼저 읽어 두는 편이 좋습니다. 잔금 때 전세를 놓아 돈을 맞추려는 계획이라면 실거주 의무가 있는지가 특히 중요합니다. 이 조건 하나로 필요한 자기 돈이 수억 원 달라집니다.</p>

  <h3>올해 청약과 비교하면, 평균의 2.6배</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 올해 평균 9.27대 1의 2.6배"></span>
  <p>올해 1~11월 10대 건설사 아파트 1순위 평균 경쟁률은 9.27대 1이었습니다. 아트팰리스 1순위 24.5대 1은 그 2.6배입니다. 이달 초 세종 엘 수자인은 1순위 1,113가구에 8,892건, 7.99대 1이었고 6개 타입이 2순위로 넘어갔습니다. 물량이 많은 지방 대단지와 소형 146가구 단지를 같은 줄에 놓을 수는 없지만, 서울 분양가상한제 단지에 수요가 얼마나 쏠리는지는 분명히 보입니다.</p>
  <p>서울 안에서 보면 과열 수준은 아닙니다. 지난달 잠실 래미안아이파크 무순위 3가구에는 6만3,950명이 몰렸습니다. 무순위는 청약통장 없이 무주택자면 누구나 넣을 수 있어 숫자가 훨씬 커집니다. 아트팰리스는 통장 순위와 거주 요건을 갖춘 사람만 넣는 일반 청약이라 2천 명대에서 멈췄습니다.</p>
  <p>다음 관심은 디에이치 반포124로 넘어갑니다. 오늘 입주자모집공고가 예정돼 있고, 보도된 일정은 28일 특별공급입니다. 일반분양만 1,801가구라 아트팰리스의 12배가 넘습니다. 두 단지에 모두 청약한 사람은 아트팰리스 당첨 뒤 재당첨 제한이 반포124에 어떻게 걸리는지 오늘 나오는 공고문의 신청 자격 조항에서 확인해야 합니다.</p>
  <p>아트팰리스 쪽 남은 일정도 촘촘합니다. 23일 발표가 나면 당첨자는 공고문에 나온 기간에 자격 확인 서류를 내고, 1월 4일부터 6일까지 사흘 동안 계약합니다. 계약을 포기하거나 부적격으로 빠지는 물량은 예비입주자에게 먼저 차례가 가고, 그래도 남으면 무순위 청약으로 다시 나올 수 있습니다. 이 정도 경쟁률이면 예비입주자 단계에서 대부분 채워질 가능성이 크지만, 무순위 공고가 나오는지는 1월 계약이 끝난 뒤 청약홈에서 확인할 수 있습니다.</p>

  <h3>서초 롯데캐슬 아트팰리스 청약자, 지금 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 아트팰리스 청약자, 지금 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="sap1217-06-check.png" src="../images/cards/report/sap1217-06-check.png" alt="체크포인트 카드 · 1. 23일 발표, 2. 계약금, 3. 반포124 공고" loading="lazy" width="1080" height="1080">
    <figcaption>지금 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>23일 발표</strong>. 청약홈에서 당첨 여부와 가점 커트라인을 봅니다.</li>
    <li><strong>계약금</strong>. 46㎡ 기준 1억1,734만원을 1월 4~6일 계약 때 냅니다.</li>
    <li><strong>반포124 공고</strong>. 재당첨 제한이 걸리는지 오늘 공고문에서 봅니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>서초 롯데캐슬 아트팰리스</strong>는 1순위 92가구에 2,257명이 몰려 24.5대 1로 전 주택형 마감됐고, 특별공급은 38.1대 1, 생애최초는 210.7대 1이었습니다. 전용 46㎡가 64.1대 1로 가장 높았습니다. <span class="mark">3.3㎡당 5,029만원으로 서초구 평균의 절반이지만 잔금 90%를 한 번에 내는 구조라, 당첨 전에 자금 계획부터 세워야 합니다.</span> 발표는 12월 23일, 계약은 1월 4~6일입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 경쟁률은 한국부동산원 청약홈 집계 보도 기준이며 중복 신청이 섞여 있을 수 있습니다. 대출 계산은 가정입니다. 당첨 여부와 계약 조건은 청약홈과 입주자모집공고문에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 서초 롯데캐슬 아트팰리스 특별공급·1순위 청약 결과 보도(2026-12-15~16, 뉴스1·파이낸셜포스트·스트레이트뉴스·한국경제TV) · 파이낸셜뉴스 10대 건설사 청약 경쟁률(2026-12-14) · 디에이치 반포124 분양가 확정 보도(2026-12-04, MTN) · 한국부동산원 청약홈<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''
KW = "서초 롯데캐슬 아트팰리스"

for _p in sorted((ROOT / "posts").glob("*.html")):
    if _p.name != DST.name and f"{PRE}-01-cover.png" in _p.read_text(encoding="utf-8"):
        raise SystemExit(f"접두어 {PRE} 를 {_p.name} 이 이미 쓰고 있다.")

src = SRC.read_text(encoding="utf-8")


def cut(text, start, end, block):
    a = text.index(start)
    b = text.index(end, a) + len(end)
    return text[:a] + block + text[b:]


out = cut(src, "<title>", "</script>", HEAD)
out = cut(out, "<header>", "</header>", HEADER)
out = cut(out, '<section id="dashboard">', "</section>", DASH)
out = cut(out, '<section id="cards">', "</section>", CARDS)
out = cut(out, "<article ", "</article>", ARTICLE)
out = cut(out, "<footer>", "</footer>", FOOTER)
out = re.sub(r'<div class="trace"></div>\n\n<section id="insta".*?</section>\n\n<footer>',
             '<div class="trace"></div>\n\n<footer>', out, count=1, flags=re.S)

assert PREV_SLUG not in out
for _b in BANNED:
    assert _b not in out, _b
assert out.count(f"리포트 #{NO}") == 1
assert f"데이터 기준일 {DATE}" in out
assert '</article>\n\n<div class="trace"></div>\n\n<footer>' in out
assert out.count("<script") == out.count("</script>")
for _m in re.finditer(r'<span class="imgslot"[^>]*>', out):
    assert out[_m.end():_m.end() + 7] == "</span>"
assert "—" not in out
assert 'rel="icon"' in out
assert out.count('data-all="theme"') == 1
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
