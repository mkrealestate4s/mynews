# -*- coding: utf-8 -*-
"""리포트 #157 (2026-12-12 토 데일리) 잠실 장미 재건축 시공사 입찰공고, 총회는 내년 4월. #156 을 복제해 교체한다.

메인 검색어: 잠실 장미 재건축
틀: 일정형 (토요일 구 단위 동네 리포트 · 송파). 달력 카드를 3줄 요약 바로 아래에.
핫이슈 훑기: 잠실 장미1·2·3차 시공사 입찰공고 + 현대건설 출사표(12/11 한국경제·서울경제·파이낸셜뉴스·헤럴드경제·아시아경제·이데일리) → 오늘 씀.
  새 로또·줍줍 공고 없음 · 목동8단지 총회 12/12 는 #153(12/8)에서 다뤘고 결과는 오늘 밤이라 후속 후보.
중복 확인: 최근 7편(압구정 거래·청약 묶음·목동8단지·토허·세종·주담대) 중 송파 재건축 글 없음. 장미는 9월 이후 처음.

수치와 검산
  사건일과 오늘의 간격: 장미 입찰공고 12/11 → 1일.
  장미: 3,522 → 5,129가구(+1,607) · 최고 49층 · 공사비 3조원대(업계 추정) · 3월 도계위 · 7월 정비계획 변경 고시 · 8월 통합심의 신청
    · 10/8 이사회 부결 5:6:1(MTN) · 12/7 MTN: 11일 공고, 연내 1차 현설, 2027-04-24 총회 계획
    · 현대건설 11일 임직원 100여 명 출근길 인사, 파크리오 상가 디에이치 잠실 라운지 · 삼성물산·GS·롯데 초기 관심(관측)
  오금현대: 11/25 입찰 마감 삼성물산 단독 유찰 · 2차 입찰 예정 · 예정 공사비 1조6,642억 3.3㎡당 962만원 · 내년 상반기 선정, 6월 통합심의, 12월 사업시행인가 접수 목표(MTN)
  잠실주공5: 7월 사업시행계획인가 · 최고 65층 6,411가구
  부동산원 12/7 기준(12/10 발표): 송파 −0.58 강남 −0.38 서초 −0.23 서울 −0.05(2주 연속) · 11/30 기준 송파 −0.57
  대시보드 세로 (6,411 → 86): 3,522 47.2 · 5,129 68.8
  카드3 (6,411 → 100): 3,522 54.9 · 5,129 80.0 · 카드5 (0.58 → 100): 0.38 65.5 · 0.23 39.7 · 0.05 8.6
  예시: 20억 × 0.58% = 1,160만원

단정하지 않은 것
  · 현설 날짜·입찰 마감일·예정가격: 보도에서 확인 못 함 → 정보몽땅 공고문 안내
  · 총회 4/24 는 조합 계획(보도) · 계획 가구수는 통합심의 전 · 어느 건설사 유력은 관측
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-11-mortgage-riskweight.html"
SLUG, PRE = "2026-12-12-jamsil-jangmi", "jmr"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 157, "2026-12-12"
PREV_SLUG = "mortgage-riskweight"
BANNED = ["위험가중치", "mrw-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "잠실 장미 재건축 시공사 입찰공고, 총회는 내년 4월"
DESC = ("잠실 장미 재건축 조합이 12월 11일 시공사 입찰공고를 냈습니다. 연내 현장설명회, 2027년 4월 24일 총회가 조합 계획입니다. "
        "3,522가구를 5,129가구로 다시 짓는 계획과 오금현대 2차 입찰, 송파 집값 −0.58%까지 송파 재건축 일정을 날짜순으로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="12월 11일 입찰공고, 연내 현장설명회, 내년 4월 24일 총회(계획). 3,522가구 → 5,129가구, 최고 49층.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">잠실 장미 재건축 시공사 입찰공고,<br>총회는 내년 4월</h1>
  <p class="sub"><strong>잠실 장미 재건축</strong> 조합이 12월 11일 시공사 입찰공고를 냈습니다. <span class="mark">공고는 시작이고, 시공사가 정해지는 날은 2027년 4월 24일 총회(조합 계획)입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 입찰공고</div><div class="kw">12월 11일</div>
      <p>장미1·2·3차 <strong>시공사 선정 시작</strong>.</p></div>
    <div class="kcard"><div class="hot">계획 가구</div><div class="kw">5,129</div>
      <p>지금 3,522가구, <strong>최고 49층</strong>.</p></div>
    <div class="kcard"><div class="hot">선정 총회(계획)</div><div class="kw">4월 24일</div>
      <p>2027년, <strong>조합 계획</strong> 기준.</p></div>
    <div class="kcard"><div class="hot">송파 아파트값</div><div class="kw">−0.58%</div>
      <p>12월 첫째 주, <strong>서울 최대 낙폭</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>잠실 재건축 두 단지 가구 수 (가구)</h3>
    <span class="badge">계획은 확정 전</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:47.2%">3,522</div><div class="barv" style="--h:47.2%"></div></div>
      <div class="col"><div class="v gtx" style="--h:68.8%">5,129</div><div class="barv" style="--h:68.8%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">6,411</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>장미 지금</span><span>장미 계획</span><span>주공5 계획</span></div>
    <p class="cap">한국경제·아시아경제 2026년 12월 11일 보도, 잠실주공5단지는 2026년 7월 사업시행계획인가 보도 기준입니다. 계획 가구수는 통합심의 등을 거치며 바뀔 수 있습니다. 막대 길이는 최댓값 6,411가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 잠실 장미 재건축 시공사 입찰공고, 총회는 내년 4월"),
    ("02-calendar", "송파 재건축, 날짜로 보면"),
    ("03-size", "3,522가구가 5,129가구로"),
    ("04-who", "현대건설은 먼저 움직였다"),
    ("05-price", "송파 −0.58%, 서울에서 가장 많이 내렸다"),
    ("06-check", "잠실 장미 재건축, 지금 볼 3가지"),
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

ARTICLE = '''<article data-tags="잠실 장미 재건축,잠실 장미아파트,장미1·2·3차,송파 재건축,시공사 입찰공고,현대건설,오금현대 재건축,잠실주공5단지,송파구,재건축 일정">
  <h2>잠실 장미 재건축 시공사 입찰공고, 총회는 내년 4월</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 잠실 장미 재건축 시공사 입찰공고, 총회는 내년 4월"></span>

  <p><strong>3줄 요약</strong><br>잠실 장미 재건축 조합이 11일 시공사 선정 입찰공고를 냈습니다.<br>연내 1차 현장설명회를 열고 2027년 4월 24일 총회에서 시공사를 뽑는 게 조합 계획입니다.<br>송파는 오금현대 2차 입찰도 남아 있고, 아파트값은 12월 첫째 주 0.58% 내려 서울에서 가장 많이 빠졌습니다.</p>

  <p>잠실 장미 재건축이 시공사 선정 절차에 들어갔습니다. 송파구 신천동 장미1·2·3차 조합이 11일 입찰공고를 냈고, 같은 날 아침 현대건설 임직원 100여 명이 단지 앞에서 출근길 인사를 하며 수주 의사를 드러냈습니다. 처음 구상은 9월 공고, 내년 1월 총회였는데 석 달 가까이 늦어졌습니다. <span class="mark">이번 달부터 내년 상반기까지 송파 재건축 일정이 몰려 있어 날짜순으로 정리했습니다.</span></p>

  <h3>12월 11일, 잠실 장미 재건축 입찰공고</h3>
  <div class="chart" data-img="카드뉴스 2번 · 송파 재건축, 날짜로 보면">
    <h3>송파 재건축 일정 (보도 기준)</h3>
    <h4>2026년 12월 11일 · 장미</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">공고</span>
      <span class="desc">시공사 선정 입찰공고.</span></div>
    <h4>2026년 12월 중 · 장미</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">현설</span>
      <span class="desc">1차 현장설명회(조합 계획).</span></div>
    <h4>2027년 상반기 · 오금현대</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2차 입찰</span>
      <span class="desc">11월 25일 단독 응찰로 유찰된 뒤.</span></div>
    <h4>2027년 4월 24일 · 장미</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">총회</span>
      <span class="desc">시공사 선정 총회(조합 계획).</span></div>
    <p class="cap">머니투데이방송 2026년 12월 7일·11월 25일, 한국경제 12월 11일 보도 기준입니다. 현장설명회 날짜와 입찰 마감일은 공고문에서 확인하십시오.</p>
  </div>
  <p>결론부터 말하면 공고는 시작일 뿐이고, 시공사가 정해지는 날은 내년 4월로 잡혀 있습니다. 머니투데이방송 7일 보도에 따르면 조합은 대의원회 의결을 거쳐 11일 공고를 내고, 연내 1차 현장설명회를 연 뒤 2027년 4월 24일 시공사 선정 총회를 열 계획입니다. 공고에서 총회까지 넉 달 남짓입니다.</p>
  <p>이 일정이 나오기까지 여러 번 밀렸습니다. 10월 8일에는 시공사 선정계획서가 이사회에서 찬성 5, 반대 6, 무효·기권 1로 한 표 차이 부결됐다는 보도가 나왔고, 그 뒤 잡았던 11월 중순 공고 목표도 지나갔습니다. 공고가 나갔다고 남은 일정이 다시 밀리지 않는다는 보장은 없습니다.</p>
  <p>현장설명회 날짜와 입찰 마감일은 아직 보도로 확인하지 못했습니다. 공고문 원문은 서울시 정비사업 정보몽땅(cleanup.seoul.go.kr) 입찰공고 게시판에 올라옵니다. 현설에 몇 곳이 오느냐가 경쟁입찰이 성립할지 가늠하는 첫 신호입니다.</p>
  <p>경쟁이 붙느냐는 조합원에게 공사비와 조건이 달라지는 문제입니다. 최근 서울 대형 재건축은 단독 응찰이 잦았습니다. 오금현대는 11월 25일 입찰에 삼성물산만 들어와 유찰됐고, 여의도 삼익·은하와 목동8단지도 한 곳만 들어와 수의계약 수순을 밟았습니다. 장미가 이 흐름을 깰지가 이번 입찰의 관전 포인트입니다.</p>

  <h3>잠실 장미 재건축, 3,522가구가 5,129가구로</h3>
  <div class="chart" data-img="카드뉴스 3번 · 3,522가구가 5,129가구로">
    <h3>잠실 재건축 가구 수 (가구)</h3>
    <div class="bar"><label>장미 지금</label>
      <div class="rail"><div class="fill gray" style="width:54.9%">3,522</div></div></div>
    <div class="bar"><label>장미 계획</label>
      <div class="rail"><div class="fill" style="width:80%">5,129</div></div></div>
    <div class="bar"><label>주공5 계획</label>
      <div class="rail"><div class="fill gray" style="width:100%">6,411</div></div></div>
    <p class="cap">한국경제 2026년 12월 11일 보도, 잠실주공5단지는 2026년 7월 사업시행계획인가 보도 기준입니다. 장미 계획은 통합심의 전이라 바뀔 수 있습니다. 막대 길이는 최댓값 6,411가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>잠실 장미 재건축은 지금 3,522가구를 헐고 최고 49층 5,129가구로 다시 짓는 사업입니다. 1,607가구가 늘어납니다. 이름은 장미1·2·3차로 세 단지지만 조합 하나가 함께 재건축을 추진하고, 시공사도 이번 입찰로 함께 뽑습니다. 3월 서울시 도시계획위원회 심의를 통과했고 7월 정비계획 변경 고시를 마쳤으며, 8월에 건축·교통 등을 한 번에 보는 통합심의를 신청해 절차를 밟고 있습니다.</p>
  <p>다만 이 숫자는 확정이 아닙니다. 계획 가구수는 심의 단계마다 바뀌어 왔습니다. 2024년에는 4,800가구 안이 보도됐고, 그 뒤 5,105가구에서 5,129가구로 조정됐습니다. 통합심의를 거치며 한 번 더 바뀔 수 있습니다.</p>
  <p>바로 옆 잠실주공5단지와 비교하면 규모가 짐작됩니다. 주공5단지는 올해 7월 사업시행계획인가를 받았고 최고 65층 6,411가구로 계획돼 있습니다. 두 단지를 합치면 1만1,000가구가 넘습니다. 잠실역에서 한강 쪽으로 이어지는 땅이 몇 년 안에 차례로 공사에 들어간다는 뜻입니다.</p>
  <p>공사비는 업계에서 3조원대로 봅니다. 조합이 정한 예정가격은 공고문에 나오는데, 이번 보도들에서는 확인하지 못했습니다. 3조원은 업계 추정치로만 읽는 게 맞습니다.</p>

  <h3>연내 현장설명회, 현대건설은 먼저 움직였다</h3>
  <div class="chart" data-img="카드뉴스 4번 · 현대건설은 먼저 움직였다">
    <h3>장미 수주전, 지금까지 나온 것</h3>
    <h4>현대건설</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">출사표</span>
      <span class="desc">11일 출근길 인사, 파크리오 상가에 라운지.</span></div>
    <h4>삼성물산·GS건설·롯데건설</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">관심</span>
      <span class="desc">초기 관심 보도. 입찰 여부는 아직 모른다.</span></div>
    <h4>시공사</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">미정</span>
      <span class="desc">입찰 마감과 총회 뒤에야 정해진다.</span></div>
    <p class="cap">한국경제·헤럴드경제·아시아경제 2026년 12월 11일 보도 기준입니다. 건설사 관심은 관측이고 입찰 결과가 아닙니다.</p>
  </div>
  <p>현대건설은 공고 당일 가장 먼저 움직였습니다. 임직원 100여 명이 장미 일대에서 출근길 주민들에게 인사했고, 현수막에는 "잠실의 마지막 퍼즐" 같은 문구를 걸었습니다. 그 전부터 인근 파크리오 상가에 '디에이치 잠실 라운지'를 열어 조합원을 만나 왔습니다.</p>
  <p>초기에는 삼성물산, GS건설, 롯데건설도 관심을 보여 경쟁입찰 가능성이 거론됐습니다. 롯데건설은 입찰 조건을 살펴보는 중이라는 보도도 있었습니다. 하지만 관심과 입찰은 다릅니다. 현설에 참석하고도 입찰하지 않는 경우가 많고, 어느 건설사가 유력하다는 말은 관측일 뿐 입찰 결과가 아닙니다.</p>
  <p>조합원이 볼 대목은 경쟁이 성립하느냐입니다. 두 곳 이상이 입찰하면 조합은 공사비·이주비·사업 조건을 나란히 놓고 고를 수 있습니다. 한 곳만 들어오면 두 번 유찰을 거쳐 수의계약으로 가는데, 이때는 조건을 비교할 상대가 없습니다.</p>
  <p>조합원 지위 양도나 거래 제한을 묻는 분도 많은데, 이건 단지와 사업 단계마다 달라 일반론으로 답하기 어렵습니다. 매수를 생각한다면 조합과 송파구청, 정비사업 정보몽땅에서 먼저 확인하는 게 순서입니다.</p>

  <h3>11월 25일 유찰, 오금현대는 2차 입찰로</h3>
  <p>송파의 다른 축은 오금현대입니다. 11월 25일 시공사 입찰을 마감했는데 삼성물산 한 곳만 응찰해 유찰됐습니다. 조합은 2차 입찰을 거칠 예정이고, 업계는 삼성물산과의 수의계약을 예상합니다. 예정 공사비는 1조6,642억원, 3.3㎡당 962만원입니다.</p>
  <p>조합은 내년 상반기까지 시공사 선정을 마치고 6월 통합심의, 12월 사업시행계획인가 접수를 목표로 잡았습니다. 장미 총회(4월 24일 계획)와 시기가 겹칩니다. 송파에서 내년 상반기에 대형 시공사 선정 두 건이 몰려 있는 셈입니다.</p>
  <p>3.3㎡당 962만원은 비교의 기준이 됩니다. 장미 공고문에 예정가격이 나오면 3.3㎡당 단가를 이 숫자와 나란히 놓고 보면 됩니다. 장미는 한강변이고 층수가 높아 단가가 다르게 나올 수 있는데, 얼마나 차이 나는지는 공고문을 봐야 압니다.</p>

  <h3>송파 아파트값 −0.58%, 서울에서 가장 많이 내렸다</h3>
  <div class="chart" data-img="카드뉴스 5번 · 송파 −0.58%, 서울에서 가장 많이 내렸다">
    <h3>12월 첫째 주 아파트값 변동률 (%)</h3>
    <div class="bar"><label>송파</label>
      <div class="rail"><div class="fill" style="width:100%">−0.58</div></div></div>
    <div class="bar"><label>강남</label>
      <div class="rail"><div class="fill gray" style="width:65.5%">−0.38</div></div></div>
    <div class="bar"><label>서초</label>
      <div class="rail"><div class="fill gray" style="width:39.7%">−0.23</div></div></div>
    <div class="bar"><label>서울</label>
      <div class="rail"><div class="fill gray" style="width:8.6%"></div><span class="railval">−0.05</span></div></div>
    <p class="cap">한국부동산원 주간 아파트 가격동향 2026년 12월 7일 기준(12월 10일 발표, 파이낸셜뉴스·뉴스1 보도)입니다. 막대 길이는 낙폭 0.58%를 기준으로 맞췄습니다.</p>
  </div>
  <p>재건축 일정이 몰린 것과 별개로 송파 집값은 내려가고 있습니다. 한국부동산원 12월 첫째 주(7일 기준) 조사에서 송파구 아파트값은 0.58% 내려 서울 25개 구 가운데 낙폭이 가장 컸습니다. 강남구 −0.38%, 서초구 −0.23%이고 서울 전체는 −0.05%로 2주 연속 내렸습니다.</p>
  <p>바로 전 주(11월 30일 기준)에도 송파는 −0.57%였습니다. 두 주 연속 서울에서 가장 많이 빠진 셈입니다. 강남·서초는 8월 둘째 주부터 18주 연속 내림세라는 보도도 있습니다. 반면 노원·도봉 같은 외곽은 오름세를 이어 갔습니다. 다음 주간 통계(12월 14일 기준)는 17일 발표되니, 송파가 3주 연속 서울 최대 낙폭을 이어 갈지 그때 확인할 수 있습니다.</p>
  <p>0.58%를 금액으로 바꾸면, 20억원짜리 아파트라면 한 주에 약 1,160만원이 빠진 셈입니다. 지수 변동률이라 개별 단지 거래가와 같지는 않습니다. 재건축 기대가 커도 시장 전체 흐름은 따로 움직인다는 점은 기억해 둘 만합니다.</p>
  <p>이 하락이 시공사 선정에 어떤 영향을 줄지는 단정하기 어렵습니다. 다만 집값이 내리는 구간에서는 같은 분담금도 더 무겁게 느껴집니다. 입찰 조건을 꼼꼼히 비교할 이유가 하나 더 생긴 셈입니다.</p>

  <h3>잠실 장미 재건축, 지금 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 잠실 장미 재건축, 지금 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="jmr-06-check.png" src="../images/cards/report/jmr-06-check.png" alt="체크포인트 카드 · 1. 공고문 원문, 2. 현설 참석 건설사 수, 3. 계획은 확정 전" loading="lazy" width="1080" height="1080">
    <figcaption>잠실 장미 재건축 입찰에서 볼 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>공고문 원문</strong>. 현설 날짜·입찰 마감일·예정 공사비는 정비사업 정보몽땅 공고문에서 봅니다.</li>
    <li><strong>현설 참석 건설사 수</strong>. 두 곳 이상 입찰해야 경쟁이 성립합니다.</li>
    <li><strong>계획은 확정 전</strong>. 5,129가구와 4월 24일 총회는 심의·조합 결정에 따라 바뀔 수 있습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>잠실 장미 재건축</strong>은 12월 11일 시공사 입찰공고로 선정 절차에 들어갔습니다. 조합 계획대로라면 연내 현장설명회, 2027년 4월 24일 총회입니다. 3,522가구를 5,129가구로 다시 짓는 계획은 통합심의를 거치며 바뀔 수 있습니다. <span class="mark">송파에서는 오금현대 2차 입찰도 남아 있으니, 두 단지의 현설 참석사와 3.3㎡당 공사비를 나란히 놓고 보면 흐름이 보입니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 일정은 조합 계획에 대한 보도 기준이며 바뀔 수 있습니다. 계획 가구수·층수는 심의 전 수치입니다. 건설사 관심·유력 여부는 관측이며 입찰 결과가 아닙니다. 조합원 지위 양도·거래 제한은 조합·송파구청·정비사업 정보몽땅에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 한국경제 · 서울경제 · 파이낸셜뉴스 · 헤럴드경제 · 아시아경제 · 이데일리(2026-12-11) · 머니투데이방송(2026-10-08 · 11-25 · 12-07) · 한국부동산원 주간 아파트 가격동향(2026-12-10 발표)<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''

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
for v, h in ((3522, 47.2), (5129, 68.8), (6411, 86.0)):
    assert round(v / 6411 * 86, 1) == h
for v, h in ((3522, 54.9), (5129, 80.0)):
    assert round(v / 6411 * 100, 1) == h
for v, h in ((0.38, 65.5), (0.23, 39.7), (0.05, 8.6)):
    assert round(v / 0.58 * 100, 1) == h
assert 5129 - 3522 == 1607 and round(20e8 * 0.0058) == 11600000
KW = "잠실 장미 재건축"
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
