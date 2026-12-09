# -*- coding: utf-8 -*-
"""리포트 #155 (2026-12-10 목 데일리) 세종 엘 수자인 1순위 8대 1, 6개 타입은 2순위로. #154 를 복제해 교체한다.

메인 검색어: 세종 엘 수자인
틀: 비교형 (목요일 청약 단지 한 곳 깊게). 경쟁률 비교 막대가 주인공.
핫이슈 훑기: 반포124(공고 12/17 예정, 이미 #147·#152) → 12/27 특공 D-1 에 씀 · 청량리 하이루체 줍줍(12/2, 8일 전) 제외 · 새 핫이슈 없음.
중복 확인: #152(12/7) 묶음 글의 한 섹션으로만 다룸(일정). 이번 글은 1순위 결과라는 새 숫자.
청약 단독 글: 이번 주 목요일 1편(월 #152 는 묶음). 주 2편 상한 안.

수치와 검산
  사건일과 오늘의 간격: 1순위 접수 12/8, 결과 보도 12/9(아이뉴스24·스트레이트뉴스) → 1일.
  단지: BS한양 · 합강동 5-1생활권 · 아파트 2,191가구 전용 84㎡ 단일 + 오피스텔 125실
    · 블록 L6 818 · L7 648 · L8 218 · L11 507 (비즈워치 12/4)
  일정: 특공 12/7 · 1순위 12/8 · 2순위 12/9
  1순위: 1,113가구 모집 · 8,892건 · 평균 7.99대 1 (8892/1113=7.989) · 26단지 84A 47가구 1,335건 28.40대 1
    · L6·L7 블록 6개 주택형 2순위로 (스트레이트뉴스 12/9)
  같은 날 1순위: 사천 한림풀에버 548가구 55건 0.10대 1 (스트레이트뉴스)
  비교: 리얼하우스 10월 전국 1순위 5.62대 1(12개월 이동평균) · 서울 73.61대 1
  분양가(84㎡): 최고 6억8,060만 · L6 6억4,100만~6억8,060만 · 다른 블록 6억640만~6억5,790만 (발코니 확장 별도)
  계약금 10% 예시: 6억8,060만 → 6,806만 · 중도금 60% 4억836만 · 잔금 30% 2억418만
  대시보드 세로 (818 → 86): 648 68.1 · 218 22.9 · 507 53.3
  카드3 (28.40 → 100): 7.99 28.1 · 5.62 19.8 · 0.10 0.4
  카드4 (6억8,060 → 100): 6억4,100 94.2 · 6억640 89.1

단정하지 않은 것
  · 블록별·타입별 전체 경쟁률: 보도에 나온 두 숫자(평균, 84A)만 쓴다
  · 2순위 결과·최종 미달 여부: 집계 전 → 청약홈 확인
  · 당첨자 발표일·계약일: 청약홈·모집공고로
  · 주변 실거래 비교: 국토부 원자료를 못 봐서 쓰지 않는다
  · 분양가 최저: 매체마다 달라 블록별 범위로만, 모집공고 확인 안내
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-09-toheo-extension.html"
SLUG, PRE = "2026-12-10-sejong-elsujain", "sjl"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 155, "2026-12-10"
PREV_SLUG = "toheo-extension"
BANNED = ["토지거래허가", "thz-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "세종 엘 수자인 1순위 8대 1, 6개 타입은 2순위로"
DESC = ("세종 엘 수자인(세종스마트시티 엘 수자인) 1순위에 1,113가구 모집, 8,892건이 접수돼 평균 7.99대 1이 나왔습니다. "
        "84A는 28.40대 1이었지만 L6·L7 블록 6개 타입은 2순위로 넘어갔습니다. 같은 날 다른 단지, 전국 평균과 견줘 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="1,113가구 모집에 8,892건, 평균 7.99대 1. 84A 28.40대 1. 84㎡ 분양가 최고 6억8,060만원.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">세종 엘 수자인 1순위 8대 1,<br>6개 타입은 2순위로</h1>
  <p class="sub"><strong>세종 엘 수자인</strong> 1순위에 8,892건이 접수됐습니다. 평균 7.99대 1입니다. <span class="mark">가장 인기 있던 84A는 28.40대 1이었지만, L6·L7 블록 6개 타입은 1순위에서 다 차지 않았습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 1순위 평균</div><div class="kw">7.99 대 1</div>
      <p>1,113가구에 <strong>8,892건</strong>.</p></div>
    <div class="kcard"><div class="hot">가장 높은 타입</div><div class="kw">28.40 대 1</div>
      <p>26단지 84A, <strong>47가구에 1,335건</strong>.</p></div>
    <div class="kcard"><div class="hot">2순위로 간 타입</div><div class="kw">6개</div>
      <p>L6·L7 블록, <strong>9일 2순위 접수</strong>.</p></div>
    <div class="kcard"><div class="hot">84㎡ 최고 분양가</div><div class="kw">6억8,060만</div>
      <p>발코니 확장은 <strong>따로</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>세종스마트시티 엘 수자인 블록별 아파트 (가구)</h3>
    <span class="badge">전 가구 전용 84㎡</span>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:86%">818</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:68.1%">648</div><div class="barv" style="--h:68.1%"></div></div>
      <div class="col dim"><div class="v" style="--h:22.9%">218</div><div class="barv" style="--h:22.9%"></div></div>
      <div class="col dim"><div class="v" style="--h:53.3%">507</div><div class="barv" style="--h:53.3%"></div></div>
    </div>
    <div class="collbl"><span>L6</span><span>L7</span><span>L8</span><span>L11</span></div>
    <p class="cap">비즈워치(2026년 12월 4일) 보도 기준, 아파트 2,191가구입니다. 오피스텔 125실은 뺐습니다. 막대 길이는 최댓값 818가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 세종 엘 수자인 1순위 8대 1, 6개 타입은 2순위로"),
    ("02-result", "1,113가구에 8,892건이 들어왔다"),
    ("03-compare", "같은 날, 같은 84㎡인데 경쟁률은 갈렸다"),
    ("04-price", "84㎡ 분양가는 6억 초중반에서 6억8천"),
    ("05-next", "2순위 다음에 남은 일정"),
    ("06-check", "세종 엘 수자인 2순위 넣기 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="세종 엘 수자인,세종스마트시티 엘 수자인,세종 청약,세종 아파트 분양,합강동,5-1생활권,청약 경쟁률,1순위 청약,2순위 청약,BS한양">
  <h2>세종 엘 수자인 1순위 8대 1, 6개 타입은 2순위로</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 세종 엘 수자인 1순위 8대 1, 6개 타입은 2순위로"></span>

  <p><strong>3줄 요약</strong><br>세종 엘 수자인 1순위 청약에 1,113가구 모집, 8,892건이 접수돼 평균 7.99대 1이 나왔습니다.<br>26단지 84A는 28.40대 1까지 올랐지만, L6·L7 블록 6개 타입은 1순위에서 다 차지 않아 9일 2순위로 넘어갔습니다.<br>전 가구가 84㎡ 하나라서 타입과 블록을 고르는 일이 곧 경쟁률을 고르는 일이고, 분양가는 6억 초중반에서 6억8,060만원 사이입니다.</p>

  <p>세종 엘 수자인 1순위 결과가 9일 나왔습니다. 정식 이름은 세종스마트시티 엘 수자인이고, BS한양이 합강동 5-1생활권 네 개 블록에 아파트 2,191가구와 오피스텔 125실을 짓습니다. 이번 달 둘째 주 전국 청약 물량 가운데 가장 큰 단지였습니다. 7일 특별공급, 8일 1순위, 9일 2순위 순서로 접수를 받았습니다. <span class="mark">평균 경쟁률은 8대 1에 가까웠지만, 같은 단지 안에서도 타입마다 결과가 크게 갈렸습니다.</span> 숫자를 같은 날 다른 단지, 전국 평균과 나란히 놓고 보면 이 결과가 어느 정도인지 감이 잡힙니다.</p>

  <h3>세종 엘 수자인 1순위, 몇 명이 넣었나</h3>
  <div class="chart" data-img="카드뉴스 2번 · 1,113가구에 8,892건이 들어왔다">
    <h3>세종스마트시티 엘 수자인 1순위 결과</h3>
    <h4>모집</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1,113가구</span>
      <span class="desc">특별공급을 빼고 1순위로 나온 물량.</span></div>
    <h4>접수</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">8,892건</span>
      <span class="desc">12월 8일 하루 동안 들어온 청약.</span></div>
    <h4>평균</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">7.99 대 1</span>
      <span class="desc">L6·L7 블록 6개 타입은 2순위로.</span></div>
    <p class="cap">아이뉴스24·스트레이트뉴스(2026년 12월 9일) 보도 기준입니다. 블록·타입별 전체 경쟁률은 청약홈에서 확인하십시오.</p>
  </div>
  <p>1순위로 나온 물량은 1,113가구였고, 여기에 8,892건이 들어왔습니다. 나누면 7.99대 1입니다. 전체 2,191가구 가운데 절반 가까이는 7일 특별공급으로 먼저 나갔고, 남은 물량과 특별공급에서 남은 몫이 1순위로 넘어왔습니다.</p>
  <p>평균만 보면 무난한 성적입니다. 하지만 이 단지는 전 가구가 전용 84㎡ 하나라서, 같은 크기를 블록과 평면만 달리해 나눠 판 구조입니다. 그래서 청약하는 사람은 어느 블록, 어느 타입에 넣느냐를 두고 눈치를 봤고, 그 결과가 타입별 경쟁률 차이로 그대로 나타났습니다.</p>
  <p>왜 중요한가 하면, 평균 8대 1이라는 숫자만 보고 당첨이 어렵다고 넘기거나 쉽다고 넣으면 판단이 어긋나기 때문입니다. 실제로는 28대 1을 넘는 타입과 1순위에서 다 차지 않은 타입이 한 단지 안에 같이 있습니다. 2순위나 나중에 나올 수 있는 잔여 물량을 노린다면 평균보다 타입별 숫자를 봐야 합니다.</p>

  <h3>세종 엘 수자인 경쟁률, 다른 곳과 비교하면</h3>
  <div class="chart" data-img="카드뉴스 3번 · 같은 날, 같은 84㎡인데 경쟁률은 갈렸다">
    <h3>1순위 경쟁률 비교 (대 1)</h3>
    <div class="bar"><label>엘 수자인 84A</label>
      <div class="rail"><div class="fill" style="width:100%">28.40</div></div></div>
    <div class="bar"><label>엘 수자인 평균</label>
      <div class="rail"><div class="fill gray" style="width:28.1%">7.99</div></div></div>
    <div class="bar"><label>전국 10월</label>
      <div class="rail"><div class="fill gray" style="width:19.8%">5.62</div></div></div>
    <div class="bar"><label>같은 날 사천</label>
      <div class="rail"><div class="fill gray" style="width:0.4%"></div><span class="railval">0.10</span></div></div>
    <p class="cap">엘 수자인·사천 한림풀에버는 2026년 12월 8일 1순위(스트레이트뉴스·아이뉴스24 12월 9일 보도), 전국 10월은 리얼하우스 12개월 이동평균 기준입니다. 막대 길이는 최댓값 28.40을 기준으로 맞췄습니다.</p>
  </div>
  <p>같은 날 1순위를 받은 경남 사천 한림풀에버는 548가구 모집에 55건이 들어와 0.10대 1이었습니다. 네 개 주택형 가운데 순위 안에서 마감한 곳이 하나도 없었습니다. 같은 날 같은 84㎡ 위주 단지인데 세종은 8대 1, 사천은 열 채에 한 명꼴이었습니다.</p>
  <p>전국 흐름과도 견줘 볼 만합니다. 리얼하우스가 집계한 10월 전국 아파트 1순위 평균 경쟁률은 12개월 이동평균으로 5.62대 1이었습니다. 엘 수자인 평균 7.99대 1은 이보다 조금 높습니다. 같은 집계에서 서울은 73.61대 1이었으니, 서울과 비교하면 열 배 가까이 낮은 숫자입니다.</p>
  <p>그래서 이 결과는 지방 청약 가운데서는 선방, 서울 인기 단지와 비교하면 차분한 편으로 읽는 게 맞습니다. 다만 단지 안에서도 84A처럼 28.40대 1까지 오른 타입이 있었다는 점은 세종 안에서 선호가 뚜렷하다는 신호입니다. 47가구 모집에 1,335건이 몰렸습니다.</p>
  <p>숫자로 견주면 84A의 28.40대 1은 단지 평균 7.99대 1의 3.6배 정도입니다. 같은 84㎡, 같은 단지 안에서 이 정도 차이가 났다는 건 청약자들이 블록 위치와 평면을 꽤 꼼꼼히 따졌다는 뜻입니다. 반대로 말하면 인기 타입을 피해 넣은 사람은 평균보다 훨씬 낮은 경쟁률로 당첨 기회를 잡았을 수 있습니다.</p>

  <h3>세종 엘 수자인 분양가, 얼마를 준비해야 하나</h3>
  <div class="chart" data-img="카드뉴스 4번 · 84㎡ 분양가는 6억 초중반에서 6억8천">
    <h3>전용 84㎡ 분양가 (만원)</h3>
    <div class="bar"><label>최고가</label>
      <div class="rail"><div class="fill" style="width:100%">68,060</div></div></div>
    <div class="bar"><label>L6 최저</label>
      <div class="rail"><div class="fill gray" style="width:94.2%">64,100</div></div></div>
    <div class="bar"><label>다른 블록 최저</label>
      <div class="rail"><div class="fill gray" style="width:89.1%">60,640</div></div></div>
    <p class="cap">입주자모집공고 보도 기준이며 발코니 확장·빌트인 가전·시스템에어컨은 별도입니다. 블록별 최저가는 자료마다 차이가 있어 모집공고문으로 확인하십시오. 막대 길이는 최고가를 기준으로 맞췄습니다.</p>
  </div>
  <p>84㎡ 한 가지인데 분양가는 블록과 층에 따라 6억 초반부터 6억8,060만원까지 벌어집니다. L6 블록은 6억4,100만원에서 6억8,060만원, 다른 블록은 6억640만원에서 6억5,790만원 선으로 보도됐습니다. 발코니 확장과 시스템에어컨 같은 선택 품목은 이 값에 들어 있지 않습니다.</p>
  <p>최고가 6억8,060만원으로 예를 들어 보면, 계약금 10%면 6,806만원을 계약 때 바로 내야 합니다. 중도금 60%는 4억836만원, 잔금 30%는 2억418만원입니다. 중도금 대출 조건과 이자 부담 방식은 모집공고에 적힌 내용을 따라야 하니, 대출을 낄 계획이라면 공고문의 중도금 항목부터 보는 게 순서입니다.</p>
  <p>블록 사이 가격 차이도 계산해 볼 만합니다. 최고가 6억8,060만원과 다른 블록 최저 6억640만원은 7,420만원 차이입니다. 최저가 집이라면 계약금 10%가 6,064만원으로, 최고가 집보다 742만원 적게 듭니다. 같은 84㎡라도 고르는 블록과 층에 따라 처음 마련할 돈이 이만큼 달라집니다.</p>
  <p>자주 헷갈리는 점은 블록마다 분양가가 다르니 싼 블록이 무조건 유리하다고 보는 것입니다. 블록 위치, 학교·상가와의 거리, 동 배치에 따라 경쟁률이 같이 움직였고, 이번에도 블록마다 결과가 달랐습니다. 가격 차이 수천만원과 당첨 확률을 같이 놓고 골라야 합니다.</p>

  <h3>2순위로 넘어간 6개 타입, 뭘 뜻하나</h3>
  <div class="chart" data-img="카드뉴스 5번 · 2순위 다음에 남은 일정">
    <h3>세종스마트시티 엘 수자인 일정</h3>
    <h4>12월 7일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">특공</span>
      <span class="desc">특별공급 접수.</span></div>
    <h4>12월 8일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1순위</span>
      <span class="desc">평균 7.99대 1, 6개 타입은 순위 안 미달.</span></div>
    <h4>12월 9일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2순위</span>
      <span class="desc">결과 집계 뒤 당첨자 발표·계약으로.</span></div>
    <p class="cap">분양 일정 보도 기준입니다. 당첨자 발표일과 계약일은 청약홈과 입주자모집공고에서 확인하십시오.</p>
  </div>
  <p>2순위로 넘어갔다는 말은 1순위 청약자 수가 그 타입의 모집 가구 수(예비 몫 포함)를 채우지 못했다는 뜻입니다. L6·L7 블록의 6개 타입이 그랬습니다. 이 타입들은 9일 2순위 접수를 받았고, 2순위에서도 다 차지 않으면 나중에 잔여 물량이나 무순위로 다시 나올 수 있습니다.</p>
  <p>다만 2순위로 넘어간 타입이 곧 미분양이라는 뜻은 아닙니다. 2순위에서 채워질 수도 있고, 당첨자 가운데 계약을 포기하는 사람이 나오면 그 수만큼 다시 풀립니다. 2순위 결과는 아직 정리돼 보도되지 않았으니, 어느 타입이 최종적으로 남았는지는 청약홈 경쟁률 화면에서 직접 확인하는 게 정확합니다.</p>
  <p>2순위는 1순위 요건을 다 채우지 못한 사람도 넣을 수 있는 단계입니다. 청약통장 가입 기간이나 예치금이 1순위 기준에 못 미치는 사람이 여기서 기회를 얻습니다. 다만 2순위 당첨도 당첨 기록으로 남아 다른 청약에 영향을 줄 수 있으니, 넣기 전에 모집공고의 재당첨 제한 항목을 함께 보는 게 좋습니다.</p>
  <p>다음에 무엇이 열리는지 날짜로 보면, 이번 주 2순위 결과가 청약홈에 올라오고 그다음 당첨자 발표와 계약이 이어집니다. 같은 주 다른 단지와 발표일이 겹치는 경우도 있으니, 여러 곳에 넣었다면 발표일부터 나란히 적어 두는 게 좋습니다.</p>

  <h3>세종 거주 1년, 해당지역이 왜 중요한가</h3>
  <p>세종은 청약 지역 구분이 다른 곳과 조금 다릅니다. 세종에 1년 이상 계속 산 사람은 해당지역, 1년이 안 된 세종 거주자와 다른 지역 거주자는 기타지역으로 나뉘어 청약을 받습니다. 해당지역에서 먼저 당첨자를 고르고, 남은 몫을 기타지역과 함께 경쟁하는 구조라 같은 타입이라도 어느 쪽으로 넣었느냐에 따라 체감 경쟁률이 달라집니다.</p>
  <p>그래서 보도된 평균 경쟁률은 해당지역과 기타지역을 합친 숫자로 읽어야 합니다. 세종에 오래 산 무주택자라면 평균보다 유리할 수 있고, 다른 지역에서 넣은 사람은 반대일 수 있습니다. 내 거주 기간이 해당지역 기준을 채우는지는 입주자모집공고일을 기준으로 따지니, 전입일을 주민등록등본으로 확인해 두면 됩니다.</p>
  <p>헷갈리기 쉬운 점은 중간에 다른 지역으로 잠깐 주소를 옮겼다가 돌아온 경우입니다. 해당지역 기준은 계속 거주라서, 중간에 끊긴 기간이 있으면 1년을 다시 세야 할 수 있습니다. 이런 경우는 공고문 문구와 분양 상담 창구에 먼저 확인하는 게 안전합니다.</p>

  <h3>세종 엘 수자인 2순위 넣기 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 세종 엘 수자인 2순위 넣기 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="sjl-06-check.png" src="../images/cards/report/sjl-06-check.png" alt="체크포인트 카드 · 1. 타입별 경쟁률, 2. 블록별 분양가와 선택 품목, 3. 해당지역 거주 기간" loading="lazy" width="1080" height="1080">
    <figcaption>세종 엘 수자인 다음 단계 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>타입별 경쟁률</strong>. 평균 7.99대 1이 아니라 내가 넣을 타입의 숫자를 청약홈에서 봅니다.</li>
    <li><strong>블록별 분양가와 선택 품목</strong>. 발코니 확장·시스템에어컨까지 더한 금액으로 계약금을 계산합니다.</li>
    <li><strong>해당지역 거주 기간</strong>. 세종 1년 이상 계속 거주인지 모집공고일 기준으로 확인합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>세종 엘 수자인</strong> 1순위는 1,113가구 모집에 8,892건, 평균 7.99대 1이었습니다. 84A는 28.40대 1로 몰렸고, L6·L7 블록 6개 타입은 2순위로 넘어갔습니다. 같은 날 사천 단지 0.10대 1, 10월 전국 평균 5.62대 1과 견주면 지방에서는 선방한 결과입니다. <span class="mark">다만 평균보다 타입별 숫자가 더 중요합니다.</span> 분양가는 84㎡ 기준 6억 초중반에서 6억8,060만원이고 선택 품목은 따로 듭니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 경쟁률은 1순위 결과 보도 기준이며, 2순위 결과와 블록·타입별 전체 경쟁률은 청약홈에서 확인하십시오. 분양가는 모집공고 보도 기준이며 블록별 최저가는 자료마다 차이가 있습니다. 당첨자 발표일·계약일·중도금 대출 조건은 입주자모집공고를 따르십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 아이뉴스24 세종스마트시티 엘 수자인 1순위 결과(2026-12-09) · 스트레이트뉴스 엘 수자인·사천 한림풀에버 1순위 결과(2026-12-09) · 비즈워치 엘 수자인 분양 보도(2026-12-04) · 리얼하우스 10월 1순위 경쟁률 집계(재경일보 보도) · 청약홈<br>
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
for v, h in ((648, 68.1), (218, 22.9), (507, 53.3)):
    assert round(v / 818 * 86, 1) == h
for v, h in ((7.99, 28.1), (5.62, 19.8), (0.10, 0.4)):
    assert round(v / 28.40 * 100, 1) == h
for v, h in ((64100, 94.2), (60640, 89.1)):
    assert round(v / 68060 * 100, 1) == h
assert 818 + 648 + 218 + 507 == 2191
assert round(8892 / 1113, 2) == 7.99 and round(1335 / 47, 2) == 28.40
assert (6806, 40836, 20418) == (68060 // 10, 68060 * 6 // 10, 68060 * 3 // 10)
KW = "세종 엘 수자인"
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
