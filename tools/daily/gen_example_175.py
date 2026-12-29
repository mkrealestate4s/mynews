# -*- coding: utf-8 -*-
"""리포트 #175 (2026-12-30 수) 디에이치 반포124 청약 Q&A. #174를 복제해 교체한다.

메인 검색어: 디에이치 반포124
요일 종류: 수요일 제도 Q&A형 틀, 주제는 검색량 1위 청약 단지 (검색량 규칙이 요일 표보다 먼저).
핫이슈 훑기: 반포124 '로또 청약'(한국경제·파이낸셜뉴스·서울경제·뉴시스 12/24~28) → 오늘 씀.
정책 공지: 국토부 공실 공적임대 입주기준 완화(12/23)는 #170 에서 씀 → 새 것 없음.
검색량: 디에이치 반포124 209.8(+78%) · 신생아 특례대출 111.6 · 디딤돌대출 81 · GTX 63.9 · 전세대출 51.1 · 미리내집 44.4
  → 반포124 1위(2위의 1.9배). 새 사실: 12/24 모집공고 뒤 면적별 물량·추첨 280가구 보도(12/24~25), 특공 D-5.
  달력에는 반포124·미리내집 둘 다 1/3 D-1 로 겹쳐 있어, 반포124 를 오늘 Q&A 로 쓰고 1/3 은 미리내집으로 돌린다.

수치와 검산
  사건일과 오늘의 간격: 모집공고 12/24 → 6일. 특공 1/4 까지 5일.
  일반분양 1,801 = 특공 930 + 일반 871 · 59㎡ 279 · 84㎡ 1,358 (1358/279 = 4.87)
  추첨 280 (일반 871 의 32%) · 59㎡ 추첨 비율 약 2배, 추첨 실물량 84㎡ 약 2.5배(뉴시스)
  84㎡ 31억6,040만~34억7,710만 · 계약금 20% = 6억3,208만~6억9,542만 · 대출 2억 → 29억6,040만
  원베일리 84㎡ 66억9,000만 · 아크로리버파크 84㎡ 54억2,000만(한국경제)
  대시보드 세로 (1,358 → 86): 279 → 17.7 · 카드3 가로 (1,358 → 100): 279 → 20.5

단정하지 않은 것
  · 1주택자 추첨 참여 조건 · 전매·실거주 의무 · 경쟁률 · 커트라인(4인 만점 전망은 보도)
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-29-gtx-a-samsung.html"
SLUG, PRE = "2026-12-30-banpo124-qna", "bq30"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 175, "2026-12-30"
PREV_SLUG = "gtx-a-samsung"
BANNED = ["삼성역", "gx29", "철근", "무정차"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "디에이치 반포124 청약, 59㎡와 84㎡ 어디 넣을까"
DESC = ("디에이치 반포124는 1월 4일 특별공급, 5일 서울 1순위로 청약을 받습니다. "
        "일반분양 1,801가구 가운데 84㎡가 1,358가구, 59㎡가 279가구이고 일반공급 추첨 물량은 280가구입니다. 자격·돈·면적 선택을 질문 5개로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="1월 4일 특공, 5일 서울 1순위, 13일 발표. 84㎡ 1,358가구 · 59㎡ 279가구 · 추첨 280가구. 84㎡ 분양가 31억6,040만~34억7,710만원, 계약금 20%.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">디에이치 반포124 청약,<br>59㎡와 84㎡ 어디 넣을까</h1>
  <p class="sub"><strong>1월 4일 특공, 5일 서울 1순위</strong>입니다. <span class="mark">물량은 84㎡가 다섯 배, 추첨 비율은 59㎡가 높습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 특별공급</div><div class="kw">1월 4일</div>
      <p>1순위 서울 <strong>5일</strong>, 기타 6일.</p></div>
    <div class="kcard"><div class="hot">일반분양</div><div class="kw">1,801가구</div>
      <p>특공 <strong>930</strong> · 일반 871.</p></div>
    <div class="kcard"><div class="hot">추첨 물량</div><div class="kw">280가구</div>
      <p>일반공급의 <strong>약 3분의 1</strong>.</p></div>
    <div class="kcard"><div class="hot">당첨 발표</div><div class="kw">1월 13일</div>
      <p>재당첨 제한 <strong>10년</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>디에이치 반포124 일반분양 면적별 가구 수</h3>
    <span class="badge">2026년 12월 입주자모집공고 보도 기준</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:17.7%">279</div><div class="barv" style="--h:17.7%"></div></div>
      <div class="col"><div class="v" style="--h:86%">1,358</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>59㎡</span><span>84㎡</span></div>
    <p class="cap">파이낸셜뉴스(2026년 12월 24~25일) 보도 기준입니다. 일반분양 1,801가구에서 두 면적 외 나머지는 다른 타입입니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 디에이치 반포124 청약, 59㎡와 84㎡ 어디 넣을까"),
    ("02-when", "디에이치 반포124 청약 일정"),
    ("03-size", "물량은 84㎡가 다섯 배"),
    ("04-draw", "가점이 낮으면 추첨 280가구"),
    ("05-cash", "계약금만 6억원대"),
    ("06-check", "디에이치 반포124 청약 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="디에이치 반포124,반포124 청약,디에이치 반포124 분양가,반포 로또 청약,청약 추첨제,청약 가점,반포 재건축,서초 청약,래미안 원베일리,1월 청약 일정">
  <h2>디에이치 반포124 청약, 59㎡와 84㎡ 어디 넣을까</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 디에이치 반포124 청약, 59㎡와 84㎡ 어디 넣을까"></span>

  <p><strong>3줄 요약</strong><br>디에이치 반포124는 1월 4일 특별공급, 5일 서울 1순위, 6일 기타지역 1순위로 청약을 받고 13일 당첨자를 발표합니다.<br>일반분양 1,801가구 중 84㎡가 1,358가구로 59㎡(279가구)의 다섯 배 가까이 되고, 일반공급 추첨 물량은 280가구입니다.<br>84㎡ 분양가는 31억6,040만~34억7,710만원이고 계약금이 20%라, 가점과 함께 현금 계획부터 세워야 넣을 수 있습니다.</p>

  <p>디에이치 반포124 청약이 닷새 앞으로 다가왔습니다. 입주자모집공고가 나온 뒤 가장 많이 나오는 질문은 결국 두 가지입니다. 어느 면적에 넣어야 당첨 가능성이 조금이라도 높은지, 그리고 돈이 얼마나 있어야 하는지입니다. 이 단지는 전체 5,007가구 가운데 1,801가구를 일반분양하는데, 강남권에서 이 정도 규모가 한 번에 나오는 일은 드뭅니다. <span class="mark">면적별 물량과 추첨 비율이 반대 방향이라 고민이 커지는 구조입니다.</span> 검색창에 많이 들어오는 질문 다섯 개로 나눠 정리했습니다.</p>

  <h3>디에이치 반포124 청약 일정은 언제예요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 디에이치 반포124 청약 일정">
    <h3>디에이치 반포124 청약 일정</h3>
    <h4>2027년 1월 4일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">특공</span>
      <span class="desc">특별공급 930가구 접수.</span></div>
    <h4>1월 5일 · 6일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1순위</span>
      <span class="desc">5일 서울 해당지역, 6일 기타지역.</span></div>
    <h4>1월 7일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2순위</span>
      <span class="desc">1순위에서 남은 물량이 있을 때.</span></div>
    <h4>1월 13일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">발표</span>
      <span class="desc">당첨자 발표, 재당첨 제한 10년.</span></div>
    <p class="cap">파이낸셜뉴스·한국경제·머니투데이방송(2026년 12월 24일) 보도 기준입니다. 정확한 시간과 접수 방법은 청약홈 입주자모집공고문으로 확인하십시오.</p>
  </div>
  <p>첫 접수는 1월 4일 특별공급입니다. 특별공급은 930가구로, 신혼부부·생애최초·다자녀 같은 유형별 자격이 따로 있습니다. 하루 뒤인 5일은 서울 거주자 1순위, 6일은 경기·인천 거주자 1순위, 7일은 2순위 순서로 이어집니다. 당첨자는 13일에 한꺼번에 발표합니다.</p>
  <p>1순위 자격은 입주자모집공고일 현재 서울이나 수도권에 사는 사람에게 있고, 서울에 2년 이상 계속 산 사람이 먼저입니다. 서울 해당지역 신청자가 몰리면 6일 기타지역 접수분까지 차례가 오기 어렵다는 점은 미리 알고 넣는 게 좋습니다. 경기·인천에 사는 사람은 접수일이 하루 늦고, 실제로는 서울 신청자가 다 채우고 남는 물량을 두고 경쟁하는 셈입니다.</p>
  <p>자주 헷갈리는 점 하나. 특별공급과 일반공급은 둘 다 넣을 수 있지만, 같은 세대에서 한 명만 당첨돼야 하고 둘 다 당첨되면 문제가 됩니다. 세대 안에서 누가 어디에 넣을지 미리 나눠 두는 게 안전합니다. 본인 자격이 애매하면 청약홈의 청약자격 확인 메뉴부터 들어가 보는 게 순서입니다.</p>
  <p>이 단지가 왜 이렇게 주목받는지도 짚어 둘 만합니다. 반포 재건축 단지로 일반분양 물량이 1,801가구에 이르는데, 강남에서 39년 만에 가장 큰 일반분양이라는 보도가 나왔습니다. 강남권 새 아파트를 청약으로 받을 수 있는 기회가 한 번에 이만큼 나오는 일이 드물어서, 서울 무주택자 상당수가 한 번은 넣어 볼 단지로 꼽힙니다.</p>

  <h3>디에이치 반포124 59㎡와 84㎡, 어디가 유리해요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 물량은 84㎡가 다섯 배">
    <h3>일반분양 면적별 가구 수</h3>
    <div class="bar"><label>84㎡</label>
      <div class="rail"><div class="fill" style="width:100%">1,358가구</div></div></div>
    <div class="bar"><label>59㎡</label>
      <div class="rail"><div class="fill gray" style="width:20.5%"></div><span class="railval" style="left:20.5%">279가구</span></div></div>
    <p class="cap">파이낸셜뉴스(2026년 12월 25일) 보도 기준입니다. 막대 길이는 84㎡를 100으로 맞췄습니다.</p>
  </div>
  <p>물량은 84㎡, 추첨 비율은 59㎡가 앞섭니다. 일반분양 1,801가구 가운데 84㎡가 1,358가구, 59㎡는 279가구입니다. 84㎡가 4.9배 많습니다. 반대로 추첨으로 뽑는 비율은 59㎡가 84㎡의 두 배 정도로 높게 잡혀 있습니다. 다만 비율이 높아도 원래 물량이 적어서, 실제 추첨 가구 수는 84㎡가 59㎡의 약 2.5배라는 분석이 나왔습니다.</p>
  <p>그래서 보도들은 이렇게 갈립니다. 가격 부담이 덜한 59㎡로 사람이 몰리면 59㎡ 경쟁률이 오히려 더 높아질 수 있고, 84㎡는 가점이 높은 사람들이 대거 몰릴 거라는 전망입니다. 어느 쪽이 쉽다고 단정할 근거는 아직 없습니다. 경쟁률은 5일 접수가 끝나야 나옵니다.</p>
  <p>판단 기준을 하나 들면 이렇습니다. 가점이 높은 무주택자라면 물량이 많은 84㎡의 가점제 몫을 노리는 게 계산상 자연스럽고, 가점이 낮다면 59㎡와 84㎡의 추첨 몫 중 내 자금으로 감당되는 쪽을 고르는 게 현실적입니다. 결국 면적 선택은 당첨 확률보다 감당할 수 있는 분양가에서 먼저 갈립니다.</p>

  <h3>가점이 낮아도 당첨될 수 있나요?</h3>
  <span class="imgslot" hidden data-img="카드뉴스 4번 · 가점이 낮으면 추첨 280가구"></span>
  <p>추첨 280가구가 그 몫입니다. 일반공급 871가구의 약 3분의 1인 280가구를 가점이 아닌 추첨으로 뽑는다는 보도가 나왔습니다. 가점이 낮은 무주택자도 이 물량을 노리고 신청할 것으로 보입니다.</p>
  <p>가점제 쪽은 문이 좁습니다. 당첨 커트라인이 4인 가구 만점 수준에서 형성될 거라는 전망이 나왔는데, 청약 가점은 무주택 기간과 통장 가입 기간, 부양가족 수를 더해 4인 가구면 최고 69점입니다. 무주택 15년, 통장 15년을 채워야 받을 수 있는 점수라 대부분의 신청자에게는 가점제 당첨이 쉽지 않다는 뜻입니다.</p>
  <p>69점이 어떻게 나오는지 풀어 보면 이렇습니다. 무주택 기간 15년 이상이 32점, 본인을 빼고 부양가족 3명이 20점, 청약통장 가입 15년 이상이 17점입니다. 셋 중 하나라도 모자라면 만점이 안 됩니다. 예를 들어 무주택 10년(22점)에 통장 10년(12점)인 4인 가구라면 54점이라, 이번 단지에서는 가점제보다 추첨 몫을 보는 게 현실적입니다.</p>
  <p>추첨이라고 누구나 같은 조건은 아닙니다. 서울 2년 이상 거주자가 먼저이고, 무주택자에게 추첨 물량을 먼저 배정하는 규칙도 단지와 면적에 따라 다르게 적용됩니다. 1주택자가 어떤 조건으로 추첨에 참여할 수 있는지는 이번 보도들에서 확인되지 않았습니다. 이 부분은 공고문 원문의 추첨제 공급 기준을 직접 보고 판단해야 합니다.</p>

  <h3>디에이치 반포124 분양가, 현금은 얼마 필요해요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 계약금만 6억원대">
    <h3>84㎡ 기준 필요한 돈</h3>
    <h4>분양가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">31.6억~34.8억</span>
      <span class="desc">층·타입별 범위.</span></div>
    <h4>계약금 20%</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">6.3억~7.0억</span>
      <span class="desc">당첨 직후 계약 때.</span></div>
    <h4>주택담보대출 한도</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2억</span>
      <span class="desc">25억 초과 주택, 수도권·규제지역.</span></div>
    <p class="cap">분양가는 한국경제(2026년 12월 24일) 보도, 대출 한도는 국토교통부 10·15 대책(2025년) 기준입니다. 계약금은 분양가에 20%를 곱해 반올림했습니다.</p>
  </div>
  <p>계약금만 6억원이 넘습니다. 84㎡ 분양가는 31억6,040만~34억7,710만원이고 계약금은 분양가의 20%입니다. 가장 낮은 금액으로 계산해도 6억3,208만원, 가장 높은 금액이면 6억9,542만원을 계약할 때 내야 합니다.</p>
  <p>잔금 시점도 빠릅니다. 이 단지는 후분양이라 내년 말 준공 전까지 잔금을 치러야 합니다. 일반 선분양처럼 2~3년에 걸쳐 중도금을 나눠 내는 구조가 아닙니다. 시가 25억원을 넘는 주택의 주택담보대출 한도는 2억원이라, 대출이 그대로 나온다고 가정해도 84㎡ 최저가 기준 29억6,040만원을 자기 돈으로 마련해야 합니다. 대출을 거의 받을 수 없어 수십억원의 현금이 필요하다는 보도가 나오는 이유입니다.</p>
  <p>비교 숫자도 하나 보겠습니다. 바로 옆 래미안 원베일리 84㎡는 최근 66억9,000만원, 아크로리버파크 84㎡는 54억2,000만원에 거래됐다는 보도가 있습니다. 반포124 분양가와 20억원 넘게 차이가 나서 로또 청약이라는 말이 붙었지만, 이 차이는 지금 시세 기준의 단순 비교이고 입주 때 가격은 아무도 모릅니다.</p>

  <h3>당첨되면 어떤 제한이 생겨요?</h3>
  <p>재당첨 제한이 10년입니다. 당첨자와 같은 세대원은 당첨일부터 10년 동안 다른 분양에 다시 당첨될 수 없습니다. 계약을 포기해도 당첨 사실은 남기 때문에, 자금 계획 없이 일단 넣고 보는 방식은 손해가 큽니다. 넣기 전에 계약금 6억원대와 잔금까지 마련할 수 있는지부터 따져 보는 게 맞습니다.</p>
  <p>전매 제한과 실거주 의무 같은 나머지 조건은 공고문에 단지별로 정해져 있습니다. 보도마다 표현이 달라 이 글에서는 단정하지 않았습니다. 청약홈에서 입주자모집공고문 전문을 내려받아 전매·거주 항목을 직접 확인하십시오.</p>

  <h3>디에이치 반포124 청약 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 디에이치 반포124 청약 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="bq30-06-check.png" src="../images/cards/report/bq30-06-check.png" alt="체크포인트 카드 · 1. 내 순위와 거주 기간, 2. 넣을 면적과 내 가점, 3. 계약금과 잔금 마련" loading="lazy" width="1080" height="1080">
    <figcaption>디에이치 반포124 청약 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>내 순위와 거주 기간</strong>. 서울 2년 이상이면 5일, 경기·인천이면 6일 접수입니다. 청약홈 순위 확인으로 봅니다.</li>
    <li><strong>넣을 면적과 내 가점</strong>. 가점이 낮으면 추첨 280가구가 몫입니다. 세대 안 중복 신청도 미리 나눕니다.</li>
    <li><strong>계약금과 잔금 마련</strong>. 84㎡ 계약금 6억원대, 후분양이라 내년 말 전 잔금입니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>디에이치 반포124</strong> 청약은 1월 4일 특공, 5일 서울 1순위로 시작해 13일 발표합니다. 물량은 84㎡ 1,358가구가 59㎡ 279가구보다 훨씬 많고, 가점이 낮은 사람에게는 추첨 280가구가 기회입니다. <span class="mark">면적은 당첨 확률보다 계약금 6억원대와 잔금을 감당할 수 있는지로 먼저 고르는 게 맞습니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 일정·분양가·추첨 물량은 보도 기준이며 청약홈 입주자모집공고문으로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 파이낸셜뉴스(2026-12-24·25) · 한국경제(2026-12-24) · 머니투데이방송(2026-12-24) · 뉴시스 추첨제 물량 보도(2026-12-24) · SBS Biz(2026-12) · 한국경제 강남 일반분양 보도(2026-12-13) · 국토교통부 주택시장 안정화 대책(2025-10-15)<br>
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
assert round(279/1358*86,1)==17.7 and round(279/1358*100,1)==20.5 and 316040*0.2==63208 and 347710*0.2==69542 and 316040-20000==296040 and 930+871==1801
KW = "디에이치 반포124"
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
