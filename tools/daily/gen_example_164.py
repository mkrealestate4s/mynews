# -*- coding: utf-8 -*-
"""리포트 #164 (2026-12-19 토) 토지거래허가구역 6개월 연장 확정. #163 포스트에 얹었다.

메인 검색어: 토지거래허가구역 연장
글 종류: 토요일 구 단위 일정형 대신 제도 발표(일정형 틀). 정부 발표 다음 날이라 시의성이 우선.
핫이슈 훑기: 토허구역 6개월 연장·규제지역 유지(이투데이·MTN·데일리안·아시아경제·경인방송·이데일리 12/18) → 오늘 씀.
정책 공지: 국토교통부 주거정책심의위원회·중앙도시계획위원회 의결(12/17), 발표(12/18) → 오늘 씀.

수치와 검산
  사건일과 오늘의 간격: 심의 12/17 · 발표 12/18 → 1일.
  서울 25개 구 + 경기 12곳 · 연장 2027-01-01~06-30(6개월) · 투기과열·조정대상 유지(반기 검토)
  동탄·기흥·구리 2026-07-05 지정, 2027-12-31까지 · 용산정비창 인근 1년 연장 · 호남 반도체 산단 인근 364→21㎢, 2년
  허가 신청(서울시 11월 발표, #154): 4월 8,886 · 8월 2,939 · 9월 3,649 · 10월 3,947 · 3,947/8,886 = 44.4% ✓
  대시보드(8,886 → 86%): 2,939 → 28.4 · 3,649 → 35.3 · 3,947 → 38.2
  카드5(0.76 → 100): 0.45 → 59.2 · 0.27 → 35.5 · 0.10 → 13.2
  거래 11/17~12/16 1,684건, 1년 전보다 −61.2%(잠정, 헤럴드경제 12/18)
  예시: 10억 집 전세 6억 → 4억 → 허가구역은 10억 필요(대출 제외)

단정하지 않은 것
  · 7월 이후 재연장 여부 → 쓰지 않음
  · 지자체 해제 의견 → '알려졌다' 수준
  · 개인별 허가·유예 대상 → 구청 확인으로 넘김
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-18-songpa-apt-drop.html"
SLUG, PRE = "2026-12-19-toheo-extension-6m", "th1219"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 164, "2026-12-19"
PREV_SLUG = "songpa-apt-drop"
BANNED = ["한보미도", "리센츠", "28억9"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "토지거래허가구역 연장 확정, 내년 6월 말까지"
DESC = ("토지거래허가구역 연장이 확정됐습니다. 서울 25개 구와 경기 12곳이 2027년 1월 1일부터 6월 30일까지 6개월 더 묶이고, 투기과열지구·조정대상지역도 그대로입니다. "
        "날짜, 우리 동네 범위, 허가 신청 추이, 집 살 때 달라지는 점을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="서울 25개 구·경기 12곳 6개월 연장, 2027년 6월 30일까지. 규제지역 유지. 동탄·기흥·구리는 2027년 말까지.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">토허구역 연장,<br>내년 6월 말까지</h1>
  <p class="sub"><strong>토지거래허가구역 연장</strong>이 확정됐습니다. 서울 25개 구와 경기 12곳이 6개월 더 묶입니다. <span class="mark">집을 사면 2년 실거주 의무도 그대로입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/18 발표</div><div class="kw">6개월 연장</div>
      <p>2027년 <strong>6월 30일</strong>까지.</p></div>
    <div class="kcard"><div class="hot">대상</div><div class="kw">25개 구</div>
      <p>서울 전역에 <strong>경기 12곳</strong>.</p></div>
    <div class="kcard"><div class="hot">규제지역</div><div class="kw">유지</div>
      <p>투기과열·조정대상 <strong>그대로</strong>.</p></div>
    <div class="kcard"><div class="hot">서울 거래</div><div class="kw">−61.2%</div>
      <p>최근 한 달, <strong>1년 전 대비</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>서울 토지거래허가 신청 건수 (월별)</h3>
    <span class="badge">4월의 44% 수준</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">8,886</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:28.4%">2,939</div><div class="barv" style="--h:28.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:35.3%">3,649</div><div class="barv" style="--h:35.3%"></div></div>
      <div class="col"><div class="v" style="--h:38.2%">3,947</div><div class="barv" style="--h:38.2%"></div></div>
    </div>
    <div class="collbl"><span>4월</span><span>8월</span><span>9월</span><span>10월</span></div>
    <p class="cap">서울시 토지거래허가 신청 현황(2026년 11월 발표) 보도 기준입니다. 막대 길이는 8,886건을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 토지거래허가구역 연장, 내년 6월 말까지"),
    ("02-dates", "날짜로 보는 토허구역 연장"),
    ("03-area", "우리 동네는? 서울 25개 구·경기 12곳"),
    ("04-permit", "허가 신청, 4월의 절반도 안 된다"),
    ("05-price", "그래도 연장한 이유, 엇갈린 집값"),
    ("06-check", "토허구역에서 집 보기 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="토지거래허가구역 연장,토허구역,토지거래허가구역,서울 토허구역,경기 토허구역,실거주 의무,갭투자,규제지역 유지,투기과열지구,조정대상지역">
  <h2>토지거래허가구역 연장 확정, 내년 6월 말까지</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 토지거래허가구역 연장, 내년 6월 말까지"></span>

  <p><strong>3줄 요약</strong><br>토지거래허가구역 연장이 확정돼, 서울 25개 구와 경기 12곳이 2027년 1월 1일부터 6월 30일까지 6개월 더 허가구역으로 묶입니다.<br>투기과열지구와 조정대상지역도 그대로 유지돼 대출·세금 조건은 지금과 같습니다.<br>이 지역에서 아파트를 사려면 계속 구청 허가를 먼저 받고 2년 동안 직접 살아야 합니다.</p>

  <p>토지거래허가구역 연장이 결정됐습니다. 국토교통부는 17일 주거정책심의위원회와 중앙도시계획위원회 심의를 거쳐 수도권 규제지역 유지와 토지거래허가구역 연장 안건을 의결했다고 18일 밝혔습니다. 작년 10월 지정된 서울 25개 구와 경기 12곳은 원래 이달 31일에 끝날 예정이었는데, 내년 1월 1일부터 6월 30일까지 반년 더 이어집니다.</p>
  <p>지난 9일 이 블로그에서 만료 D-22를 다룰 때만 해도 연장 쪽으로 가닥을 잡았다는 보도만 있었고 공식 발표는 없었습니다. 이번 발표로 그 부분이 확정됐습니다. 기간은 1년이 아니라 6개월이라는 점이 눈에 띕니다. 시장 상황을 반년 단위로 다시 보겠다는 뜻으로 읽히지만, 7월 이후를 어떻게 할지는 아직 정해진 것이 없습니다.</p>

  <h3>토지거래허가구역 연장, 날짜로 보면</h3>
  <div class="chart" data-img="카드뉴스 2번 · 날짜로 보는 토허구역 연장">
    <h3>토허구역 연장 일정</h3>
    <h4>심의·의결</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 17일</span>
      <span class="desc">주거정책심의위·중도위.</span></div>
    <h4>발표</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 18일</span>
      <span class="desc">국토교통부.</span></div>
    <h4>연장 시작</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월 1일</span>
      <span class="desc">끊김 없이 이어진다.</span></div>
    <h4>새 만료일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">6월 30일</span>
      <span class="desc">2027년. 6개월 연장.</span></div>
    <p class="cap">국토교통부 발표(2026년 12월 18일) 보도 기준입니다. 서울시가 따로 지정한 구역과 올해 추가 지정 지역은 기간이 다를 수 있습니다.</p>
  </div>
  <p>날짜는 이렇게 이어집니다. 17일 심의, 18일 발표, 그리고 기존 지정이 끝나는 12월 31일 다음 날인 1월 1일부터 연장 기간이 시작됩니다. 허가구역이 하루라도 풀리는 틈은 생기지 않습니다. 그래서 연말에 풀릴 것을 기대하고 1월 초 계약을 잡아 둔 사람이라면 일정을 다시 봐야 합니다. 1월 계약도 지금과 똑같이 허가가 필요합니다.</p>
  <p>투기과열지구와 조정대상지역도 현행대로 유지됩니다. 이 두 지정은 주택법에 따라 반기마다 유지 여부를 검토하는데, 이번에는 바꾸지 않았습니다. 대출 한도, 청약 재당첨 제한, 다주택자 세금처럼 규제지역에 붙은 조건이 그대로라는 뜻입니다. 토지거래허가와 규제지역은 다른 제도라 하나가 풀려도 다른 하나는 남을 수 있는데, 이번에는 둘 다 그대로 갑니다.</p>
  <p>같은 날 함께 정해진 것도 있습니다. 용산정비창과 그 인근 허가구역은 1년 연장됐고, 호남 반도체 국가산단 인근 허가구역은 364㎢에서 21㎢로 크게 줄어 2년간 지정됩니다. 집을 사려는 수도권 실수요자에게 직접 걸리는 것은 서울 25개 구와 경기 12곳 연장 쪽입니다.</p>

  <h3>우리 동네도 토허구역일까</h3>
  <div class="chart" data-img="카드뉴스 3번 · 우리 동네는? 서울 25개 구·경기 12곳">
    <h3>토지거래허가구역 범위</h3>
    <h4>서울</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">25개 구</span>
      <span class="desc">서울 전역 아파트.</span></div>
    <h4>경기</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12곳</span>
      <span class="desc">과천·광명·의왕·하남, 분당·수지 등.</span></div>
    <h4>따로 지정</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3곳</span>
      <span class="desc">동탄·기흥·구리, 2027년 말까지.</span></div>
    <p class="cap">국토교통부 발표(2026년 12월 18일) 보도 기준입니다. 아파트와 같은 단지 안 연립·다세대가 대상이며, 주소별 지정 여부는 토지이음에서 확인할 수 있습니다.</p>
  </div>
  <p>범위는 작년과 같습니다. 서울은 25개 구 전부이고, 경기는 수원 장안·팔달·영통구, 성남 분당·수정·중원구, 용인 수지구, 안양 동안구, 광명, 과천, 의왕, 하남까지 12곳입니다. 대상은 아파트와 같은 단지 안의 연립·다세대입니다. 단독주택이나 단지 밖 빌라는 이번 지정 대상이 아닙니다.</p>
  <p>자주 헷갈리는 곳이 화성 동탄, 용인 기흥, 구리입니다. 이 세 곳은 올해 7월 5일 따로 허가구역이 돼 이번 심의 대상에서 빠졌고, 지정 기간이 2027년 12월 31일까지라 이번 연장과 만료일이 다릅니다. 강남·서초·송파·용산처럼 서울시가 먼저 따로 지정한 구역도 기간이 다를 수 있습니다. 내 주소가 어느 지정에 걸려 있는지는 토지이음(eum.go.kr)에 주소를 넣어 보면 나옵니다.</p>
  <p>일부 지방자치단체는 거래량이 줄고 임대차 시장 사정이 나빠졌다며 해제 의견을 냈다고 알려졌습니다. 그래도 이번에는 한 곳도 빠지지 않았습니다. 지역별로 사정이 달라도 일단 같이 묶어 두고 반년 뒤에 다시 보겠다는 판단으로 보입니다.</p>
  <p>작년 지정 때와 비교하면 차이가 하나 있습니다. 작년에는 10월 15일 대책 발표 뒤 닷새가 지난 20일부터 효력이 생겨, 그 사이 허가 없이 계약하려는 사람이 몰렸습니다. 이번에는 기존 지정이 그대로 이어지니 그런 틈이 없습니다. 지정 뒤 10월까지 서울에서 들어온 누적 허가 신청은 6만3,447건이었습니다. 1년 넘게 이 절차로 거래가 이뤄졌으니, 중개 현장에서도 허가 일정을 넣어 계약 날짜를 잡는 방식이 이미 자리 잡았습니다.</p>

  <h3>토허구역 허가 신청은 얼마나 줄었나</h3>
  <span class="imgslot" hidden data-img="카드뉴스 4번 · 허가 신청, 4월의 절반도 안 된다"></span>
  <p>서울시 집계로 서울 토지거래허가 신청은 4월 8,886건에서 8월 2,939건까지 내려갔다가 9월 3,649건, 10월 3,947건으로 조금 늘었습니다. 그래도 10월은 4월의 44% 수준입니다. 실제 거래도 적습니다. 국토교통부 실거래가 공개시스템 기준으로 11월 17일부터 12월 16일까지 서울 아파트 매매는 1,684건으로 1년 전보다 61.2% 줄었다는 보도가 나왔습니다. 신고 기간이 남은 잠정치라 이 숫자는 조금 늘 수 있습니다.</p>
  <p>허가 신청이 줄어든 데는 실거주 의무가 크게 작용합니다. 허가구역에서 아파트를 사면 2년 동안 직접 살아야 하니, 전세를 끼고 사는 방식이 원칙적으로 막힙니다. 집값 10억원 아파트에 전세 6억원이 끼어 있다면 예전에는 4억원으로 살 수 있었지만, 허가구역에서는 세입자를 내보내고 들어가야 하므로 대출을 빼고 보면 10억원이 다 필요합니다.</p>
  <p>자주 헷갈리는 점은 계약금입니다. 허가가 나기 전에 계약금부터 보내는 경우가 있는데, 허가가 안 나면 계약이 효력을 갖지 못합니다. 그래서 허가구역 계약서에는 허가가 나지 않으면 계약을 없던 일로 한다는 특약을 넣는 경우가 많습니다. 허가를 신청할 때는 직접 살겠다는 이용 계획과 돈을 어떻게 마련하는지 적어 내야 하니, 잔금 날짜는 허가 처리 기간을 넉넉히 두고 잡는 편이 안전합니다.</p>

  <h3>토지거래허가구역 연장한 이유, 엇갈린 집값</h3>
  <div class="chart" data-img="카드뉴스 5번 · 그래도 연장한 이유, 엇갈린 집값">
    <h3>12월 둘째 주 아파트값 하락률 (%)</h3>
    <div class="bar"><label>송파구</label>
      <div class="rail"><div class="fill" style="width:100%">−0.76</div></div></div>
    <div class="bar"><label>강남구</label>
      <div class="rail"><div class="fill gray" style="width:59.2%">−0.45</div></div></div>
    <div class="bar"><label>서초구</label>
      <div class="rail"><div class="fill gray" style="width:35.5%">−0.27</div></div></div>
    <div class="bar"><label>서울 전체</label>
      <div class="rail"><div class="fill gray" style="width:13.2%"></div><span class="railval">−0.10</span></div></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향(2026년 12월 14일 기준) 보도 기준입니다. 같은 주 노원구는 +0.09%였습니다. 막대 길이는 0.76을 기준으로 맞췄습니다.</p>
  </div>
  <p>숫자만 보면 풀어 줄 근거도 있습니다. 12월 둘째 주 서울 아파트값은 0.10% 내려 3주째 하락했고, 송파 −0.76%, 강남 −0.45%, 서초 −0.27%로 강남3구 낙폭이 커졌습니다. 그런데 같은 주 노원은 0.09% 올랐고, 서울 전셋값은 97주째 오르고 있습니다. 지금 풀면 눌려 있던 매수가 외곽부터 한꺼번에 나올 수 있다는 걱정이 연장 판단에 무게를 실은 것으로 풀이됩니다. 다만 정부가 어떤 지표를 기준으로 삼았는지는 발표에 자세히 나오지 않았습니다.</p>
  <p>영향을 가장 먼저 받는 사람은 갈아타기를 준비하는 1주택자입니다. 내 집은 안 팔리는데 새 집에 세입자가 있으면 날짜를 맞추기 어렵습니다. 이런 경우를 위해 실거주 유예가 있습니다. 세입자가 있는 집을 사면 그 임대차가 끝날 때까지 실거주를 미뤄 주는 제도로, 신청 기한이 2027년 12월 31일까지 늘었고 세입자 갱신계약도 1회, 최대 2년까지 인정됩니다. 다만 무주택 실수요자 요건과 2년 거주 의무는 그대로이고, 유예 대상인지는 사람마다 달라 구청 허가 담당에 먼저 물어보는 것이 확실합니다.</p>
  <p>다음에 무엇이 열리는지 날짜로 보면, 다음 주에 부동산원 주간 동향이 또 나오고, 내년 6월 30일 전에 연장 여부를 다시 심의합니다. 규제지역도 주택법에 따라 반기마다 다시 검토합니다. 그러니 이번 연장을 "앞으로 계속 묶인다"로 읽을 필요도, "7월엔 풀린다"로 읽을 필요도 없습니다. 집을 사려는 사람은 지금 조건대로 자금 계획을 세우고, 내년 상반기 발표를 한 번 더 확인하면 됩니다.</p>

  <h3>토지거래허가구역에서 집 보기 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 토허구역에서 집 보기 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="th1219-06-check.png" src="../images/cards/report/th1219-06-check.png" alt="체크포인트 카드 · 1. 우리 동네 지정, 2. 계약 순서, 3. 실거주 유예" loading="lazy" width="1080" height="1080">
    <figcaption>토허구역에서 집 보기 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>우리 동네 지정</strong>. 토지이음에서 주소로 어느 지정인지, 언제 끝나는지 봅니다.</li>
    <li><strong>계약 순서</strong>. 구청 허가가 먼저이고, 허가가 안 나면 계약이 효력을 갖지 못합니다.</li>
    <li><strong>실거주 유예</strong>. 세입자 있는 집이면 유예 대상인지 구청에 먼저 묻습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>토지거래허가구역 연장</strong>이 확정돼 서울 25개 구와 경기 12곳은 2027년 6월 30일까지 허가구역으로 남고, 투기과열지구·조정대상지역도 그대로입니다. 동탄·기흥·구리는 따로 2027년 말까지 묶여 있습니다. <span class="mark">이 지역에서 아파트를 사려면 지금처럼 구청 허가를 먼저 받고 2년 동안 직접 살아야 합니다.</span> 7월 이후를 어떻게 할지는 반년 뒤 다시 정해집니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 연장 범위와 기간은 국토교통부 2026년 12월 18일 발표 보도 기준입니다. 서울시 별도 지정 구역은 기간이 다를 수 있습니다. 개인별 허가 요건과 실거주 유예 대상은 해당 구청 토지거래허가 담당에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 국토교통부 수도권 규제지역 유지·토지거래허가구역 연장 발표(2026-12-18, 이투데이·아시아경제·데일리안·MTN 보도) · 서울시 토지거래허가 신청 현황(2026-11) · 한국부동산원 12월 둘째 주 주간 아파트가격 동향(2026-12-17) · 국토교통부 실거래가 공개시스템(헤럴드경제 2026-12-18 보도) · 국토교통부 실거주 유예 발표(2026-09-17)<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''
KW = "토지거래허가구역 연장"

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
