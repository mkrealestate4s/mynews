# -*- coding: utf-8 -*-
"""리포트 #146 (2026-12-02 수 데일리) 비거주 1주택자 전세대출, 2027년 1월 1일부터 막힌다. #145를 복제해 교체한다.

메인 검색어: 비거주 1주택자 전세대출
틀: Q&A형 (수요일 대출·세금·제도). 소제목 5개를 검색창 질문으로.
핫이슈 훑기: 디에이치 반포124 (한경·서경·헤럴드 등 4곳 이상) → 1순위 12/7~8 예정·12/4 분양가 재심의라 D-1 에 씀(달력에 올림)
중복 확인: #137(11/25) 은 종부세 비거주 1주택 공제, #145 는 종부세 고지. 이번 글은 전세대출 보증 제한(금융위), 세금 아님.

수치와 검산
  사건일과 오늘의 간격: 대책 발표 8/13 → 111일(배경으로 내림). 리드는 시행일 2027-01-01 → D-30(오늘 새로 걸린 마감).
  금융위 '부동산 시장 안정을 위한 금융 종합대책'(8/13, 한국경제·헤럴드경제·뉴데일리·MTN·정책브리핑 보도)
    대상: 부부 합산 수도권·규제지역 아파트 1채 · 타인에게 임대(가족 제외) · 본인·배우자 실거주 이력 없음
    한 번이라도 실거주(주소 등록) 이력 있으면 제외
    기존 대출: 신규·만기연장 원칙 제한 · 임대차 승계 매입은 그 임대차 종료일까지 연장 · 퇴거 일정 조정은 6개월 안 단기 연장
    예외: 금융회사 여신심사위원회가 비거주 불가피 인정
    1주택자 보증비율 수도권·규제 80→70 · 지방 90→80 · 무주택 현행 유지
    영향권 6만건 · 9조3천억원(뉴데일리) → 1건 평균 약 1억5,500만원
    청년 특례 전세보증 만 34세 → 39세 (10월 시행 예정 보도)
  대시보드 세로 (90 → 86): 80 → 76.4 · 70 → 66.9
  카드3 (90 → 100): 80 → 88.9 · 70 → 77.8
  카드5 4억 예시 (3.2 → 100): 2.8 → 87.5 · 1.2 → 37.5 · 0.8 → 25.0

단정하지 않은 것
  · 보증비율 축소가 한도·금리를 얼마나 바꾸는지: 은행마다 달라 관측으로만
  · 실거주 이력 확인 방법(주민등록 초본 등): 세부 기준 구체화 중 → 은행·보증기관 확인
  · 무주택자 보증비율 수치: 현행 유지라고만
  · 규제지역 범위: 대출 시점 기준으로 바뀔 수 있어 은행 확인
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-01-jongbu-2026-rise.html"
SLUG, PRE = "2026-12-02-jeonse-loan-nonresident", "jsl"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 146, "2026-12-02"
PREV_SLUG = "jongbu-2026-rise"
BANNED = ["종부세", "jb26"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "비거주 1주택자 전세대출, 1월부터 막힌다"
DESC = ("비거주 1주택자 전세대출은 2027년 1월 1일부터 원칙적으로 막힙니다. 수도권·규제지역 아파트를 세 주고 한 번도 살지 않은 1주택자가 대상이고, "
        "1주택자 전세보증 비율도 80%에서 70%로 낮아집니다. 대상·예외·기존 대출 연장을 질문 다섯 개로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="시행까지 30일. 한 번이라도 살았으면 제외, 기존 대출도 만기 연장이 막힌다. 영향권 6만건·9조3천억원.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">비거주 1주택자 전세대출,<br>1월 1일부터 막힌다</h1>
  <p class="sub"><strong>비거주 1주택자 전세대출</strong>이 2027년 1월 1일부터 원칙적으로 막힙니다. 시행까지 30일 남았습니다. <span class="mark">수도권·규제지역 아파트를 세 주고 부부 모두 한 번도 살지 않았다면 새 대출도, 만기 연장도 어려워집니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 시행일</div><div class="kw">1월 1일</div>
      <p>2027년부터, 오늘 기준 <strong>D-30</strong>.</p></div>
    <div class="kcard"><div class="hot">영향권</div><div class="kw">6만건</div>
      <p>대출 잔액 <strong>9조3천억원</strong> 규모.</p></div>
    <div class="kcard"><div class="hot">1주택 보증비율</div><div class="kw">80→70%</div>
      <p>수도권·규제지역, <strong>지방은 90→80%</strong>.</p></div>
    <div class="kcard"><div class="hot">제외 조건</div><div class="kw">1번</div>
      <p>한 번이라도 <strong>실거주 이력</strong>이 있으면 제외.</p></div>
  </div>

  <div class="colchart">
    <h3>1주택자 전세대출 보증비율 (%)</h3>
    <span class="badge">1월부터 10%포인트 낮아진다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">90</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v" style="--h:76.4%">80</div><div class="barv" style="--h:76.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:76.4%">80</div><div class="barv" style="--h:76.4%"></div></div>
      <div class="col"><div class="v gtx" style="--h:66.9%">70</div><div class="barv" style="--h:66.9%"></div></div>
    </div>
    <div class="collbl"><span>지방 지금</span><span>지방 1월</span><span>수도권 지금</span><span>수도권 1월</span></div>
    <p class="cap">금융위원회 부동산 시장 안정을 위한 금융 종합대책(8월 13일) 보도 기준입니다. 수도권에는 규제지역이 포함되고, 무주택자 보증비율은 지금 그대로입니다. 막대 길이는 최댓값 90%를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 비거주 1주택자 전세대출, 1월 1일부터 막힌다"),
    ("02-who", "이 세 가지가 겹치면 막힌다"),
    ("03-ratio", "1주택자 보증비율, 10%포인트 낮아진다"),
    ("04-when", "시행까지 30일, 영향권 6만건"),
    ("05-example", "전세대출 4억이면 은행 몫이 4천만원 늘어난다"),
    ("06-check", "비거주 1주택자가 12월에 볼 3가지"),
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

ARTICLE = '''<article data-tags="비거주 1주택자 전세대출,전세대출,전세대출규제,1주택자전세대출,전세대출보증,전세보증비율,전세대출만기연장,갭투자,실거주이력,금융종합대책">
  <h2>비거주 1주택자 전세대출, 1월부터 막힌다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 비거주 1주택자 전세대출, 1월 1일부터 막힌다"></span>

  <p><strong>3줄 요약</strong><br>비거주 1주택자 전세대출은 2027년 1월 1일부터 원칙적으로 막히고, 시행까지 오늘로 30일 남았습니다.<br>수도권·규제지역 아파트 한 채를 세 주고 부부 모두 그 집에 한 번도 살지 않은 경우가 대상이며, 새 대출뿐 아니라 기존 대출의 만기 연장도 제한됩니다.<br>1주택자 전세대출 보증비율도 수도권·규제지역은 80%에서 70%로 낮아지니, 내년 상반기에 전세 만기가 오는 1주택자는 이번 달 안에 은행 상담부터 받아 두는 게 좋습니다.</p>

  <p>비거주 1주택자 전세대출이 한 달 뒤부터 막힙니다. 금융위원회가 8월 13일 발표한 부동산 시장 안정을 위한 금융 종합대책에 들어 있던 내용인데, 시행일이 2027년 1월 1일이라 발표 때는 먼 얘기처럼 들렸습니다. <span class="mark">이제 30일 남았습니다.</span> 집을 사 두고 세를 준 채 다른 곳에서 전세로 사는 1주택자라면 내 경우가 해당하는지, 이미 받은 대출은 어떻게 되는지부터 확인해야 합니다. 자주 받는 질문 다섯 개로 나눠 정리했습니다.</p>

  <h3>비거주 1주택자 전세대출, 누가 막히나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 이 세 가지가 겹치면 막힌다">
    <h3>전세대출이 막히는 비거주 1주택자 (세 조건이 모두 겹칠 때)</h3>
    <h4>어디에 집이 있나</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">수도권</span>
      <span class="desc">수도권·규제지역 아파트 1채 (부부 합산).</span></div>
    <h4>그 집을 어떻게 쓰나</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">세 줌</span>
      <span class="desc">남에게 전월세로 줬다. 가족 임대는 빼고 본다.</span></div>
    <h4>그 집에 산 적이 있나</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">0번</span>
      <span class="desc">본인과 배우자 모두 한 번도 살지 않았다.</span></div>
    <p class="cap">금융위원회 금융 종합대책(8월 13일) 보도 기준입니다. 세 조건이 모두 겹칠 때 대상이고, 하나라도 빠지면 이번 제한과 무관합니다.</p>
  </div>
  <p>대상은 세 조건이 한꺼번에 겹치는 사람입니다. 부부가 합쳐 수도권이나 규제지역에 아파트 한 채를 갖고 있고, 그 집을 남에게 세를 줬고, 본인과 배우자 모두 그 집에 한 번도 산 적이 없는 경우입니다. 금융당국은 이런 경우를 투기 목적의 비거주로 봅니다. 쉽게 말해 세입자 보증금을 끼고 집을 산 뒤, 자기는 전세대출을 받아 다른 곳에 사는 구조를 막겠다는 것입니다.</p>
  <p>반대로 보면 해당하지 않는 경우도 분명합니다. 지방에만 집이 있거나, 아파트가 아닌 주택을 가졌거나, 부모님께 세를 드린 경우는 이번 조건에 들어가지 않습니다. 집이 없는 무주택자는 대출 문턱이 그대로입니다. 2주택 이상은 이미 전세대출 보증을 받기 어려운 상태라 이번 제한은 1주택자를 겨냥한 것입니다.</p>
  <p>왜 중요한가 하면, 전세대출은 은행이 혼자 내주는 돈이 아니기 때문입니다. 대부분 주택도시보증공사(HUG), 한국주택금융공사(HF), SGI서울보증 같은 보증기관의 보증서를 담보로 나갑니다. 보증기관이 보증을 서 주지 않으면 은행 대출도 사실상 어렵습니다. 이번 제한은 보증기관 내규와 금융당국 행정지도로 시행되니, 어느 은행에 가도 같은 기준이 적용된다고 보면 됩니다.</p>

  <h3>1주택자 전세대출 보증비율 70%, 뭐가 달라지나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 1주택자 보증비율, 10%포인트 낮아진다">
    <h3>1주택자 전세대출 보증비율 (%)</h3>
    <div class="bar"><label>지방 지금</label>
      <div class="rail"><div class="fill gray" style="width:100%">90</div></div></div>
    <div class="bar"><label>지방 1월부터</label>
      <div class="rail"><div class="fill" style="width:88.9%">80</div></div></div>
    <div class="bar"><label>수도권 지금</label>
      <div class="rail"><div class="fill gray" style="width:88.9%">80</div></div></div>
    <div class="bar"><label>수도권 1월부터</label>
      <div class="rail"><div class="fill" style="width:77.8%">70</div></div></div>
    <p class="cap">금융위원회 금융 종합대책(8월 13일) 보도 기준입니다. 수도권에는 규제지역이 포함됩니다. 무주택자 보증비율은 지금 그대로입니다. 막대 길이는 최댓값 90%를 기준으로 맞췄습니다.</p>
  </div>
  <p>비거주 조건에 해당하지 않는 1주택자도 바뀌는 게 하나 있습니다. 보증비율입니다. 1주택자 전세대출 보증비율은 수도권·규제지역이 80%에서 70%로, 지방은 90%에서 80%로 10%포인트씩 낮아집니다. 무주택자는 지금 비율을 유지합니다.</p>
  <p>보증비율은 대출금 가운데 보증기관이 책임지는 몫입니다. 비율이 낮아지면 나머지는 은행이 떠안습니다. 은행 입장에서는 그만큼 위험이 커지니, 금리를 조금 더 받거나 한도를 보수적으로 잡을 수 있습니다. 다만 실제로 금리와 한도가 얼마나 바뀌는지는 은행마다 다르고 아직 발표된 숫자가 없습니다. 보증비율이 낮아졌다고 해서 내 대출 한도가 바로 10% 줄어든다는 뜻은 아닙니다.</p>
  <p>헷갈리기 쉬운 점은 이 비율이 전세보증금 대비 대출 한도(보증금의 몇 %까지 빌려주나)와는 다른 숫자라는 것입니다. 한도는 소득, 보증금, 보증기관 상품에 따라 따로 정해집니다. 내 한도가 궁금하면 보증비율이 아니라 은행 상담에서 나오는 한도 숫자를 봐야 합니다.</p>
  <p>지방에 집이 한 채 있는 사람도 짚어 둘 게 있습니다. 비거주 제한은 수도권·규제지역 아파트가 대상이라, 지방 아파트를 세 주고 서울에서 전세로 사는 경우는 이번 제한에 들어가지 않습니다. 다만 1주택자라는 점은 같아서 보증비율 인하는 비거주 여부와 관계없이 적용됩니다. 수도권과 지방 가운데 어느 비율을 적용받는지는 대출받는 전셋집 기준인지까지 은행에서 확인하는 게 정확합니다.</p>

  <h3>비거주 1주택자 전세대출, 이미 받은 것도 막히나요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 시행까지 30일, 영향권 6만건">
    <h3>비거주 1주택자 전세대출 제한 일정과 규모</h3>
    <h4>시행일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1월 1일</span>
      <span class="desc">2027년. 12월 2일 기준 30일 남았다.</span></div>
    <h4>영향받는 대출</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">6만건</span>
      <span class="desc">잔액 9조3천억원, 1건 평균 약 1억5,500만원.</span></div>
    <h4>퇴거 일정 조정</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">6개월</span>
      <span class="desc">세입자 퇴거 뒤 들어갈 계획이면 단기 연장.</span></div>
    <p class="cap">금융위원회 금융 종합대책(8월 13일)과 뉴데일리 보도 기준입니다. 1건 평균은 9조3천억원을 6만건으로 나눈 단순 계산입니다.</p>
  </div>
  <p>원칙적으로는 막힙니다. 새로 받는 대출뿐 아니라 이미 받은 전세대출도 1월 1일 이후 만기가 돌아오면 연장이 제한됩니다. 보도에 따르면 영향권에 드는 대출은 약 6만건, 잔액 9조3천억원입니다. 1건 평균으로 나누면 약 1억5,500만원입니다.</p>
  <p>다만 예외가 두 가지 있습니다. 첫째, 세입자가 이미 살고 있던 집을 그 임대차를 그대로 넘겨받는 조건으로 샀다면, 그 임대차가 끝나는 날까지는 연장이 됩니다. 산 사람이 들어가 살고 싶어도 세입자 계약 때문에 못 들어간 경우를 구제하는 장치입니다. 둘째, 세입자가 나가면 들어갈 계획인데 날짜가 맞지 않는 경우에는 6개월 안에서 짧게 연장할 수 있습니다.</p>
  <p>누가 가장 급한지 따져 보면, 내년 1월에서 6월 사이에 전세 만기가 오는 1주택자입니다. 연장 심사는 보통 만기 한두 달 전부터 시작합니다. 1월 만기라면 이번 달이 사실상 마지막 상담 기회입니다. 갱신청구권으로 2년을 더 살 계획이라도 대출 연장이 안 되면 보증금을 따로 마련해야 하니, 계약보다 대출을 먼저 확인하는 게 순서입니다.</p>

  <h3>전세대출 4억이면 얼마나 달라지나요?</h3>
  <p>보증비율이 바뀌는 효과를 숫자로 보면 이렇습니다. 수도권에서 1주택자가 전세대출 4억원을 받는다고 해 보겠습니다. 지금은 보증비율 80%라 보증기관이 3억2천만원을 책임지고, 은행이 떠안는 몫은 8천만원입니다.</p>
  <div class="chart" data-img="카드뉴스 5번 · 전세대출 4억이면 은행 몫이 4천만원 늘어난다">
    <h3>수도권 1주택자 전세대출 4억원 예시 (원)</h3>
    <div class="bar"><label>보증 몫 · 지금 80%</label>
      <div class="rail"><div class="fill gray" style="width:100%">3억2천만</div></div></div>
    <div class="bar"><label>보증 몫 · 1월 70%</label>
      <div class="rail"><div class="fill" style="width:87.5%">2억8천만</div></div></div>
    <div class="bar"><label>은행 몫 · 1월 70%</label>
      <div class="rail"><div class="fill" style="width:37.5%"></div><span class="railval">1억2천만</span></div></div>
    <div class="bar"><label>은행 몫 · 지금 80%</label>
      <div class="rail"><div class="fill gray" style="width:25%"></div><span class="railval">8천만</span></div></div>
    <p class="cap">대출 4억원에 보증비율 80%와 70%를 곱한 단순 계산입니다. 실제 금리·한도는 은행과 보증 상품에 따라 다릅니다. 막대 길이는 최댓값 3억2천만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>1월부터 보증비율이 70%가 되면 보증 몫은 2억8천만원으로 줄고, 은행 몫은 1억2천만원으로 늘어납니다. 은행이 보증 없이 감당하는 돈이 4천만원, 비율로는 50% 늘어나는 셈입니다. 은행이 이 늘어난 위험을 금리에 얹을지, 한도를 줄여 맞출지는 각자 판단이라 지금 단정하기는 어렵습니다.</p>
  <p>비교하자면 무주택자는 보증비율이 그대로라 같은 4억원을 빌려도 이런 변화가 없습니다. 같은 단지, 같은 보증금이라도 집이 한 채 있느냐 없느냐에 따라 대출 조건이 갈리게 됩니다. 1주택자라면 1월 이후 상담에서 금리가 지금과 같은지 꼭 비교해 보는 게 좋습니다.</p>

  <h3>한 번이라도 살았던 집이면 괜찮나요?</h3>
  <p>괜찮습니다. 보도에 따르면 본인이나 배우자가 그 집에 한 번이라도 실거주한 이력이 있으면 이번 제한에서 빠집니다. 예를 들어 신혼 때 2년 살다가 직장 때문에 서울 다른 곳으로 전세를 얻어 나간 경우는 대상이 아닙니다. 투기 목적이 아니라 생활 때문에 옮긴 것으로 보는 것입니다.</p>
  <p>실거주를 무엇으로 확인하는지는 아직 세부 기준이 다듬어지는 중입니다. 주소 등록 이력을 본다는 보도가 있으니, 해당 기간 주민등록초본을 미리 떼어 두면 상담이 빨라집니다. 직장이나 자녀 교육, 질병처럼 어쩔 수 없이 살지 못한 사정이 있다면 금융회사 여신심사위원회가 불가피하다고 인정하는 경우 신규 대출과 연장이 가능합니다. 다만 이건 은행이 사안별로 판단하는 예외라 미리 장담할 수는 없습니다.</p>
  <p>청년에게는 반대로 문이 넓어진 부분도 있습니다. 같은 대책에서 청년 특례 전세대출 보증 대상 나이가 만 34세 이하에서 만 39세 이하로 넓어졌습니다. 이 완화는 비거주 1주택자 제한과 별개이니, 무주택 청년이라면 해당하는지 따로 확인해 볼 만합니다.</p>

  <h3>비거주 1주택자 전세대출, 12월에 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 비거주 1주택자가 12월에 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="jsl-06-check.png" src="../images/cards/report/jsl-06-check.png" alt="체크포인트 카드 · 1. 세 조건이 겹치는지, 2. 전세 만기가 언제인지, 3. 실거주 이력 서류" loading="lazy" width="1080" height="1080">
    <figcaption>비거주 1주택자 전세대출 제한 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>세 조건이 겹치는지</strong>. 수도권·규제지역 아파트, 세를 줬는지, 부부 모두 산 적이 없는지 봅니다.</li>
    <li><strong>전세 만기가 언제인지</strong>. 2027년 상반기 만기라면 이번 달 안에 은행 연장 상담을 받습니다.</li>
    <li><strong>실거주 이력 서류</strong>. 산 적이 있다면 그 기간 주민등록초본을 준비해 둡니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>비거주 1주택자 전세대출</strong>은 2027년 1월 1일부터 원칙적으로 막힙니다. 수도권·규제지역 아파트 한 채를 세 주고 부부 모두 한 번도 살지 않은 경우가 대상이고, 새 대출과 만기 연장이 함께 제한됩니다. <span class="mark">한 번이라도 살았던 이력이 있거나 임대차를 넘겨받아 산 경우는 예외가 있습니다.</span> 비거주 조건과 무관한 1주택자도 보증비율이 80%에서 70%로 낮아지니, 내년 상반기에 전세 만기가 온다면 이번 달 안에 은행 상담부터 받아 두면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 금융 자문이 아닙니다. 대상 조건과 예외는 금융위원회 발표 보도 기준이며 보증기관 내규 개정 과정에서 세부 기준이 달라질 수 있습니다. 영향권 건수·잔액은 보도 수치이고, 4억원 예시는 보증비율만 곱한 단순 계산입니다. 개인별 대출 가능 여부와 한도·금리는 거래 은행과 보증기관(HUG·HF·SGI서울보증)에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 금융위원회 부동산 시장 안정을 위한 금융 종합대책(2026-08-13) · 한국경제·헤럴드경제·뉴데일리·MTN 8·13 대책 보도(2026-08-13) · 헤럴드경제 8·13 대책 일문일답 · 정책브리핑(korea.kr)<br>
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
for v, h in ((80, 76.4), (70, 66.9)):
    assert round(v / 90 * 86, 1) == h
for v, h in ((80, 88.9), (70, 77.8)):
    assert round(v / 90 * 100, 1) == h
for v, h in ((2.8, 87.5), (1.2, 37.5), (0.8, 25.0)):
    assert round(v / 3.2 * 100, 1) == h
assert round(4 * 0.8, 2) == 3.2 and round(4 * 0.7, 2) == 2.8
assert round(93000 / 6) == 15500
KW = "비거주 1주택자 전세대출"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 2)[2].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
