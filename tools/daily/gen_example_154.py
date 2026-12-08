# -*- coding: utf-8 -*-
"""리포트 #154 (2026-12-09 수 데일리) 토지거래허가구역 연장, 12월 31일 만료 D-22. #153 을 복제해 교체한다.

메인 검색어: 토지거래허가구역 연장
틀: Q&A형 (수요일 대출·세금·제도). 소제목 5개를 검색창 질문으로.
핫이슈 훑기: 토허 연장 가닥(한국경제 12/7 · 헤럴드경제 · 파이낸셜뉴스 등) → 오늘 씀. 반포124 특공은 12/27 D-1 로 달력에 있음.
중복 확인: #125(11/14) 토허 신청 집계 → 25일 전. 이번 글은 만료·연장 결정·실거주 유예, 신청 통계는 배경.

수치와 검산
  사건일과 오늘의 간격: 한국경제 '정부, 토지거래허가제 연장 가닥' 12/7 → 2일. 리드는 만료일 12/31 → D-22.
  지정: 2025-10-15 대책 · 10/20 시행 · 서울 25개 구 + 경기 12곳(과천·광명·의왕·하남·성남 분당·수정·중원·수원 영통·장안·팔달·안양 동안·용인 수지)
    · 아파트와 같은 단지 연립·다세대 · 기간 2026-12-31
  국감 10/7 장관 "시장 상황 보며 검토"
  실거주 유예: 신청 기한 2026-12-31 → 2027-12-31 · 10/1 시행 · 갱신계약 1회 최대 2년까지 인정 (9/17 국토부 발표 보도)
  서울시 11/13: 10월 신청 3,947 · 9월 3,649 · 8월 2,939 · 7월 4,681 · 4월 8,886 · 누적 63,447
  부동산원 11/30 기준(12/3 발표): 서울 −0.01 · 송파 −0.57 · 강남 −0.35 · 서초 −0.28 · 노원 +0.21 · 성북 +0.20
  대시보드 세로 (8,886 → 86): 4,681 45.3 · 2,939 28.4 · 3,649 35.3 · 3,947 38.2
  카드4 (0.57 → 100): 0.35 61.4 · 0.28 49.1 · 0.01 1.8

단정하지 않은 것
  · 연장 여부: '가닥' 보도일 뿐 공식 발표 전 → "아직 확정 아님"
  · 연장 범위(전역 유지 vs 일부 조정): 관측도 쓰지 않는다
  · 실거주 유예 대상 세부(무주택 여부 등): 구청 확인으로
  · 이행강제금 등 제재 수치는 쓰지 않는다
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-08-mokdong8-daewoo.html"
SLUG, PRE = "2026-12-09-toheo-extension", "thz"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 154, "2026-12-09"
PREV_SLUG = "mokdong8-daewoo"
BANNED = ["목동8", "mk81208", "대우건설"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "토지거래허가구역 연장, 12월 31일 만료 D-22"
DESC = ("토지거래허가구역 연장 여부가 이달 안에 결정됩니다. 서울 25개 구와 경기 12곳 지정이 12월 31일에 끝나고, 정부는 연장 쪽으로 가닥을 잡았다는 보도가 나왔습니다. "
        "만료 뒤 달라지는 것과 실거주 유예를 질문 다섯 개로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="서울 25개 구 + 경기 12곳, 12월 31일 만료. 연장은 아직 공식 발표 전. 실거주 유예 신청은 2027년 말까지.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">토지거래허가구역 연장,<br>12월 31일 만료 D-22</h1>
  <p class="sub"><strong>토지거래허가구역 연장</strong> 여부가 이달 안에 정해집니다. 서울 25개 구와 경기 12곳 지정이 12월 31일에 끝납니다. <span class="mark">정부가 연장 쪽으로 가닥을 잡았다는 보도가 나왔지만, 공식 발표는 아직입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 만료일</div><div class="kw">12월 31일</div>
      <p>오늘 기준 <strong>D-22</strong>, 연장은 발표 전.</p></div>
    <div class="kcard"><div class="hot">묶인 곳</div><div class="kw">25 + 12</div>
      <p>서울 <strong>25개 구 전역</strong>과 경기 12곳.</p></div>
    <div class="kcard"><div class="hot">10월 허가 신청</div><div class="kw">3,947건</div>
      <p>서울 아파트, <strong>두 달째 증가</strong>.</p></div>
    <div class="kcard"><div class="hot">실거주 유예 신청</div><div class="kw">2027년 말</div>
      <p>올해 말에서 <strong>1년 늘었다</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>서울 아파트 토지거래허가 신규 신청 (건)</h3>
    <span class="badge">8월 바닥 뒤 두 달째 증가</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">8,886</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:45.3%">4,681</div><div class="barv" style="--h:45.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:28.4%">2,939</div><div class="barv" style="--h:28.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:35.3%">3,649</div><div class="barv" style="--h:35.3%"></div></div>
      <div class="col"><div class="v gtx" style="--h:38.2%">3,947</div><div class="barv" style="--h:38.2%"></div></div>
    </div>
    <div class="collbl"><span>4월</span><span>7월</span><span>8월</span><span>9월</span><span>10월</span></div>
    <p class="cap">서울시 발표(2026년 11월 13일, 7월은 8월 발표) 기준입니다. 5·6월은 빠져 있어 칸 사이 간격이 같지 않습니다. 막대 길이는 최댓값 8,886건을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 토지거래허가구역 연장, 12월 31일 만료 D-22"),
    ("02-where", "서울 25개 구와 경기 12곳이 묶여 있다"),
    ("03-rule", "허가구역에서 집 살 때 달라지는 3가지"),
    ("04-price", "강남3구는 내리기 시작했다"),
    ("05-grace", "실거주 유예 신청, 2027년 말까지"),
    ("06-check", "토지거래허가구역 연장 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="토지거래허가구역 연장,토지거래허가구역,토허제,토허구역 만료,서울 토지거래허가,실거주 의무,실거주 유예,갭투자,10·15 대책,경기 토지거래허가">
  <h2>토지거래허가구역 연장, 12월 31일 만료 D-22</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 토지거래허가구역 연장, 12월 31일 만료 D-22"></span>

  <p><strong>3줄 요약</strong><br>토지거래허가구역 연장 여부가 이달 안에 정해지고, 서울 25개 구와 경기 12곳 지정은 12월 31일에 끝납니다.<br>정부가 연장 쪽으로 가닥을 잡았다는 보도가 7일 나왔지만, 국토교통부의 공식 발표는 아직 없습니다.<br>허가구역 안에서 집을 사면 2년 동안 직접 살아야 하니, 연말 전후로 계약을 앞둔 사람은 발표를 보고 날짜를 잡는 게 안전합니다.</p>

  <p>토지거래허가구역 연장이 이번 달 부동산 시장에서 가장 큰 결정입니다. 작년 10월 15일 대책으로 서울 전역과 경기 12곳이 허가구역으로 묶였고, 그 기간이 올해 12월 31일에 끝납니다. 오늘로 22일 남았습니다. 한국경제는 7일 정부가 연장으로 가닥을 잡았다고 보도했습니다. <span class="mark">다만 아직 공식 발표 전이라 확정된 것은 없습니다.</span> 집을 사려는 사람, 팔려는 사람, 이미 허가를 받고 산 사람 모두 자기 일과 연결되는 부분이 다릅니다. 자주 나오는 질문 다섯 개로 나눠 정리했습니다.</p>

  <h3>토지거래허가구역 연장, 언제 결정되나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 서울 25개 구와 경기 12곳이 묶여 있다">
    <h3>지금 토지거래허가구역으로 묶인 곳</h3>
    <h4>서울</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">25개 구</span>
      <span class="desc">서울 전역 아파트와 같은 단지 안 연립·다세대.</span></div>
    <h4>경기</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12곳</span>
      <span class="desc">과천·광명·의왕·하남, 성남 분당·수정·중원, 수원 영통·장안·팔달, 안양 동안, 용인 수지.</span></div>
    <h4>지정 기간</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 31일</span>
      <span class="desc">2025년 10월 20일부터. 연장 여부는 발표 전.</span></div>
    <p class="cap">국토교통부 10·15 대책(2025년 10월 15일) 보도 기준입니다. 서울시가 따로 지정한 구역과 올해 추가 지정된 곳은 기간이 다를 수 있습니다.</p>
  </div>
  <p>결정은 이달 안에 나옵니다. 지정 기간이 12월 31일에 끝나니, 연장하려면 그 전에 다시 지정 공고를 내야 하기 때문입니다. 10월 7일 국정감사에서 국토교통부 장관은 연장 여부를 시장 상황을 보며 검토하겠다고만 했습니다. 그 뒤 두 달 동안 같은 말이 반복됐고, 이번 주 들어 연장 쪽으로 무게가 실렸다는 보도가 나왔습니다.</p>
  <p>왜 중요한가 하면, 범위가 그대로 이어지느냐 줄어드느냐에 따라 같은 서울 안에서도 허가가 필요한 동네와 아닌 동네가 갈릴 수 있기 때문입니다. 작년에는 대책 발표 닷새 뒤인 10월 20일부터 바로 효력이 생겼습니다. 이번에도 공고가 나오면 1월 1일부터 끊김 없이 이어지는지, 일부 지역이 빠지는지를 먼저 봐야 합니다.</p>
  <p>대상은 넓습니다. 서울은 25개 구 전부, 경기는 과천·광명·의왕·하남과 성남 분당·수정·중원, 수원 영통·장안·팔달, 안양 동안, 용인 수지까지 12곳입니다. 아파트가 기준이고, 같은 단지 안에 있는 연립·다세대도 들어갑니다. 단독주택이나 단지 밖 빌라는 이번 지정의 대상이 아닙니다.</p>
  <p>헷갈리기 쉬운 점이 하나 있습니다. 강남·서초·송파·용산처럼 서울시가 이보다 먼저 따로 지정한 구역이 있고, 정부가 올해 추가로 묶은 곳도 있습니다. 이런 곳은 만료일이 12월 31일과 다를 수 있습니다. 우리 동네가 어느 지정에 걸려 있는지는 토지이음(eum.go.kr)에서 주소를 넣어 보면 나옵니다.</p>

  <h3>토지거래허가구역에서 집 사면 뭐가 다른가요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 허가구역에서 집 살 때 달라지는 3가지">
    <h3>토지거래허가구역에서 아파트를 살 때</h3>
    <h4>계약 전에</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">허가</span>
      <span class="desc">구청 허가를 먼저 받아야 계약이 효력을 갖는다.</span></div>
    <h4>산 다음에</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2년</span>
      <span class="desc">산 사람이 직접 들어가 살아야 한다.</span></div>
    <h4>그래서</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">세 낀 매수</span>
      <span class="desc">전세를 끼고 사는 방식은 원칙적으로 막힌다.</span></div>
    <p class="cap">부동산 거래신고 등에 관한 법률과 10·15 대책 보도 기준입니다. 입주 기한과 예외는 구청 토지거래허가 담당에서 확인하십시오.</p>
  </div>
  <p>가장 큰 차이는 순서입니다. 보통은 계약하고 잔금을 치르면 끝이지만, 허가구역에서는 구청 허가를 먼저 받아야 계약이 효력을 갖습니다. 허가를 받으려면 직접 살겠다는 이용 계획과 돈을 어떻게 마련하는지 적어 내야 합니다.</p>
  <p>허가를 받고 산 다음에는 2년 동안 직접 살아야 합니다. 그래서 세입자 보증금을 끼고 사는 이른바 갭투자는 원칙적으로 막힙니다. 집값 10억원 아파트에 전세 6억원이 끼어 있다면, 예전에는 4억원만 있으면 살 수 있었습니다. 허가구역에서는 세입자를 내보내고 들어가야 하니 보증금 6억원을 돌려줄 돈까지 마련해야 합니다.</p>
  <p>자주 헷갈리는 점은 계약금입니다. 허가가 나기 전에 계약금부터 보내는 경우가 있는데, 허가가 안 나면 계약이 효력을 갖지 못합니다. 그래서 허가구역 계약서에는 허가가 나지 않으면 계약을 없던 일로 한다는 특약을 넣는 경우가 많습니다. 계약서 문구를 중개사와 한 번 더 확인해 두는 게 좋습니다.</p>
  <p>누가 가장 영향을 받는지 보면, 당장 들어가 살 수 없는 1주택 갈아타기 수요입니다. 지금 집을 팔고 새 집으로 옮기려는데 새 집에 세입자가 있으면 날짜를 맞추기가 어렵습니다. 이런 경우를 위해 실거주 의무를 잠시 미뤄 주는 유예가 있는데, 이 내용은 아래 네 번째 질문에서 따로 정리했습니다.</p>

  <h3>왜 연장 쪽으로 가나요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 강남3구는 내리기 시작했다">
    <h3>서울 아파트값 주간 하락폭 (11월 30일 기준, %)</h3>
    <div class="bar"><label>송파</label>
      <div class="rail"><div class="fill" style="width:100%">−0.57</div></div></div>
    <div class="bar"><label>강남</label>
      <div class="rail"><div class="fill gray" style="width:61.4%">−0.35</div></div></div>
    <div class="bar"><label>서초</label>
      <div class="rail"><div class="fill gray" style="width:49.1%">−0.28</div></div></div>
    <div class="bar"><label>서울 전체</label>
      <div class="rail"><div class="fill gray" style="width:1.8%"></div><span class="railval">−0.01</span></div></div>
    <p class="cap">한국부동산원 주간 아파트 가격 동향(12월 3일 발표) 보도 기준입니다. 같은 주 노원 +0.21%, 성북 +0.20%는 올랐습니다. 막대 길이는 최댓값 0.57%를 기준으로 맞췄습니다.</p>
  </div>
  <p>숫자가 엇갈리기 때문입니다. 11월 30일 기준 서울 아파트값은 0.01% 내려 95주 만에 하락으로 돌아섰고, 송파(−0.57%)·강남(−0.35%)·서초(−0.28%)는 내림폭이 큽니다. 이것만 보면 규제를 풀 근거처럼 보입니다.</p>
  <p>그런데 같은 주에 노원(+0.21%)과 성북(+0.20%)은 올랐습니다. 허가 신청도 8월 2,939건을 바닥으로 9월 3,649건, 10월 3,947건으로 두 달째 늘었습니다. 지정 뒤 누적 신청은 63,447건입니다. 지금 풀면 눌려 있던 매수가 한꺼번에 나올 수 있다는 걱정이 연장 쪽에 힘을 싣는 이유로 거론됩니다. 다만 이 부분은 보도에 나온 해석이고, 정부가 어떤 지표를 기준으로 판단하는지는 발표가 나와야 알 수 있습니다.</p>
  <p>비교하자면 4월 신청은 8,886건이었습니다. 10월은 그 44% 수준이라, 거래가 살아났다고 보기에는 아직 이릅니다. 서울시도 11월 발표에서 회복세로 판단하기에는 이르다고 봤습니다.</p>
  <p>지역별로 보면 흐름이 더 갈립니다. 서울 전체 신청 가운데 강남3구·용산이 차지한 비중은 8월 11.9%, 9월 14.5%, 10월 16.2%로 석 달째 커졌습니다. 값이 내리기 시작한 곳에서 오히려 신청이 늘어난 셈이라, 어느 한 숫자만 보고 연장 여부를 점치기는 어렵습니다.</p>

  <h3>토지거래허가구역 실거주 유예는 뭐가 바뀌었나요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 실거주 유예 신청, 2027년 말까지">
    <h3>토지거래허가구역 실거주 의무 유예</h3>
    <h4>신청 기한</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">2027년 말</span>
      <span class="desc">올해 12월 31일까지였던 기한을 1년 늘렸다.</span></div>
    <h4>인정 범위</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">갱신 1회</span>
      <span class="desc">세입자 갱신계약도 1회, 최대 2년까지 인정.</span></div>
    <h4>시행</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">10월 1일</span>
      <span class="desc">국토부 9월 17일 발표, 시행령 개정.</span></div>
    <p class="cap">국토교통부 발표(2026년 9월 17일) 보도 기준입니다. 유예 대상과 서류는 해당 구청에서 확인하십시오.</p>
  </div>
  <p>실거주 유예는 구역 연장과 별개로 이미 바뀌었습니다. 세입자가 있는 집을 사면 바로 들어갈 수 없으니, 그 임대차가 끝날 때까지 실거주 의무를 미뤄 주는 제도입니다. 신청 기한이 원래 올해 12월 31일이었는데 2027년 12월 31일로 1년 늘었고, 10월 1일부터 시행됐습니다.</p>
  <p>인정 범위도 넓어졌습니다. 세입자가 계약갱신청구권을 써서 갱신계약을 한 경우도 1회, 최대 2년까지 유예를 인정합니다. 예전에는 남은 계약 기간만 봐서, 세입자가 갱신을 요구하면 산 사람이 곤란해지는 경우가 많았습니다.</p>
  <p>자주 헷갈리는 점은 9월에 나온 연장 발표를 구역 연장으로 읽는 것입니다. 9월에 늘어난 것은 실거주 유예 신청 기한이고, 구역 지정 자체를 늘릴지는 이번 달 발표에서 정해집니다. 유예를 받을 수 있는지는 사람마다 달라 계약 전에 구청 허가 담당에 먼저 물어보는 게 확실합니다.</p>

  <h3>연장 안 되면 바로 갭투자가 되나요?</h3>
  <p>그렇게 단정하기는 어렵습니다. 허가구역이 풀리면 허가 절차와 2년 실거주 의무는 사라집니다. 하지만 10·15 대책 때 함께 나온 규제지역 지정과 대출 규제는 토지거래허가와 다른 제도라 같이 풀린다는 보장이 없습니다. 전세를 끼고 사는 것이 다시 가능해져도, 대출 한도와 세금 조건은 따로 확인해야 합니다.</p>
  <p>파는 사람 쪽에서도 차이가 있습니다. 허가구역에서는 사는 사람이 직접 들어가 살아야 하니, 세입자가 있는 집은 살 수 있는 사람이 줄어듭니다. 세입자 계약이 남은 집을 내놓았다면 매수자가 실거주 유예를 받을 수 있는지에 따라 거래가 되느냐가 갈립니다. 연장되면 이 사정은 내년에도 그대로 이어집니다.</p>
  <p>다음에 무엇이 열리는지 날짜로 보면, 10일 부동산원 주간 동향이 하나 더 나오고 이달 안에 연장 여부 발표가 나옵니다. 발표 전에 계약을 서두를 이유도, 발표를 넘겨 무작정 기다릴 이유도 없습니다. 연말 전후로 잔금이 걸린 사람이라면 허가 신청 날짜가 1월로 넘어가는지부터 중개사와 함께 따져 보면 됩니다.</p>

  <h3>토지거래허가구역 연장 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 토지거래허가구역 연장 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="thz-06-check.png" src="../images/cards/report/thz-06-check.png" alt="체크포인트 카드 · 1. 우리 동네 지정과 만료일, 2. 계약일과 허가 신청일, 3. 실거주 유예 대상인지" loading="lazy" width="1080" height="1080">
    <figcaption>토지거래허가구역 연장 발표 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>우리 동네 지정과 만료일</strong>. 토지이음(eum.go.kr)에서 주소로 어느 지정인지, 언제 끝나는지 봅니다.</li>
    <li><strong>계약일과 허가 신청일</strong>. 연말 전후 계약이면 발표 뒤 허가가 필요한지 다시 확인합니다.</li>
    <li><strong>실거주 유예 대상인지</strong>. 세입자 있는 집이면 유예 신청이 되는지 구청에 먼저 묻습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>토지거래허가구역 연장</strong> 여부는 이달 안에 정해집니다. 서울 25개 구와 경기 12곳 지정이 12월 31일에 끝나고, 정부가 연장 쪽으로 가닥을 잡았다는 보도가 나왔습니다. <span class="mark">공식 발표 전이라 확정은 아닙니다.</span> 실거주 유예 신청 기한은 이미 2027년 말로 늘었으니, 허가구역에서 집을 살 계획이라면 발표 날짜와 내 계약 날짜를 나란히 놓고 보면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 연장 여부는 보도 기준이며 국토교통부 공식 발표 전입니다. 지정 범위·기간은 10·15 대책 보도 기준이고, 서울시 별도 지정 구역은 기간이 다를 수 있습니다. 개인별 허가 요건과 실거주 유예 대상은 해당 구청 토지거래허가 담당에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 한국경제 토지거래허가제 연장 보도(2026-12-07) · 헤럴드경제·파이낸셜뉴스 토허구역 연장 검토 보도 · 국토교통부 10·15 대책(2025-10-15) · 국토교통부 실거주 유예 연장 발표(2026-09-17, 서울경제·파이낸셜뉴스 보도) · 서울시 토지거래허가 신청 동향(2026-11-13) · 한국부동산원 주간 아파트 가격 동향(2026-12-03)<br>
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
for v, h in ((4681, 45.3), (2939, 28.4), (3649, 35.3), (3947, 38.2)):
    assert round(v / 8886 * 86, 1) == h
for v, h in ((0.35, 61.4), (0.28, 49.1), (0.01, 1.8)):
    assert round(v / 0.57 * 100, 1) == h
assert round(3947 / 8886 * 100) == 44
KW = "토지거래허가구역 연장"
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
