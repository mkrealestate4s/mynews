# -*- coding: utf-8 -*-
"""리포트 #156 (2026-12-11 금 데일리) 주담대 위험가중치 최대 4배, 내 대출 한도가 바로 줄진 않습니다. #155 를 복제해 교체한다.

메인 검색어: 주담대 위험가중치
틀: 해설형 (금요일 주의형). 소제목마다 첫 줄 결론.
핫이슈 훑기: 고위험 주담대 자본규제 강화(12/10 금융위, 아시아경제·서울경제·파이낸셜뉴스·뉴스1·한국경제·이데일리) → 오늘 씀.
  반포124 공고 12/17 예정 → 특공 D-1 에 씀 · 청량리 하이루체 줍줍(12/2) 지난 건.
중복 확인: 최근 7편(압구정 거래·여의도·청약 묶음·목동8단지·토허·세종) 중 대출 규제 글 없음. #146(12/2)은 보증비율 글.

수치와 검산
  사건일과 오늘의 간격: 금융위 발표 12/10 → 1일.
  위험가중치(RW) 배수: 대출 4억 초과·DSR 35% 초과 3배(현행 2배) · 집값 25억 초과·LTV 40% 초과 4배
    · 15억 초과~25억·LTV 40% 초과 3배 · 15억 이하·LTV 60% 초과 2배(기존과 같음) · 3주택 이상 2.5배(신규만)
  대상: 내부등급법 은행 · 대출액·DSR, 집값·LTV 기준은 기존 잔액에도 · 3주택 기준은 신규만
  영향: 은행권 CET1 평균 0.03%p 하락 추산
  시행: 은행업 감독업무 시행세칙 개정 → 2027년 1분기 업무보고서부터
  차주: 한도·금리는 기존 규정·약정 (은행이 취급을 줄이거나 심사를 보수적으로 할 수 있음)
  예시(아시아경제): 4억5,000만원·DSR 36% 해당 · DSR 35% 이하 해당 없음
  지방 주담대 스트레스 DSR 2단계 내년 상반기까지 유지
  예시 계산(내 계산, 가정 금리 4%·30년 원리금균등·다른 대출 없음):
    4억 월 190만9,661 연 2,291만 → DSR 35% 경계 연소득 6,547만
    5억 월 238만7,076 연 2,864만 → 8,184만 · 6억 연 3,437만 → 9,821만 · 8억 연 4,583만 → 1억3,095만
  대시보드 세로 (4 → 86): 2 43.0 · 2.5 53.8 · 3 64.5
  카드3 (13,095 → 100): 6,547 50.0 · 8,184 62.5 · 9,821 75.0

단정하지 않은 것
  · "14억 아파트 주담대 1억 이상 줄어" 는 보도 제목이고 계산 근거를 못 봤다 → 쓰지 않는다
  · 은행별 실제 한도·금리 변화: 은행이 정한다 → 확인 안내
  · 은행이 쓰는 DSR 계산(스트레스 금리 포함 여부): 확인 못 함 → 예시 계산은 단순 가정임을 밝힌다
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-10-sejong-elsujain.html"
SLUG, PRE = "2026-12-11-mortgage-riskweight", "mrw"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 156, "2026-12-11"
PREV_SLUG = "sejong-elsujain"
BANNED = ["수자인", "sjl-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "주담대 위험가중치 최대 4배, 내 한도가 바로 줄진 않습니다"
DESC = ("주담대 위험가중치가 최대 4배로 오릅니다. 대출 4억원·DSR 35%를 함께 넘으면 3배, 25억원 넘는 집에 LTV 40%를 넘으면 4배입니다. "
        "은행 자본을 계산하는 기준이라 내 대출 한도와 금리가 바로 바뀌지는 않습니다. 무엇이 바뀌고 무엇이 그대로인지 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="대출 4억·DSR 35% 넘으면 3배, 25억 초과·LTV 40% 넘으면 4배. 2027년 1분기부터 은행 자본 계산에 적용.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">주담대 위험가중치 최대 4배,<br>내 한도가 바로 줄진 않습니다</h1>
  <p class="sub"><strong>주담대 위험가중치</strong>가 최대 4배로 오릅니다. 은행이 쌓아야 할 자본을 계산하는 기준입니다. <span class="mark">내 대출 한도와 금리는 지금 규정과 약정 그대로지만, 은행이 고액 대출을 덜 내줄 수는 있습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 가장 높은 배수</div><div class="kw">4배</div>
      <p>집값 25억 초과에 <strong>LTV 40% 초과</strong>.</p></div>
    <div class="kcard"><div class="hot">대출 4억·DSR 35%</div><div class="kw">2배 → 3배</div>
      <p>두 조건을 <strong>함께 넘을 때</strong>.</p></div>
    <div class="kcard"><div class="hot">적용 시점</div><div class="kw">2027년 1분기</div>
      <p>은행 <strong>업무보고서부터</strong>.</p></div>
    <div class="kcard"><div class="hot">은행 자본비율</div><div class="kw">−0.03%p</div>
      <p>보통주자본비율 <strong>평균 추산</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>주담대 위험가중치 적용 배수 (배)</h3>
    <span class="badge">2027년 1분기부터</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:43%">2</div><div class="barv" style="--h:43%"></div></div>
      <div class="col dim"><div class="v" style="--h:53.8%">2.5</div><div class="barv" style="--h:53.8%"></div></div>
      <div class="col dim"><div class="v" style="--h:64.5%">3</div><div class="barv" style="--h:64.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:64.5%">3</div><div class="barv" style="--h:64.5%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">4</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>15억 이하</span><span>3주택+</span><span>4억·DSR</span><span>15~25억</span><span>25억 초과</span></div>
    <p class="cap">금융위원회 2026년 12월 10일 발표(아시아경제·파이낸셜뉴스·뉴스1 보도) 기준입니다. 15억 이하는 LTV 60% 초과, 15~25억·25억 초과는 LTV 40% 초과, 4억·DSR은 대출 4억원과 DSR 35%를 함께 넘는 경우입니다. 막대 길이는 최댓값 4배를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 주담대 위험가중치 최대 4배, 내 한도가 바로 줄진 않습니다"),
    ("02-rule", "이런 주담대가 고위험으로 묶인다"),
    ("03-income", "5억 빌리면 연소득 8,184만원이 경계선"),
    ("04-limit", "내 대출 한도·금리는 그대로"),
    ("05-next", "언제부터, 무엇이 남았나"),
    ("06-check", "주담대 받기 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="주담대 위험가중치,주담대 규제,고위험 주담대,주택담보대출,DSR 35%,LTV,은행 자본규제,금융위원회,고가주택 대출,대출 한도">
  <h2>주담대 위험가중치 최대 4배, 내 한도가 바로 줄진 않습니다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 주담대 위험가중치 최대 4배, 내 한도가 바로 줄진 않습니다"></span>

  <p><strong>3줄 요약</strong><br>주담대 위험가중치가 대출 4억원·DSR 35%를 함께 넘으면 3배, 25억원 넘는 집에 LTV 40%를 넘으면 4배로 오릅니다.<br>은행이 쌓아야 할 자본을 계산하는 기준이고, 2027년 1분기 업무보고서부터 적용됩니다.<br>내 대출 한도와 금리는 지금 규정과 약정대로 정해지지만, 은행이 고액·고DSR 대출을 덜 내주거나 심사를 깐깐하게 할 수는 있습니다.</p>

  <p>주담대 위험가중치를 높이는 방안이 10일 나왔습니다. 금융위원회가 8·13 부동산 대책의 후속으로 내놓은 은행 자본규제 강화안입니다. 같은 날 "14억 아파트 주담대 1억 이상 줄어든다", "실수요자 주담대도 고위험 대출"이라는 제목의 기사가 줄줄이 나왔습니다. <span class="mark">하지만 이번에 바뀌는 건 은행이 자기 장부에서 계산하는 숫자이고, 내 대출 한도를 정하는 규정이 아닙니다.</span> 무엇이 실제로 바뀌고 무엇이 그대로인지 나눠 보면 걱정할 사람과 안 해도 될 사람이 갈립니다.</p>

  <h3>주담대 위험가중치, 어떤 대출이 고위험인가</h3>
  <div class="chart" data-img="카드뉴스 2번 · 이런 주담대가 고위험으로 묶인다">
    <h3>고위험 주담대 기준과 위험가중치 배수</h3>
    <h4>대출 4억원 초과 + DSR 35% 초과</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">3배</span>
      <span class="desc">지금 2배에서 올라간다.</span></div>
    <h4>집값 25억원 초과 + LTV 40% 초과</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">4배</span>
      <span class="desc">가장 높은 배수.</span></div>
    <h4>집값 15억~25억원 + LTV 40% 초과</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3배</span>
      <span class="desc">15억 이하는 LTV 60% 초과 때 2배 그대로.</span></div>
    <h4>3주택 이상 보유자</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2.5배</span>
      <span class="desc">신규 대출에만 적용.</span></div>
    <p class="cap">금융위원회 2026년 12월 10일 발표(아시아경제·파이낸셜뉴스·뉴스1 보도) 기준입니다. 내부등급법을 쓰는 은행이 대상입니다.</p>
  </div>
  <p>결론부터 말하면 기준은 두 갈래입니다. 하나는 사람 쪽 기준으로, 대출액이 4억원을 넘고 DSR(연소득 대비 모든 대출 원리금 비율)이 35%를 넘으면 위험가중치를 3배로 매깁니다. 지금은 2배입니다. 다른 하나는 집 쪽 기준으로, 25억원 넘는 집에 LTV 40%를 넘게 빌리면 4배, 15억원 넘고 25억원 이하인 집에 LTV 40%를 넘으면 3배입니다.</p>
  <p>15억원 이하 집은 LTV 60%를 넘을 때 2배로, 지금과 같습니다. 여기에 3주택 이상 보유자의 대출에는 2.5배가 붙습니다. 대출액·DSR 기준과 집값·LTV 기준은 이미 나가 있는 대출 잔액에도 적용되고, 3주택 기준만 새로 나가는 대출에 적용됩니다. 기존 차주의 주택 수를 은행이 다 파악하기 어렵다는 이유입니다.</p>
  <p>헷갈리기 쉬운 점은 두 조건을 함께 넘어야 한다는 부분입니다. 4억5,000만원을 빌렸어도 DSR이 35% 이하면 이 기준에 들지 않습니다. 같은 금액에 DSR이 36%면 들어갑니다. 대출이 크다는 것만으로, 또는 DSR이 높다는 것만으로 고위험이 되는 게 아닙니다.</p>
  <p>집 쪽 기준도 금액으로 바꿔 보면 감이 옵니다. 30억원짜리 집이라면 LTV 40%는 12억원이라 이보다 많이 빌린 대출이 4배 대상입니다. 20억원짜리 집은 8억원이 선이고, 이를 넘으면 3배입니다. 15억원짜리 집은 LTV 60%인 9억원을 넘을 때 지금처럼 2배가 붙습니다. 비싼 집일수록 낮은 비율에서 선이 그어진다는 점이 이번 안의 뼈대입니다.</p>

  <h3>대출 4억·DSR 35%, 연소득으로 따지면</h3>
  <div class="chart" data-img="카드뉴스 3번 · 5억 빌리면 연소득 8,184만원이 경계선">
    <h3>DSR 35%가 되는 연소득 (만원, 예시 계산)</h3>
    <div class="bar"><label>4억 대출</label>
      <div class="rail"><div class="fill gray" style="width:50%">6,547</div></div></div>
    <div class="bar"><label>5억 대출</label>
      <div class="rail"><div class="fill" style="width:62.5%">8,184</div></div></div>
    <div class="bar"><label>6억 대출</label>
      <div class="rail"><div class="fill gray" style="width:75%">9,821</div></div></div>
    <div class="bar"><label>8억 대출</label>
      <div class="rail"><div class="fill gray" style="width:100%">13,095</div></div></div>
    <p class="cap">금리 연 4%, 30년 원리금균등상환, 다른 대출이 없다고 가정한 단순 계산입니다. 은행이 실제로 쓰는 DSR은 금리·만기·다른 대출에 따라 달라집니다. 막대 길이는 최댓값 1억3,095만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>숫자로 감을 잡아 보면 이렇습니다. 금리 연 4%, 30년 원리금균등으로 4억원을 빌리면 한 달 상환액이 약 191만원, 1년이면 약 2,292만원입니다. 이 돈이 연소득의 35%가 되는 선은 6,547만원입니다. 다른 대출이 없다면 연소득이 이보다 낮은 사람이 4억원을 넘게 빌릴 때 고DSR 쪽에 걸리기 쉽습니다.</p>
  <p>5억원이면 연 상환액이 약 2,864만원이라 경계선이 8,184만원으로 올라갑니다. 6억원은 9,821만원, 8억원은 1억3,095만원입니다. 맞벌이 부부가 합산 소득으로 5억원을 빌리는 경우를 떠올리면, 이번 기준이 고소득자만의 이야기가 아니라는 게 보입니다. 한국경제가 "실수요자 주담대도 고위험 대출"이라고 쓴 이유가 여기 있습니다.</p>
  <p>다만 이 계산은 신용대출·자동차 할부 같은 다른 빚을 0으로 놓은 값입니다. 다른 대출이 있으면 DSR은 그만큼 올라가 경계선을 더 쉽게 넘습니다. 내 DSR이 실제로 몇 %인지는 은행 대출 상담에서 받는 숫자가 정답입니다.</p>
  <p>예를 하나 더 들어 보면, 부부 합산 연소득이 9,000만원인 집이 같은 조건으로 5억원을 빌리면 DSR은 약 31.8%라 기준 아래입니다. 6억원으로 늘리면 약 38.2%가 돼 대출 4억원과 DSR 35%를 둘 다 넘습니다. 빌리는 돈을 1억원 줄이느냐 마느냐로 은행이 보는 대출의 성격이 바뀌는 셈입니다.</p>

  <h3>주담대 위험가중치가 올라도 한도·금리는 그대로</h3>
  <div class="chart" data-img="카드뉴스 4번 · 내 대출 한도·금리는 그대로">
    <h3>바뀌는 것과 그대로인 것</h3>
    <h4>내 대출 한도·금리</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">그대로</span>
      <span class="desc">기존 규정과 약정에 따라 정해진다.</span></div>
    <h4>은행 장부</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">자본 더</span>
      <span class="desc">같은 대출에 쌓아야 할 자본이 늘어난다.</span></div>
    <h4>은행 창구</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">깐깐</span>
      <span class="desc">고위험 대출 취급을 줄이거나 심사를 보수적으로 할 수 있다.</span></div>
    <p class="cap">금융위원회 설명(아시아경제 2026년 12월 10일 보도) 기준입니다. 은행별 대출 조건 변화는 각 은행에 확인하십시오.</p>
  </div>
  <p>이번 규제의 이름이 주담대 규제처럼 들려도, 대상은 은행입니다. 위험가중치는 은행이 빌려준 돈마다 얼마나 위험한지 점수를 매겨 그만큼 자본을 쌓게 하는 장치입니다. 금융위도 대출액 4억원과 DSR 35%는 은행에 적용하는 자본규제 기준이고, 차주의 대출 한도와 금리는 기존 규정과 약정에 따라 정해진다고 밝혔습니다.</p>
  <p>그래서 이미 대출을 받아 갚고 있는 사람은 금리나 상환 조건이 이 발표로 바뀌지 않습니다. 기존 잔액에도 적용된다는 말은 은행이 그 대출에 쌓는 자본을 다시 계산한다는 뜻이지, 차주에게 돈을 더 갚으라는 뜻이 아닙니다. 금융당국은 은행권 보통주자본비율이 평균 0.03%포인트 낮아질 것으로 봤습니다.</p>
  <p>변수는 은행의 반응입니다. 같은 대출을 내주는데 쌓아야 할 자본이 1.5배로 늘면, 은행은 그런 대출을 덜 내주거나 심사를 깐깐하게 할 유인이 생깁니다. 금융위도 이 가능성을 열어 뒀습니다. 내년에 4억원 넘게 빌릴 계획이라면 한도 숫자보다 은행이 실제로 얼마를 승인하느냐가 달라질 수 있다는 점을 염두에 둬야 합니다.</p>
  <p>보도 제목의 "14억 아파트 1억 이상 줄어든다"는 숫자는 어떤 계산에서 나왔는지 확인하지 못했습니다. 정부가 차주 한도를 줄인다고 발표한 것은 아니니, 이 숫자를 내 한도로 읽지 않는 게 맞습니다.</p>
  <p>자주 헷갈리는 게 스트레스 DSR과의 차이입니다. 스트레스 DSR은 대출 한도를 계산할 때 금리를 일부러 높여 잡아 빌릴 수 있는 돈 자체를 줄이는 장치라, 차주에게 바로 닿습니다. 위험가중치는 이미 정해진 한도 안에서 은행이 그 대출을 장부에 얼마나 무겁게 적느냐의 문제입니다. 이름이 비슷하게 들려도 작동하는 자리가 다릅니다.</p>

  <h3>언제부터 적용되고, 무엇이 남았나</h3>
  <div class="chart" data-img="카드뉴스 5번 · 언제부터, 무엇이 남았나">
    <h3>주담대 위험가중치 강화 일정</h3>
    <h4>2026년 12월 10일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">발표</span>
      <span class="desc">8·13 부동산 대책 후속.</span></div>
    <h4>그다음</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">세칙 개정</span>
      <span class="desc">은행업 감독업무 시행세칙을 고친다.</span></div>
    <h4>2027년 1분기</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">적용</span>
      <span class="desc">은행 업무보고서부터 새 기준으로 계산.</span></div>
    <p class="cap">금융위원회·금융감독원 발표(파이낸셜뉴스·아시아경제 2026년 12월 10일 보도) 기준입니다. 세칙 개정일은 따로 공지됩니다.</p>
  </div>
  <p>적용은 내년부터입니다. 금융위와 금융감독원은 은행업 감독업무 시행세칙을 고친 뒤, 2027년 1분기 은행 업무보고서부터 바뀐 기준으로 위험가중자산과 자본비율을 계산하게 할 계획입니다. 은행이 대출 정책을 바꾼다면 그 전후로 움직일 가능성이 큽니다.</p>
  <p>지방 주담대는 따로 봐야 합니다. 같은 발표에서 지방 주담대에 적용하는 스트레스 DSR 2단계를 내년 상반기까지 유지하기로 했습니다. 지방에서 집을 사려는 사람은 당분간 지금 한도 계산이 이어진다고 보면 됩니다.</p>
  <p>다음에 볼 날짜는 세칙 개정 공지와 은행들의 내년 가계대출 운용 계획입니다. 연초에 은행별 주담대 상품 조건이 새로 나오면 고액 대출 심사 기준이 실제로 바뀌었는지 그때 확인할 수 있습니다.</p>
  <p>지금 대출을 알아보는 사람이라면, 연내에 받든 내년에 받든 규정상 한도 계산은 같습니다. 다만 은행이 1분기 자본 계산을 앞두고 고액·고DSR 대출을 미리 줄일 수 있으니, 실행 날짜가 정해져 있다면 지금 받을 수 있는 승인 금액을 두세 곳에서 미리 받아 두는 게 안전합니다.</p>

  <h3>주담대 받기 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 주담대 받기 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="mrw-06-check.png" src="../images/cards/report/mrw-06-check.png" alt="체크포인트 카드 · 1. 내 DSR, 2. 대출 4억원 넘는지, 3. 은행별 승인 조건" loading="lazy" width="1080" height="1080">
    <figcaption>주담대 상담 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>내 DSR</strong>. 다른 대출까지 넣은 실제 DSR이 35%를 넘는지 은행 상담에서 확인합니다.</li>
    <li><strong>대출 4억원 넘는지</strong>. 4억원 아래로 맞출 수 있으면 고위험 기준을 피합니다.</li>
    <li><strong>은행별 승인 조건</strong>. 한도 규정이 같아도 은행마다 고액 대출 심사가 달라질 수 있습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>주담대 위험가중치</strong>는 대출 4억원·DSR 35%를 함께 넘으면 2배에서 3배로, 25억원 넘는 집에 LTV 40%를 넘으면 4배로 오릅니다. 2027년 1분기부터 은행 자본 계산에 쓰입니다. <span class="mark">내 대출 한도와 금리를 바로 줄이는 규정은 아닙니다.</span> 다만 은행이 고액·고DSR 대출을 덜 내줄 수 있으니, 내년에 4억원 넘게 빌릴 계획이라면 내 DSR부터 확인해 두는 게 좋습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 위험가중치 기준은 금융위원회 2026년 12월 10일 발표 보도 기준이며 세부 조건은 금융위 보도자료와 시행세칙을 따르십시오. 연소득 경계선은 금리 연 4%·30년 원리금균등·다른 대출 없음을 가정한 예시 계산입니다. 실제 대출 한도·금리·DSR은 은행 상담으로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 금융위원회 고위험 주담대 자본규제 강화 발표(2026-12-10) · 아시아경제 · 파이낸셜뉴스 · 뉴스1 · 서울경제 · 한국경제 · 이데일리(2026-12-10)<br>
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
for v, h in ((2, 43.0), (2.5, 53.8), (3, 64.5)):
    assert round(v / 4 * 86, 1) == h
for v, h in ((6547, 50.0), (8184, 62.5), (9821, 75.0)):
    assert round(v / 13095 * 100, 1) == h
KW = "주담대 위험가중치"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert round(28644918/9e7*100,1)==31.8 and round(34373901/9e7*100,1)==38.2
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
