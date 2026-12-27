# -*- coding: utf-8 -*-
"""리포트 #173 (2026-12-28 월) 신생아 특례대출 1월 1일 순자산 기준 상향. #172를 복제해 교체한다.

메인 검색어: 신생아 특례대출
요일 종류: 월요일 청약 일정 묶음 대신 제도 Q&A형 (검색량 규칙이 요일 표보다 먼저).
핫이슈 훑기: 반포124 특공 1/4·1순위 1/5(뉴시스·MTN 12/24) → #169 2주 규칙, 1/3 D-1 에 씀.
정책 공지: 국토부 공실 공적임대 입주 기준 완화(12/23)는 #170 · 새 공고 없음.
검색량: 디에이치 반포124 171.5 · 신생아 특례대출 113.9 · 디딤돌대출 85.7 · 미리내집 80.5 · GTX 76.9 · 전세대출 54
  → 반포124는 1/3(특공 D-1), 미리내집은 #166(12/21)·접수 D-1(1/3). 다음 신생아 특례대출 선택
  (새 사실: 2027-01-01 신규 접수분부터 순자산 기준 상향, 주택도시기금 공지 12/15 · 국제뉴스 보도).

수치와 검산
  사건일과 오늘의 간격: 기금 공지 12/15 → 13일. 시행일 2027-01-01 → 4일 뒤(첫 영업일 1/4 월).
  디딤돌(구입) 순자산 5억1,100만 → 5억3,900만 (+2,800만) · 버팀목(전세) 3억4,500만 → 3억7,400만 (+2,900만)
  12/31까지 접수는 종전 기준 · 근거: 통계청 2026 가계금융복지조사(12/3)
  한도 디딤돌 4억 · 버팀목 2억4,000만 · 금리 디딤돌 연 1.80~4.50% · 버팀목 연 1.30~4.30% (보도)
  예시 5억2,000만: 12월 900만 초과 · 1월 1,900만 여유 / 3억6,000만: 12월 1,500만 초과 · 1월 1,400만 여유
  3억 × 1.8% = 540만/년 = 월 45만 · 3억 × 3.0% = 900만/년 = 월 75만 (이자만, 가정)
  대시보드 세로 (5.39 → 86): 81.5 86 55 59.7 · 카드2 가로 (5억3,900 → 100): 94.8 100 64 69.4

단정하지 않은 것
  · 소득 요건 금액(보도마다 다름) · 일반 디딤돌·버팀목 순자산 기준 변경 여부 · 2028년 이후 연장 여부 · 기금 공지 원문(못 읽음, 보도 인용)
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-27-sh-happy-house.html"
SLUG, PRE = "2026-12-28-newborn-loan", "nb28"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 173, "2026-12-28"
PREV_SLUG = "sh-happy-house"
BANNED = ["행복주택", "hh27", "486가구"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "신생아 특례대출, 1월부터 순자산 5억3,900만원"
DESC = ("신생아 특례대출 순자산 기준이 2027년 1월 1일 신규 접수분부터 오릅니다. 구입자금(디딤돌)은 5억1,100만원에서 5억3,900만원, "
        "전세자금(버팀목)은 3억4,500만원에서 3억7,400만원입니다. 12월 31일까지 접수하면 종전 기준으로 심사합니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="디딤돌 순자산 5억1,100만 → 5억3,900만원, 버팀목 3억4,500만 → 3억7,400만원. 1월 1일 신규 접수분부터, 영업점은 1월 4일부터. 12월 접수는 종전 기준.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">신생아 특례대출,<br>1월부터 순자산 5억3,900만원</h1>
  <p class="sub"><strong>신생아 특례대출</strong> 순자산 기준이 <strong>1월 1일 신규 접수분</strong>부터 오릅니다. <span class="mark">12월에 넣으면 옛 기준, 1월에 넣으면 새 기준입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 디딤돌 순자산</div><div class="kw">5억3,900만</div>
      <p>종전 5억1,100만, <strong>+2,800만</strong>.</p></div>
    <div class="kcard"><div class="hot">버팀목 순자산</div><div class="kw">3억7,400만</div>
      <p>종전 3억4,500만, <strong>+2,900만</strong>.</p></div>
    <div class="kcard"><div class="hot">적용</div><div class="kw">1월 1일</div>
      <p>신규 접수분, 영업점은 <strong>1월 4일</strong>.</p></div>
    <div class="kcard"><div class="hot">최대 한도</div><div class="kw">4억원</div>
      <p>디딤돌 기준, 버팀목 <strong>2억4,000만</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>신생아 특례대출 순자산 상한 (억원)</h3>
    <span class="badge">2027년 1월 1일 접수분부터</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:81.5%">5.11</div><div class="barv" style="--h:81.5%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">5.39</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:55%">3.45</div><div class="barv" style="--h:55%"></div></div>
      <div class="col"><div class="v gtx" style="--h:59.7%">3.74</div><div class="barv" style="--h:59.7%"></div></div>
    </div>
    <div class="collbl"><span>디딤돌 지금</span><span>디딤돌 1월</span><span>버팀목 지금</span><span>버팀목 1월</span></div>
    <p class="cap">주택도시기금 공지(2026년 12월 15일)를 전한 국제뉴스 보도 기준입니다. 디딤돌은 구입자금, 버팀목은 전세자금 대출입니다. 막대 길이는 5억3,900만원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 신생아 특례대출, 1월부터 순자산 5억3,900만원"),
    ("02-asset", "순자산 기준 이만큼 오른다"),
    ("03-timing", "12월 접수 vs 1월 접수"),
    ("04-limit", "한도와 금리는 그대로"),
    ("05-same", "바뀌지 않는 조건"),
    ("06-check", "신생아 특례대출 신청 전 3가지"),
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

ARTICLE = '''<article data-tags="신생아 특례대출,신생아 특례 디딤돌,신생아 특례 버팀목,디딤돌대출,버팀목 전세대출,순자산 기준,주택도시기금,정책대출,2027 달라지는 제도,신혼부부 대출">
  <h2>신생아 특례대출, 1월부터 순자산 5억3,900만원</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 신생아 특례대출, 1월부터 순자산 5억3,900만원"></span>

  <p><strong>3줄 요약</strong><br>신생아 특례대출의 순자산 기준이 2027년 1월 1일 이후 신규 접수분부터 오릅니다.<br>구입자금인 신생아 특례 디딤돌은 5억1,100만원에서 5억3,900만원으로, 전세자금인 신생아 특례 버팀목은 3억4,500만원에서 3억7,400만원으로 바뀝니다.<br>12월 31일까지 접수한 건은 종전 기준으로 심사하므로, 기준선 근처에 있는 가구는 접수 날짜를 1월로 잡는 편이 유리할 수 있습니다.</p>

  <p>신생아 특례대출 문턱이 새해 첫날 조금 낮아집니다. 주택도시기금은 12월 15일 공지에서 신생아 특례 구입자금과 전세자금 대출의 순자산 상한을 올린다고 밝혔고, 새 기준은 1월 1일 이후 신규 접수분부터 적용됩니다. 통계청이 12월 3일 발표한 2026년 가계금융복지조사 결과를 반영한 조정이라고 전해졌습니다. <span class="mark">소득과 주택 요건은 그대로이고, 바뀌는 것은 자산 기준 하나입니다.</span> 검색창에 많이 치는 질문 다섯 가지로 정리했습니다.</p>

  <h3>신생아 특례대출 순자산 기준, 얼마나 올라요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 순자산 기준 이만큼 오른다">
    <h3>순자산 상한, 지금과 1월</h3>
    <div class="bar"><label>디딤돌(구입) 1월부터</label>
      <div class="rail"><div class="fill" style="width:100%">5억3,900만원</div></div></div>
    <div class="bar"><label>디딤돌(구입) 지금</label>
      <div class="rail"><div class="fill gray" style="width:94.8%">5억1,100만원</div></div></div>
    <div class="bar"><label>버팀목(전세) 1월부터</label>
      <div class="rail"><div class="fill" style="width:69.4%">3억7,400만원</div></div></div>
    <div class="bar"><label>버팀목(전세) 지금</label>
      <div class="rail"><div class="fill gray" style="width:64%">3억4,500만원</div></div></div>
    <p class="cap">주택도시기금 공지(2026년 12월 15일)를 전한 국제뉴스 보도 기준입니다. 막대 길이는 5억3,900만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>구입자금은 2,800만원, 전세자금은 2,900만원 오릅니다. 신생아 특례 디딤돌의 순자산 상한은 5억1,100만원에서 5억3,900만원으로, 신생아 특례 버팀목은 3억4,500만원에서 3억7,400만원으로 바뀝니다. 비율로 보면 디딤돌은 약 5.5%, 버팀목은 약 8.4% 올라 전세자금 쪽 폭이 조금 더 큽니다.</p>
  <p>이 숫자가 중요한 건 순자산이 1원만 넘어도 대출 자체가 안 되기 때문입니다. 한도가 줄어드는 게 아니라 아예 대상에서 빠집니다. 그래서 그동안 예금이나 자동차, 전세보증금 때문에 기준을 조금 넘겨 신생아 특례대출을 포기했던 가구라면 1월에 다시 따져 볼 만합니다. 특히 전세 보증금을 돌려받아 집을 사려는 가구는 보증금이 자산으로 잡혀 순자산이 생각보다 커지는 경우가 많습니다.</p>
  <p>왜 지금 오르냐면, 순자산 기준은 해마다 통계청 가계금융복지조사의 가구 자산 통계를 반영해 다시 정하기 때문입니다. 올해 조사에서 가구 자산이 늘어난 만큼 기준선도 따라 올라간 것입니다. 일반 디딤돌대출과 일반 버팀목대출의 순자산 기준도 같이 바뀌는지는 이번 보도에서 확인되지 않아, 일반 상품을 볼 사람은 주택도시기금 누리집 공지를 따로 봐야 합니다.</p>

  <h3>12월에 신청하면 안 되나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 12월 접수 vs 1월 접수">
    <h3>순자산 5억2,000만원 가구라면</h3>
    <h4>12월 31일까지 접수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">탈락</span>
      <span class="desc">종전 기준 5억1,100만원보다 900만원 많음.</span></div>
    <h4>1월 4일 이후 접수</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">대상</span>
      <span class="desc">새 기준 5억3,900만원보다 1,900만원 적음.</span></div>
    <p class="cap">디딤돌(구입자금) 기준 예시입니다. 1월 1일은 공휴일, 2~3일은 주말이라 은행 영업점 접수는 1월 4일 월요일부터입니다. 실제 순자산 산정은 취급 은행 심사에서 정해집니다.</p>
  </div>
  <p>순자산이 기준선 근처라면 1월 접수가 낫습니다. 12월 31일까지 접수한 건은 종전 기준으로 심사하고, 새 기준은 1월 1일 이후 신규 접수분부터 적용되기 때문입니다. 순자산 5억2,000만원인 가구가 디딤돌을 신청한다면 12월에 내면 종전 기준 5억1,100만원을 900만원 넘겨 탈락하지만, 1월에 내면 새 기준 5억3,900만원보다 1,900만원 적어 대상에 들 수 있습니다.</p>
  <p>전세자금도 같은 구조입니다. 순자산 3억6,000만원인 가구가 신생아 특례 버팀목을 신청하면 12월에는 종전 기준 3억4,500만원을 1,500만원 넘기지만, 1월에는 새 기준 3억7,400만원보다 1,400만원 적습니다. 반대로 순자산이 이미 종전 기준 아래인 가구는 기다릴 이유가 없습니다. 이사나 잔금 날짜가 12월에 잡혀 있다면 그대로 진행하면 됩니다.</p>
  <p>날짜도 하나 챙겨야 합니다. 2027년 1월 1일은 금요일 공휴일이고 2일과 3일은 주말이라, 은행 영업점에서 실제로 접수할 수 있는 첫날은 1월 4일 월요일입니다. 잔금일이 1월 초라면 대출 심사에 걸리는 기간을 감안해 은행과 일정부터 맞춰 두는 편이 안전합니다.</p>

  <h3>신생아 특례대출 한도와 금리는 그대로예요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 한도와 금리는 그대로">
    <h3>신생아 특례 한도·금리</h3>
    <h4>디딤돌(구입)</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">4억원</span>
      <span class="desc">연 1.80~4.50%.</span></div>
    <h4>버팀목(전세)</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2억4,000만</span>
      <span class="desc">연 1.30~4.30%.</span></div>
    <p class="cap">국제뉴스(2026년 12월) 보도 기준입니다. 실제 금리는 소득·만기·우대 조건에 따라 정해지며 취급 은행에서 확인해야 합니다.</p>
  </div>
  <p>보도된 내용으로는 한도와 금리는 바뀌지 않습니다. 신생아 특례 디딤돌은 최대 4억원, 금리는 연 1.80~4.50% 구간이고, 신생아 특례 버팀목은 최대 2억4,000만원, 금리는 연 1.30~4.30% 구간입니다. 같은 상품 안에서도 소득이 낮을수록, 만기가 짧을수록 금리가 낮게 매겨지는 구조라 구간의 어디에 들지는 사람마다 다릅니다.</p>
  <p>금리 차이가 얼마나 큰지 예를 들어 보면 이렇습니다. 디딤돌로 3억원을 빌렸을 때 연 1.8%라면 1년 이자는 540만원, 한 달 약 45만원입니다. 같은 3억원에 연 3.0%가 적용되면 1년 이자는 900만원, 한 달 약 75만원으로 늘어납니다. 원금 상환분은 뺀 이자만의 계산이라 실제 월 상환액은 이보다 큽니다. 시중은행 주택담보대출 금리와 견주면 여전히 낮은 편이라 자산 기준만 맞으면 먼저 따져 볼 상품입니다.</p>

  <h3>소득·출산 요건도 바뀌나요?</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 바뀌지 않는 조건"></span>
  <p>소득과 주택 요건은 그대로입니다. 이번에 바뀌는 것은 순자산 상한뿐이고, 출산 시점, 무주택 여부, 대상 주택 조건은 기존 기준을 따릅니다. 기본 조건은 대출 신청일 기준 2년 안에 아이를 낳았거나 입양한 무주택 가구라는 점입니다. 2년 안에 둘째를 낳으면 우대금리를 더 받는 구조도 그대로입니다.</p>
  <p>자주 헷갈리는 점은 소득 기준 금액입니다. 블로그와 기사마다 맞벌이 기준을 다르게 적고 있어 한 숫자를 믿고 판단하기 어렵습니다. 한때 2025~2027년 출산 가구의 소득 기준을 크게 올리겠다는 방안이 발표됐다가 정책대출 조이기 흐름 속에 접혔다는 보도도 있었습니다. 내 소득이 기준 안에 드는지는 주택도시기금 누리집의 자격 진단이나 취급 은행 상담으로 확인하는 것이 정확합니다.</p>
  <p>시기도 생각해 둘 만합니다. 신생아 특례대출은 2024년부터 2027년까지 한시로 운영되는 상품으로 알려져 있고, 그 뒤 연장 여부는 아직 정해지지 않았습니다. 2027년은 지금 구조로 신청할 수 있는 마지막 해일 수 있습니다. 올해 아이가 태어났고 내년에 집을 사거나 전세를 옮길 계획이라면, 새 기준이 적용되는 1월부터 자격을 다시 따져 보는 게 순서입니다.</p>

  <h3>순자산은 어떻게 계산해요?</h3>
  <p>순자산은 세대원 전체의 자산에서 부채를 뺀 금액입니다. 부부 중 한 사람만 신청해도 배우자와 세대원의 자산이 같이 들어갑니다. 부동산, 예금과 적금, 주식, 자동차, 전세보증금 같은 항목이 자산으로 잡히고, 대출 같은 빚은 부채로 빠집니다. 항목별로 어떤 값을 쓰는지는 기금 기준이 따로 있어 내가 생각한 금액과 은행 심사 금액이 다를 수 있습니다.</p>
  <p>그래서 기준선에서 몇백만원 차이인 가구일수록 직접 계산만 믿지 말고 은행에 먼저 물어보는 게 좋습니다. 예를 들어 전세보증금 3억원에 예금 1억원, 자동차 2,000만원이 있고 신용대출 1,000만원이 있다면, 단순 합으로는 순자산이 4억1,000만원입니다. 이 경우 디딤돌은 종전 기준으로도 넉넉하지만 버팀목은 새 기준 3억7,400만원을 넘습니다. 상품마다 기준이 달라 같은 가구라도 구입자금은 되고 전세자금은 안 되는 경우가 생깁니다.</p>
  <p>순자산을 따질 때 또 하나 헷갈리는 점은 기준 시점입니다. 대출을 신청하는 날의 자산과 부채로 보기 때문에, 신청 직전에 예금을 옮기거나 빚을 갚으면 숫자가 달라질 수 있습니다. 다만 은행은 서류로 확인한 값만 인정하니, 증빙이 없는 금액은 계산에 넣지 않는 편이 안전합니다.</p>

  <h3>신생아 특례대출 신청 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 신생아 특례대출 신청 전 3가지 (체크리스트)">
    <img class="card-art" data-file="nb28-06-check.png" src="../images/cards/report/nb28-06-check.png" alt="체크포인트 카드 · 1. 순자산 먼저 계산, 2. 접수일 12월 vs 1월, 3. 소득 기준은 은행에서" loading="lazy" width="1080" height="1080">
    <figcaption>신생아 특례대출 신청 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>순자산 먼저 계산</strong>. 세대원 전체 자산에서 부채를 뺍니다. 디딤돌 5억3,900만원, 버팀목 3억7,400만원(1월 기준)과 견줍니다.</li>
    <li><strong>접수일 12월 vs 1월</strong>. 종전 기준을 넘는다면 1월 4일 이후 접수가 유리합니다.</li>
    <li><strong>소득 기준은 은행에서</strong>. 글마다 금액이 다릅니다. 기금 자격 진단이나 취급 은행으로 확인합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>신생아 특례대출</strong> 순자산 기준이 2027년 1월 1일 신규 접수분부터 디딤돌 5억3,900만원, 버팀목 3억7,400만원으로 오릅니다. 12월 31일까지 접수하면 종전 기준인 5억1,100만원과 3억4,500만원으로 심사합니다. <span class="mark">기준선 근처라면 1월 4일 이후 접수를, 이미 기준 아래라면 일정대로 진행하면 됩니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 순자산 기준은 주택도시기금 공지를 전한 보도를 인용했으며, 소득 요건·금리·순자산 산정 방식은 주택도시기금 누리집과 취급 은행에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 주택도시기금 신생아 특례 구입·전세자금 순자산 기준 변경 공지(2026-12-15) · 국제뉴스 신생아 특례대출 기준 상향 보도(2026-12) · 통계청 2026년 가계금융복지조사(2026-12-03) · 서울경제 신생아 특례대출 소득기준 보도<br>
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
assert 53900 - 51100 == 2800 and 37400 - 34500 == 2900
assert 52000 - 51100 == 900 and 53900 - 52000 == 1900 and 36000 - 34500 == 1500 and 37400 - 36000 == 1400
assert round(2800 / 51100 * 100, 1) == 5.5 and round(2900 / 34500 * 100, 1) == 8.4
assert 30000 * 0.018 == 540 and 540 / 12 == 45 and 30000 * 0.03 == 900 and 900 / 12 == 75
assert 30000 + 10000 + 2000 - 1000 == 41000
assert round(5.11 / 5.39 * 86, 1) == 81.5 and round(3.45 / 5.39 * 86, 1) == 55 and round(3.74 / 5.39 * 86, 1) == 59.7
assert round(51100 / 53900 * 100, 1) == 94.8 and round(34500 / 53900 * 100, 1) == 64 and round(37400 / 53900 * 100, 1) == 69.4
KW = "신생아 특례대출"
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
