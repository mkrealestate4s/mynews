# -*- coding: utf-8 -*-
"""리포트 #176 (2026-12-31 목) 전세대출 비거주 1주택자 제한 시행 D-1. #175를 복제해 교체한다.

메인 검색어: 전세대출
요일 종류: 목요일 비교형 대신 제도 Q&A형 틀. 이유: 검색량 상위 후보 중 오늘 새 사실(내일 1/1 시행)이 있는 건 제도 글이다.
핫이슈 훑기: 줍줍·로또 청약 새 건 없음. 새해 달라지는 제도(파이낸셜뉴스·한국경제·헤럴드경제·아시아경제 12/29~30) → 오늘 씀.
정책 공지: 국토부 공실 공적임대 입주기준 완화(12/23)는 #170 에서 씀 → 새 것 없음.
검색량: 디에이치 반포124 226 · 신생아 특례대출 113 · 디딤돌대출 82 · GTX 63 · 전세대출 52 · 청약 47
  반포124: #175(12/30)에서 씀, 다음 새 사실은 1/3 특공 D-1.  신생아 특례: #173(12/28)에서 1월 변경을 씀.
  디딤돌: 1월 새 변경 확인 안 됨.  GTX: #174(12/29)에서 씀.  → 전세대출 선택 (새 사실: 1/1 시행 D-1).

수치와 검산
  사건일과 오늘의 간격: 시행 2027-01-01 → 내일(D-1). 발표는 8/13(금융위), 12/21 파이낸셜뉴스 '열흘 뒤' 보도.
  영향 9조3천억 / 6만건 = 약 1억5,500만원
  보증비율 수도권·규제 80→70, 지방 90→80
  4억 예시: 80% 보증 3억2천 은행 8천 → 70% 보증 2억8천 은행 1억2천 (+4천, +50%)
  대시보드 세로 (80 → 86): 70 → 75.3

단정하지 않은 것
  · 12/31 갱신계약 경과조치·묵시적 갱신 '두 달' 기준(보도 인용, 은행 확인) · 금리·한도 변화 · 실거주 증빙 방식
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-30-banpo124-qna.html"
SLUG, PRE = "2026-12-31-jeonse-loan-d1", "jd31"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 176, "2026-12-31"
PREV_SLUG = "banpo124-qna"
BANNED = ["반포124", "bq30", "원베일리", "추첨"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "전세대출, 내일부터 비거주 1주택자는 막힙니다"
DESC = ("비거주 1주택자 전세대출 제한이 2027년 1월 1일 시행됩니다. "
        "수도권·규제지역 아파트 한 채를 세 주고 부부 모두 산 적이 없으면 신규 대출과 만기 연장이 막히고, 1주택자 보증비율은 80%에서 70%로 낮아집니다. 질문 5개로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="1월 1일 시행. 대상 세 조건, 영향권 약 6만건 9조3천억원, 1주택자 보증비율 수도권 80%→70%, 지방 90%→80%. 한 번이라도 살았으면 제외.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">전세대출, 내일부터<br>비거주 1주택자는 막힙니다</h1>
  <p class="sub"><strong>2027년 1월 1일 시행</strong>입니다. <span class="mark">새 대출과 만기 연장이 함께 막히고, 1주택자 보증비율은 70%로 내려갑니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 시행일</div><div class="kw">1월 1일</div>
      <p>오늘이 <strong>마지막 날</strong>.</p></div>
    <div class="kcard"><div class="hot">영향권 대출</div><div class="kw">약 6만건</div>
      <p>잔액 <strong>9조3천억원</strong>.</p></div>
    <div class="kcard"><div class="hot">보증비율 수도권</div><div class="kw">80→70%</div>
      <p>지방은 <strong>90→80%</strong>.</p></div>
    <div class="kcard"><div class="hot">예외</div><div class="kw">실거주 이력</div>
      <p>하루라도 살았으면 <strong>제외</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>1주택자 전세대출 보증비율 (수도권·규제지역)</h3>
    <span class="badge">2027년 1월 1일 시행</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">80%</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v" style="--h:75.3%">70%</div><div class="barv" style="--h:75.3%"></div></div>
    </div>
    <div class="collbl"><span>12월까지</span><span>1월부터</span></div>
    <p class="cap">금융위원회 부동산 시장 안정을 위한 금융 종합대책(2026년 8월 13일) 기준입니다. 지방은 90%에서 80%로 낮아집니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 전세대출, 내일부터 비거주 1주택자는 막힙니다"),
    ("02-who", "이 세 가지가 겹치면 막힌다"),
    ("03-when", "오늘과 내일, 무엇이 갈리나"),
    ("04-ratio", "1주택자 보증비율, 10%포인트 낮아진다"),
    ("05-calc", "전세대출 4억이면 은행 몫이 4천만원 늘어난다"),
    ("06-check", "전세대출 1월 1일 전에 확인할 3가지"),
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

ARTICLE = '''<article data-tags="전세대출,비거주 1주택자 전세대출,1주택자 전세대출,전세대출 만기 연장,전세대출 보증비율,전세대출 규제,갭투자,8·13 대책,버팀목,2027 달라지는 제도">
  <h2>전세대출, 내일부터 비거주 1주택자는 막힙니다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 전세대출, 내일부터 비거주 1주택자는 막힙니다"></span>

  <p><strong>3줄 요약</strong><br>비거주 1주택자 전세대출 제한이 내일, 2027년 1월 1일부터 시행됩니다.<br>수도권·규제지역 아파트 한 채를 세 주고 부부 모두 그 집에 산 적이 없으면 새 대출과 만기 연장이 원칙적으로 막힙니다.<br>여기에 해당하지 않는 1주택자도 보증비율이 수도권 80%에서 70%로 낮아지니, 만기가 가까운 사람은 은행 조건부터 다시 확인해야 합니다.</p>

  <p>전세대출 규제가 내일부터 바뀝니다. 8월 13일 금융위원회가 발표한 금융 종합대책에 들어 있던 비거주 1주택자 전세대출 제한이 새해 첫날 시행됩니다. 발표 때는 넉 달 넘게 남은 얘기였는데 이제 하루 남았습니다. 영향권에 드는 대출은 약 6만건, 잔액 9조3천억원으로 보도됐습니다. 1건으로 나누면 평균 1억5,500만원쯤 됩니다. <span class="mark">집 한 채를 세 주고 다른 곳에서 전세로 사는 1주택자라면 오늘 확인할 게 있습니다.</span> 자주 나오는 질문 다섯 개로 정리했습니다.</p>

  <h3>전세대출, 내일부터 누가 막히나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 이 세 가지가 겹치면 막힌다">
    <h3>세 가지가 모두 겹치면 대상</h3>
    <h4>조건 1</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1채</span>
      <span class="desc">부부 합산 수도권·규제지역 아파트.</span></div>
    <h4>조건 2</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">임대 중</span>
      <span class="desc">그 집을 남에게 세 줬다(가족 임대 제외).</span></div>
    <h4>조건 3</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">0일</span>
      <span class="desc">본인·배우자 모두 그 집에 산 적이 없다.</span></div>
    <p class="cap">금융위원회 금융 종합대책(2026년 8월 13일)과 일문일답 보도 기준입니다.</p>
  </div>
  <p>세 조건이 한꺼번에 겹치는 사람입니다. 부부가 합쳐 수도권이나 규제지역에 아파트 한 채를 갖고 있고, 그 집을 남에게 세를 줬고, 본인과 배우자 모두 그 집에 한 번도 산 적이 없는 경우입니다. 금융당국은 이런 경우를 투기 목적의 비거주로 봅니다. 세입자 보증금을 끼고 집을 산 뒤 자기는 전세대출을 받아 다른 곳에 사는 구조를 막겠다는 뜻입니다.</p>
  <p>반대로 빠지는 경우도 분명합니다. 지방에만 아파트가 있거나, 빌라·오피스텔처럼 아파트가 아닌 집을 가졌거나, 부모님께 세를 드린 경우는 대상이 아닙니다. 무주택자는 문턱이 그대로입니다. 2주택 이상은 이미 전세대출 보증을 받기 어려운 상태라, 이번 제한은 사실상 1주택자를 겨냥한 것입니다.</p>
  <p>은행마다 다를까 걱정하는 사람이 많은데, 전세대출 대부분은 주택도시보증공사(HUG), 한국주택금융공사(HF), SGI서울보증의 보증서를 담보로 나갑니다. 보증기관이 보증을 서 주지 않으면 은행 대출도 사실상 어렵습니다. 그래서 어느 은행에 가도 같은 기준이 적용된다고 보면 됩니다.</p>
  <p>가장 급한 사람은 내년 상반기에 전세 만기가 오는 1주택자입니다. 연장 심사는 보통 만기 한두 달 전부터 시작합니다. 1월이나 2월 만기라면 사실상 지금이 마지막 상담 시점입니다. 갱신청구권으로 2년을 더 살 계획이라도 대출 연장이 안 되면 보증금을 따로 마련해야 하니, 계약보다 대출 확인이 먼저입니다.</p>

  <h3>오늘 갱신계약하면 예전 기준이 적용되나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 오늘과 내일, 무엇이 갈리나">
    <h3>오늘과 내일, 무엇이 갈리나</h3>
    <h4>12월 31일 (오늘)</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">종전</span>
      <span class="desc">지금까지의 심사 기준.</span></div>
    <h4>1월 1일 (내일)</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">시행</span>
      <span class="desc">신규 대출·만기 연장 제한, 보증비율 인하.</span></div>
    <h4>퇴거 예정이면</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">6개월</span>
      <span class="desc">날짜를 맞추는 동안 짧은 연장.</span></div>
    <p class="cap">시행일은 금융위원회 발표, 단기 연장은 정책브리핑 일문일답 기준입니다. 경과조치 세부는 거래 은행에서 확인하십시오.</p>
  </div>
  <p>보도로는 그렇게 정리돼 있지만, 내 경우는 은행에서 확인해야 합니다. 이데일리는 은행권 질의응답을 인용해 올해 12월 31일까지 갱신계약을 맺고 계약서로 증빙하면 종전 기준을 적용받을 수 있다고 전했습니다. 따로 계약서를 쓰지 않고 묵시적으로 갱신된 경우에는 계약 시작일 두 달 전을 갱신계약일로 본다는 기준도 함께 보도됐습니다. 이 '두 달'이 연장 여부를 가르는 셈입니다.</p>
  <p>예를 들어 전세 만기가 2월 말인데 집주인과 아무 말 없이 계약이 이어지는 경우를 생각해 보겠습니다. 계약 시작일 두 달 전이면 12월 말이라 올해 안에 갱신한 것으로 볼 여지가 있습니다. 만기가 4월이라면 두 달 전이 2월이라 새 기준을 적용받습니다. 다만 은행이 예외 판단을 보수적으로 할 수 있다는 우려도 나왔으니, 오늘 갱신계약서를 썼다면 사본을 챙겨 두고 은행에 미리 물어보는 게 안전합니다.</p>
  <p>시장 쪽 걱정도 나옵니다. 파이낸셜뉴스는 12월 21일 서울 전월세가 크게 오르는 가운데 9조3천억원 규모의 전세대출을 조이는 건 정책이 엇박자라는 지적을 전했습니다. 대출 연장이 막힌 1주택자가 보증금을 마련하지 못하면 월세로 옮기거나 자기 집으로 들어가는 선택을 해야 하고, 그만큼 전세 물건과 수요가 함께 움직일 수 있습니다. 실제로 어떻게 될지는 1월 이후 숫자로 봐야 합니다.</p>
  <p>이미 받은 대출도 무관하지 않습니다. 새 대출뿐 아니라 1월 1일 이후 만기가 오는 기존 대출의 연장도 원칙적으로 막힙니다. 예외는 두 가지입니다. 세입자가 살고 있던 집을 그 임대차를 넘겨받는 조건으로 샀다면 그 임대차가 끝날 때까지는 연장이 됩니다. 세입자가 나가면 들어갈 계획인데 날짜가 안 맞는 경우에는 6개월 안에서 짧게 연장할 수 있습니다.</p>

  <h3>1주택자 전세대출 보증비율 70%, 뭐가 달라지나요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 1주택자 보증비율, 10%포인트 낮아진다">
    <h3>1주택자 전세대출 보증비율</h3>
    <div class="bar"><label>수도권 지금</label>
      <div class="rail"><div class="fill gray" style="width:80%">80%</div></div></div>
    <div class="bar"><label>수도권 1월</label>
      <div class="rail"><div class="fill" style="width:70%">70%</div></div></div>
    <div class="bar"><label>지방 지금</label>
      <div class="rail"><div class="fill gray" style="width:90%">90%</div></div></div>
    <div class="bar"><label>지방 1월</label>
      <div class="rail"><div class="fill" style="width:80%">80%</div></div></div>
    <p class="cap">금융위원회 금융 종합대책(2026년 8월 13일) 기준입니다. 무주택자는 지금 비율을 유지합니다.</p>
  </div>
  <p>비거주 조건에 해당하지 않는 1주택자에게도 바뀌는 게 있습니다. 1주택자 전세대출 보증비율이 수도권·규제지역은 80%에서 70%로, 지방은 90%에서 80%로 10%포인트씩 낮아집니다. 무주택자는 그대로입니다.</p>
  <p>보증비율은 대출금 가운데 보증기관이 책임지는 몫입니다. 비율이 낮아지면 나머지는 은행이 떠안습니다. 은행 입장에서는 위험이 커지니 금리를 조금 더 받거나 한도를 보수적으로 잡을 수 있습니다. 실제로 얼마나 바뀌는지는 은행마다 다르고 발표된 숫자가 없습니다. 보증비율이 낮아졌다고 내 한도가 바로 10% 줄어든다는 뜻은 아닙니다. 한도는 소득, 보증금, 보증 상품에 따라 따로 정해집니다.</p>

  <h3>전세대출 4억이면 은행 몫이 얼마나 늘어요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 전세대출 4억이면 은행 몫이 4천만원 늘어난다">
    <h3>수도권 1주택자 전세대출 4억원, 은행이 떠안는 몫</h3>
    <div class="bar"><label>12월까지</label>
      <div class="rail"><div class="fill gray" style="width:66.7%"></div><span class="railval" style="left:66.7%">8,000만원</span></div></div>
    <div class="bar"><label>1월부터</label>
      <div class="rail"><div class="fill" style="width:100%">1억2,000만원</div></div></div>
    <p class="cap">대출금에 보증비율만 곱한 단순 계산입니다. 막대 길이는 1억2,000만원을 100으로 맞췄습니다.</p>
  </div>
  <p>4천만원 늘어납니다. 수도권 1주택자가 전세대출 4억원을 받는다면, 지금은 보증비율 80%라 보증기관이 3억2천만원을 책임지고 은행 몫은 8천만원입니다. 내일부터 70%가 되면 보증 몫은 2억8천만원, 은행 몫은 1억2천만원이 됩니다. 은행이 보증 없이 감당하는 돈이 50% 늘어나는 셈입니다.</p>
  <p>같은 단지, 같은 보증금이라도 집이 한 채 있느냐 없느냐에 따라 조건이 갈린다는 뜻입니다. 무주택자는 보증비율이 그대로라 이런 변화가 없습니다. 1주택자라면 1월 이후 상담에서 금리가 지금과 같은지 한 번 비교해 보는 게 좋습니다.</p>
  <p>지방은 변화 폭이 더 커 보입니다. 같은 4억원이라면 지금은 보증비율 90%라 은행 몫이 4천만원인데, 80%가 되면 8천만원으로 두 배가 됩니다. 늘어나는 금액은 수도권과 같은 4천만원이지만 원래 은행 몫이 작았던 만큼 비율로는 더 크게 바뀝니다.</p>

  <h3>한 번이라도 살았던 집이면 괜찮나요?</h3>
  <p>괜찮습니다. 금융당국 일문일답에 따르면 본인이나 배우자가 그 집에 하루라도 실제로 살았다면 비거주 1주택자가 아닙니다. 신혼 때 2년 살다가 직장 때문에 다른 곳에 전세를 얻어 나간 경우가 대표적입니다. 주민등록초본으로 그 기간이 확인되면 상담이 빨라지니 미리 떼어 두면 좋습니다.</p>
  <p>살지 못한 사정이 있는 사람도 길이 아주 막힌 건 아닙니다. 직장 이동이나 부모 봉양처럼 불가피한 사유는 은행 여신심사위원회가 인정하면 신규 대출과 연장이 가능합니다. 다만 사안별 판단이라 미리 장담할 수는 없습니다.</p>
  <p>새해부터 세입자에게 유리하게 바뀌는 것도 하나 있습니다. 월세 세액공제 한도가 연 1,000만원에서 1,400만원으로 늘어나고, 1월 1일 이후 내는 월세부터 적용된다고 보도됐습니다. 전세대출이 막혀 월세로 옮기는 경우라면 같이 챙겨 볼 만합니다.</p>
  <p>청년에게는 반대로 문이 넓어진 부분도 있습니다. 같은 8·13 대책에서 청년 특례 전세대출 보증 대상 나이가 만 34세 이하에서 만 39세 이하로 넓어졌습니다. 비거주 1주택자 제한과는 별개라, 무주택 청년이라면 해당하는지 따로 확인해 볼 만합니다.</p>

  <h3>전세대출 1월 1일 전에 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 전세대출 1월 1일 전에 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="jd31-06-check.png" src="../images/cards/report/jd31-06-check.png" alt="체크포인트 카드 · 1. 세 조건이 겹치는지, 2. 갱신계약서와 만기일, 3. 실거주 이력 서류" loading="lazy" width="1080" height="1080">
    <figcaption>전세대출 1월 1일 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>세 조건이 겹치는지</strong>. 수도권·규제지역 아파트, 세를 줬는지, 부부 모두 산 적이 없는지 봅니다.</li>
    <li><strong>갱신계약서와 만기일</strong>. 오늘까지 쓴 갱신계약서가 있으면 챙기고, 만기가 가까우면 은행에 종전 기준 적용 여부를 묻습니다.</li>
    <li><strong>실거주 이력 서류</strong>. 하루라도 살았다면 그 기간 주민등록초본을 준비합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>전세대출</strong> 비거주 1주택자 제한은 내일, 1월 1일부터 시행됩니다. 수도권·규제지역 아파트 한 채를 세 주고 부부 모두 산 적이 없으면 새 대출과 만기 연장이 막히고, 하루라도 살았거나 임대차를 넘겨받아 산 경우는 예외가 있습니다. <span class="mark">해당하지 않는 1주택자도 보증비율이 70%로 낮아지니, 만기가 가까우면 은행 조건부터 다시 확인하면 됩니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 금융 자문이 아닙니다. 대상 조건과 예외는 금융위원회 발표와 보도 기준이며, 갱신계약 경과조치는 보도 인용이라 은행별 적용이 다를 수 있습니다. 4억원 예시는 보증비율만 곱한 단순 계산입니다. 개인별 대출 가능 여부와 한도·금리는 거래 은행과 보증기관(HUG·HF·SGI서울보증)에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 금융위원회 부동산 시장 안정을 위한 금융 종합대책(2026-08-13) · 정책브리핑 일문일답 · 파이낸셜뉴스(2026-12-21) · 이데일리 비거주 1주택자 전세대출 보도 · 뉴스1 8·13 대책 Q&A · 아시아경제 2027 달라지는 제도(2026-12-30)<br>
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
assert abs(70/80*86-75.3)<0.1 and 40000*20//100==8000 and 40000*30//100==12000 and 40000*10//100==4000 and 40000*20//100==8000 and round(8000/12000*100,1)==66.7 and round(93000/6,-2)==15500
KW = "전세대출"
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
