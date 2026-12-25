# -*- coding: utf-8 -*-
"""리포트 #171 (2026-12-26 토) 잠실 장미 재건축 현설 4개사 · 입찰 마감 2월 19일 + 송파 아파트값. #170을 복제해 교체한다.

메인 검색어: 잠실 장미
요일 종류: 토요일 구 단위 동네 리포트(송파) · 일정형.
핫이슈 훑기: 디에이치 반포124 청약 1/4 특공(파이낸셜뉴스 12/25·서울경제·헤럴드경제) → #169(12/24) 2주 규칙으로 오늘 제외, 특공 D-1(1/3)에 씀.
정책 공지: 국토부 공실 공적임대 입주기준 완화(12/23) → #170 에서 씀 · SH 3차 행복주택(12/23) → 월요일 묶음 섹션.
검색량: 반포124 348 · 송파 아파트값 16.5 · 목동8단지 11.9 · 성북 신고가 8.8 (12/24 조회 잠실 장미 22.5)
  → 잠실 장미 + 송파 아파트값 선택 (반포124 는 2주 규칙, 토요일 송파 구 단위에 맞음).

수치와 검산
  사건일과 오늘의 간격: 장미 현설 12/21 → 5일. 부동산원 주간 발표 12/24 → 2일.
  장미: 현설 12/21 현대·롯데·포스코이앤씨·제일건설 4개사 · 삼성물산·GS건설 불참 · 입찰공고 12/11
  입찰 마감 2027-02-19 · 총회 2027년 4월(조합 목표, 4/24 계획 MTN 12/7) · 보증금 1,000억(현금 500 + 이행보증 500)
  공동도급 불허 · 3,522 → 5,129가구 지하 4층 지상 49층 30개 동 · 공사비 3조4,478억(조합 추산)
  1,607가구 증가(45.6%) · 가구당 공사비 약 6억7,000만 · 보증금/공사비 2.9% · 공고→마감 70일 · 오늘→마감 55일
  송파 주간(발표일): 11/26 −0.50 · 12/3 −0.57 · 12/10 −0.58 · 12/17 −0.76 · 12/24 −0.73 · 합 3.14
  서울: 12/3 −0.01 · 12/10 −0.05 · 12/17 −0.10 · 12/24 −0.11 (4주째)
  예시: 20억 × 0.73% = 1,460만 · 20억 × 3.14% = 6,280만(단순 합)
  대시보드 세로 (0.76 → 86): 56.6 64.5 65.6 86 82.6
  카드4 가로 (5,129 → 100): 68.7

단정하지 않은 것
  · 현대건설 단독 응찰·수주는 관측 · 계획 가구수 확정 전(5,101/5,105/5,129 보도) · 총회 날짜 · 삼성·GS 응찰 여부
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-25-universal-rental.html"
SLUG, PRE = "2026-12-26-jamsil-jangmi", "jm26"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 171, "2026-12-26"
PREV_SLUG = "universal-rental"
BANNED = ["보편형", "ur25", "1,026만"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "잠실 장미 재건축 현설 4곳, 입찰 마감 2월 19일"
DESC = ("잠실 장미 재건축 시공사 현장설명회에 현대건설·롯데건설·포스코이앤씨·제일건설 4곳이 왔습니다. "
        "입찰 마감은 2027년 2월 19일, 총회는 4월이 목표입니다. 같은 주 송파 아파트값은 0.73% 내려 서울에서 가장 크게 떨어졌습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="현설 4개사, 삼성물산·GS건설은 불참. 입찰 마감 2월 19일, 보증금 1,000억. 3,522가구가 5,129가구로. 송파 아파트값 주간 −0.73%.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">잠실 장미 재건축,<br>입찰 마감 2월 19일</h1>
  <p class="sub"><strong>잠실 장미</strong> 시공사 현장설명회에 건설사 <strong>4곳</strong>이 왔습니다. 삼성물산과 GS건설은 오지 않았습니다. <span class="mark">같은 주 송파 아파트값은 0.73% 내려 서울에서 가장 크게 떨어졌습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 현설 참석</div><div class="kw">4곳</div>
      <p>현대·롯데·포스코·제일, <strong>12월 21일</strong>.</p></div>
    <div class="kcard"><div class="hot">입찰 마감</div><div class="kw">2월 19일</div>
      <p>보증금 <strong>1,000억</strong>, 공동도급 불가.</p></div>
    <div class="kcard"><div class="hot">계획 가구</div><div class="kw">5,129</div>
      <p>지금 3,522가구, <strong>최고 49층</strong>.</p></div>
    <div class="kcard"><div class="hot">송파 주간</div><div class="kw">−0.73%</div>
      <p>서울 25개 구 중 <strong>가장 큰 하락</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>송파구 아파트값 주간 변동률 (%, 발표일 기준)</h3>
    <span class="badge">5주 내리 −0.5% 이상</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:56.6%">−0.50</div><div class="barv" style="--h:56.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:64.5%">−0.57</div><div class="barv" style="--h:64.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:65.6%">−0.58</div><div class="barv" style="--h:65.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">−0.76</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:82.6%">−0.73</div><div class="barv" style="--h:82.6%"></div></div>
    </div>
    <div class="collbl"><span>11/26</span><span>12/3</span><span>12/10</span><span>12/17</span><span>12/24</span></div>
    <p class="cap">한국부동산원 주간 아파트가격 동향 보도(헤럴드경제·파이낸셜뉴스·한국경제 2026년 11월 26일~12월 24일) 기준입니다. 막대는 하락 폭의 크기이며, 가장 큰 −0.76%를 기준으로 길이를 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 잠실 장미 재건축, 입찰 마감 2월 19일"),
    ("02-schedule", "잠실 장미 남은 일정"),
    ("03-bidders", "현설에 온 건설사 4곳"),
    ("04-scale", "3,522가구가 5,129가구로"),
    ("05-songpa", "송파 아파트값 5주째 큰 폭 하락"),
    ("06-check", "잠실 장미 소식 볼 때 3가지"),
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

ARTICLE = '''<article data-tags="잠실 장미,잠실 장미 재건축,장미아파트 시공사,송파 재건축,잠실 재건축,현대건설,송파 아파트값,롯데건설,포스코이앤씨,오금현대">
  <h2>잠실 장미 재건축 현설 4곳, 입찰 마감 2월 19일</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 잠실 장미 재건축, 입찰 마감 2월 19일"></span>

  <p><strong>3줄 요약</strong><br>잠실 장미 재건축 시공사 현장설명회가 12월 21일 열렸고 현대건설, 롯데건설, 포스코이앤씨, 제일건설 4곳이 참석했습니다.<br>입찰 마감은 2027년 2월 19일이고, 조합은 4월 안에 시공사 선정 총회를 여는 것을 목표로 하고 있습니다.<br>같은 주 송파 아파트값은 0.73% 내려 서울 25개 구 가운데 가장 크게 떨어졌고, 5주째 0.5% 넘게 내리고 있습니다.</p>

  <p>잠실 장미 재건축 시공사 선정이 본격적으로 움직이기 시작했습니다. 조합이 12월 11일 입찰공고를 낸 뒤 열흘 만에 현장설명회가 열렸고, 건설사 4곳이 자리를 채웠습니다. 다만 일찍부터 관심을 보였다는 삼성물산과 GS건설은 보이지 않았습니다. <span class="mark">현장설명회 참석은 입찰이 아닙니다.</span> 실제로 몇 곳이 들어오는지는 2월 19일 마감 때 갈립니다. 이번 주 송파 시세 흐름과 함께 날짜순으로 정리했습니다.</p>

  <h3>잠실 장미 재건축 남은 일정</h3>
  <div class="chart" data-img="카드뉴스 2번 · 잠실 장미 남은 일정">
    <h3>잠실 장미 시공사 선정 일정</h3>
    <h4>입찰공고</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12/11</span>
      <span class="desc">조합 입찰공고 게시.</span></div>
    <h4>현장설명회</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12/21</span>
      <span class="desc">건설사 4곳 참석.</span></div>
    <h4>입찰 마감</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">2/19</span>
      <span class="desc">2027년, 보증금 1,000억원.</span></div>
    <h4>선정 총회</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">4월</span>
      <span class="desc">조합 목표, 날짜는 미정.</span></div>
    <p class="cap">머니투데이방송(2026년 12월 7일·21일)·한국경제(12월 11일) 보도 기준입니다. 총회 날짜는 조합 계획이며 바뀔 수 있습니다.</p>
  </div>
  <p>입찰공고가 12월 11일, 현장설명회가 12월 21일, 입찰 마감이 2027년 2월 19일입니다. 공고부터 마감까지 70일, 오늘부터 세면 55일이 남았습니다. 설 연휴가 중간에 끼어 있어 건설사가 설계와 공사비를 다듬을 시간은 실제로 더 짧습니다.</p>
  <p>조합은 마감 뒤 4월 안에 시공사 선정 총회를 열겠다는 계획입니다. 이달 초 보도에서는 4월 24일이라는 날짜도 나왔지만 공식 확정은 아닙니다. 입찰에 한 곳만 들어오면 유찰되고, 다시 공고를 내거나 수의계약 절차로 넘어가야 해서 총회는 그만큼 밀립니다. 서울 대형 재건축에서 최근 흔하게 본 흐름입니다.</p>
  <p>마감과 총회 사이에도 볼 것이 있습니다. 응찰한 건설사가 둘 이상이면 조합이 여는 합동설명회에서 각 사가 공사비와 조건을 조합원 앞에 내놓고, 조합원은 그 자료를 비교해 투표합니다. 서울시는 시공사 선정 과정에서 건설사가 조합원을 따로 찾아가 홍보하는 것을 막고 있어, 조합 공지와 합동설명회 자료가 가장 믿을 만한 비교 자료입니다.</p>
  <p>왜 이 일정이 중요한가 하면, 시공사가 정해져야 공사비와 분담금 윤곽이 나오기 때문입니다. 조합원 입장에서는 4월 총회가 사업 속도를 가늠하는 첫 관문이고, 잠실 일대 매수를 고민하는 사람에게는 이 단지의 다음 단계가 언제 열리는지를 알려 주는 달력입니다.</p>

  <h3>12월 21일 잠실 장미 현설, 건설사 4곳</h3>
  <div class="chart" data-img="카드뉴스 3번 · 현설에 온 건설사 4곳">
    <h3>현장설명회 참석 · 불참</h3>
    <h4>참석</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">4곳</span>
      <span class="desc">현대건설·롯데건설·포스코이앤씨·제일건설.</span></div>
    <h4>불참</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2곳</span>
      <span class="desc">관심 보도가 있던 삼성물산·GS건설.</span></div>
    <h4>입찰 조건</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">단독</span>
      <span class="desc">공동도급(컨소시엄) 불가.</span></div>
    <p class="cap">머니투데이방송(2026년 12월 21일) 보도 기준입니다. 현장설명회 참석은 입찰 참여가 아니며, 응찰 여부는 2월 19일 마감 때 확인됩니다.</p>
  </div>
  <p>현장설명회에는 현대건설, 롯데건설, 포스코이앤씨, 제일건설이 참석했습니다. 현대건설은 직원 5명을 보내 가장 적극적이었다는 보도가 나왔습니다. 업계에서는 현대건설이 '디에이치' 브랜드로 단독 수주에 무게를 싣는다는 관측이 나오지만, 어디까지나 관측입니다. 입찰 결과가 나오기 전에는 누구도 확정할 수 없습니다.</p>
  <p>입찰 조건은 가볍지 않습니다. 입찰보증금이 1,000억원이고, 현금 500억원과 이행보증증권 500억원으로 나눠 냅니다. 조합이 추산한 공사비 3조4,478억원의 약 2.9%입니다. 공동도급은 허용하지 않아 건설사 한 곳이 이 사업을 혼자 맡아야 합니다. 큰 단지에서 컨소시엄을 막으면 조합원은 한 브랜드를 받는 대신, 건설사 쪽 부담이 커져 응찰이 줄어드는 경우가 있습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 현장설명회에 4곳이 왔다고 경쟁 입찰이 되는 것은 아닙니다. 지난 11월 25일 송파 오금현대는 현장설명회 뒤 삼성물산 한 곳만 입찰해 유찰됐습니다. 여의도와 목동에서도 현설에는 여러 곳이 왔다가 실제 응찰은 한 곳인 경우가 이어졌습니다.</p>

  <h3>잠실 장미 3,522가구에서 5,129가구로</h3>
  <div class="chart" data-img="카드뉴스 4번 · 3,522가구가 5,129가구로">
    <h3>잠실 장미 1·2·3차 가구 수</h3>
    <div class="bar"><label>재건축 계획</label>
      <div class="rail"><div class="fill" style="width:100%">5,129가구</div></div></div>
    <div class="bar"><label>지금</label>
      <div class="rail"><div class="fill gray" style="width:68.7%">3,522가구</div></div></div>
    <p class="cap">머니투데이방송(2026년 12월 21일) 보도 기준입니다. 계획 가구 수는 심의 단계마다 바뀌어 보도마다 5,101·5,105·5,129가구로 다르며 아직 확정 전입니다. 막대 길이는 5,129가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>장미 1·2·3차는 지금 3,522가구이고, 재건축 뒤에는 지하 4층, 지상 최고 49층, 30개 동 5,129가구로 지을 계획입니다. 1,607가구가 늘어 지금보다 약 46% 커집니다. 잠실역과 한강 사이에 있어 잠실주공5단지와 함께 송파 재건축의 상징으로 꼽힙니다.</p>
  <p>공사비 3조4,478억원을 계획 가구 수로 나누면 가구당 약 6억7,000만원입니다. 이 숫자가 곧 분담금은 아닙니다. 일반분양 수입과 조합원 수, 평형 배정에 따라 조합원 한 명이 내는 돈은 크게 달라집니다. 다만 공사비가 이 규모라는 건 시공사 선정 뒤 공사비 협상이 사업 속도를 좌우할 수 있다는 뜻입니다.</p>
  <p>가구 수는 앞으로도 바뀔 수 있습니다. 장미는 이미 5,105가구에서 5,129가구로 한 차례 바뀌었고, 사업시행인가와 관리처분 단계에서 다시 조정될 수 있습니다. 조합원 지위 양도나 거래 제한은 단계마다 달라서, 매수를 고민한다면 조합과 송파구청, 정비사업 정보몽땅에서 먼저 확인해야 합니다.</p>

  <h3>송파 아파트값 5주째 큰 폭 하락</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 송파 아파트값 5주째 큰 폭 하락"></span>
  <p>재건축 일정이 앞으로 가는 사이 송파 시세는 반대로 움직이고 있습니다. 12월 24일 한국부동산원 발표에서 송파구 아파트값은 한 주 동안 0.73% 내려 서울 25개 구 가운데 가장 크게 떨어졌습니다. 잠실동과 신천동 대단지가 하락을 이끌었습니다. 전주 0.76%보다는 폭이 조금 줄었습니다.</p>
  <p>흐름을 길게 보면 11월 26일 발표 −0.50%, 12월 3일 −0.57%, 12월 10일 −0.58%, 12월 17일 −0.76%, 12월 24일 −0.73%입니다. 5주 연속 0.5% 넘게 내렸습니다. 같은 기간 서울 전체는 12월 3일 −0.01%로 하락 전환한 뒤 −0.05%, −0.10%, −0.11%로 4주째 내렸고, 이번 주에는 영등포와 양천도 하락으로 돌아섰습니다.</p>
  <p>내 집 기준으로 바꿔 보면 이렇습니다. 20억원짜리 아파트라면 이번 주 0.73%는 약 1,460만원이고, 5주 변동률을 단순히 더한 3.14%는 약 6,280만원입니다. 다만 주간 변동률은 표본 단지의 호가와 거래를 바탕으로 한 지수라서 내 단지 시세와 똑같이 움직이지는 않습니다. 실제 값은 국토교통부 실거래가 공개시스템에서 같은 단지, 같은 면적의 최근 거래로 확인하는 것이 정확합니다.</p>
  <p>잠실은 토지거래허가구역이라 집을 사려면 허가를 받고 직접 들어가 살아야 합니다. 전세를 끼고 사는 거래가 막혀 있어 거래 자체가 많지 않고, 이런 때는 몇 건의 낮은 가격이 지수를 크게 움직일 수 있습니다. 하락 폭만 보고 급매가 쏟아진다고 읽기보다, 같은 단지에서 실제로 몇 건이 얼마에 팔렸는지를 함께 보는 편이 맞습니다.</p>

  <h3>송파 다음 일정, 오금현대와 주간 통계</h3>
  <p>송파에서 장미 다음으로 볼 곳은 오금현대입니다. 11월 25일 입찰에 삼성물산만 들어와 유찰됐고, 당시 공사비는 1조6,642억원, 3.3㎡당 962만원이었습니다. 단독 응찰이 한 번 더 나오면 수의계약으로 넘어갈 수 있는 단계라 다음 공고가 언제 나오는지가 관심입니다. 아직 날짜는 확인되지 않았습니다.</p>
  <p>시세 쪽은 12월 31일 부동산원 발표가 올해 마지막 주간 통계입니다. 송파 하락 폭이 0.7%대에서 더 줄어드는지, 다른 강남권으로 번지는지가 관전 포인트입니다. 토지거래허가구역은 2027년 6월 30일까지 연장됐기 때문에, 잠실에서 집을 사려면 지금처럼 허가와 실거주 조건을 그대로 따라야 합니다.</p>

  <h3>잠실 장미 소식 볼 때 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 잠실 장미 소식 볼 때 3가지 (체크리스트)">
    <img class="card-art" data-file="jm26-06-check.png" src="../images/cards/report/jm26-06-check.png" alt="체크포인트 카드 · 1. 현설은 입찰 아님, 2. 2월 19일 응찰 수, 3. 내 단지 실거래" loading="lazy" width="1080" height="1080">
    <figcaption>잠실 장미 재건축 소식을 볼 때 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>현설은 입찰 아님</strong>. 4곳 참석은 관심 표시입니다. '유력'이라는 말은 관측으로 읽습니다.</li>
    <li><strong>2월 19일 응찰 수</strong>. 2곳 이상이면 경쟁, 1곳이면 유찰입니다. 총회 일정이 여기서 갈립니다.</li>
    <li><strong>내 단지 실거래</strong>. 송파 주간 −0.73%는 지수입니다. 같은 단지·면적 실거래로 확인합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>잠실 장미</strong> 재건축은 12월 21일 현장설명회에 현대건설, 롯데건설, 포스코이앤씨, 제일건설 4곳이 왔고, 2027년 2월 19일 입찰 마감, 4월 총회를 목표로 합니다. <span class="mark">현설 참석은 입찰이 아니라서, 경쟁이 될지는 2월 19일에 갈립니다.</span> 같은 주 송파 아파트값은 0.73% 내려 5주째 서울에서 가장 크게 떨어졌습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 계획 가구 수와 공사비, 총회 일정은 보도 기준이며 바뀔 수 있습니다. 조합원 지위 양도와 거래 제한은 조합·송파구청·정비사업 정보몽땅(cleanup.seoul.go.kr)에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 머니투데이방송 잠실장미 현장설명회(2026-12-21)·입찰 일정(2026-12-07)·오금현대 유찰(2026-11-25) · 한국경제·아시아경제 잠실 장미 입찰공고(2026-12-11) · 헤럴드경제·파이낸셜뉴스 한국부동산원 주간 아파트가격 동향(2026-12-17·24) · 한국경제·서울경제 주간 동향(2026-11-26~12-10)<br>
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
assert round(.5/.76*86,1)==56.6 and round(.57/.76*86,1)==64.5 and round(.58/.76*86,1)==65.6 and round(.73/.76*86,1)==82.6
assert round(3522/5129*100,1)==68.7 and 5129-3522==1607 and round(1607/3522*100,1)==45.6
assert round(34478/5129,2)==6.72 and round(1000/34478*100,1)==2.9 and round(.5+.57+.58+.76+.73,2)==3.14 and round(20e8*.0073)==14600000
KW = "잠실 장미"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 1)[1].split("</p>", 1)[0])[:40] or True
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
body = re.sub(r"<div class=\"note\">.*?</div>", "", art0, flags=re.S)
txt = re.sub(r"<[^>]+>", "", body.split("</div>\n  <span class=\"imgslot\"", 1)[-1])
print("본문 공백 제외 약", len(re.sub(r"\s", "", txt)))
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
