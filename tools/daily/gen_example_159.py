# -*- coding: utf-8 -*-
"""리포트 #159 (2026-12-14 월 · 일정형 묶음) 12월 셋째 주 청약 일정. #158 포스트에 얹었다.

메인 검색어: 12월 셋째 주 청약 일정
글 종류: 월요일 일정형(여러 단지 한 편).
핫이슈 훑기: 새 줍줍·로또 핫이슈 없음(48시간 안 3개 매체 이상 같은 사건 없음). 서초 롯데캐슬 아트팰리스 '시세 반값'(아시아경제·서울경제·한국경제·대한경제 12/9~13) → 오늘 묶음 글 중심.

수치와 검산
  사건일과 오늘의 간격: 리얼투데이 집계 12/12~13 보도 → 1~2일 · 아트팰리스 특공 12/14 → 0일 · 반포124 공고 12/17 예정 → 3일 뒤.
  리얼투데이: 12/14~20 전국 8곳 1,821가구, 전주 9,666 → 7,845 감소 ✓ · 수도권 1,671(91.8%) 1671/1821 = 0.9176 ✓
  주간 추이: 11월 넷째 주 6,295(#135) · 12월 첫째 주 4,215(#143) · 둘째 주 9,666(#152) · 셋째 주 1,821
     대시보드 세로(9,666 → 86%): 6,295 → 56.0 · 4,215 → 37.5 · 1,821 → 16.2
     카드5 가로(9,666 → 100): 65.1 · 43.6 · 18.8
  아트팰리스: 서초동 1448 · 지하5~36층 2개 동 835가구 중 146가구 · 전용 35~46㎡ 6개 타입
     타입(보도 정리) 35 24 + 37A 24 + 37B 31 + 37C 22 + 39B 31 + 46 14 = 146 ✓
     카드3 가로(31 → 100): 24 → 77.4 · 22 → 71.0 · 14 → 45.2
     14일 특공 · 15일 1순위 해당 · 16일 기타 · 17일 2순위 · 23일 발표 · 계약 2027-01-04~06 · 추첨 60%
     3.3㎡당 평균 5,029만 vs 서초구 평균 매매 9,616만(롯데건설 제시) → 52.3% ✓ · 카드4 가로 100 / 52.3
     46㎡ 11억7,340만 · 계약금 10% 1억1,734만 · 잔금 90% 10억5,606만 ✓ (중도금 없음)
     LTV 40% 가정: 11억7,340 × 0.4 = 4억6,936 · 자기 돈 7억404만 ✓
  반포124: 9,768만 − 5,029만 = 4,739만 ✓ · 1,801 = 930 + 871 ✓ · 공고 17일·특공 28일(보도, 예정)
  견본주택 18일: 대신 해모로 클래시움(부산 서구, 일반 258) · 힐스테이트 울산역리버포레(울주, 436) · 영등 해모로 에클라임(익산, 393) · 평택

단정하지 않은 것
  · 타입별 가구 수·최저 분양가는 보도마다 다르다 → 공고문 확인
  · '시세 반값'은 서초구 전체 평균과의 비교(롯데건설 제시), 인근 실거래 비교 아님
  · 재당첨 제한이 반포124 청약에 어떻게 걸리는지 → 공고문 확인
  · 반포124 공고·특공 날짜는 예정
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-13-seongbuk-jeonse.html"
SLUG, PRE = "2026-12-14-cheongyak-dec-wk3", "dw31214"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 159, "2026-12-14"
PREV_SLUG = "seongbuk-jeonse"
BANNED = ["성북구 전세", "4억5,567", "6억766"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "12월 셋째 주 청약 일정, 서울은 서초 한 곳뿐"
DESC = ("12월 셋째 주 청약 일정은 전국 8곳 1,821가구로 전주 9,666가구의 5분의 1입니다. 서울은 14일 특별공급, 15일 1순위를 받는 "
        "서초 롯데캐슬 아트팰리스 146가구가 중심이고, 17일에는 디에이치 반포124 공고가 예정돼 있습니다. 날짜와 자금 계산을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="이번 주 전국 8곳 1,821가구 청약. 서초 롯데캐슬 아트팰리스 146가구는 3.3㎡당 5,029만원, 서초구 평균의 52%. 반포124는 17일 공고 예정.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">12월 셋째 주 청약,<br>8곳 1,821가구</h1>
  <p class="sub"><strong>12월 셋째 주 청약 일정</strong>은 물량이 전주의 5분의 1로 줄었습니다. 서울에서는 서초 롯데캐슬 아트팰리스 146가구가 14일 특별공급, 15일 1순위를 받습니다. <span class="mark">17일에는 디에이치 반포124 입주자모집공고가 예정돼 있습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/14~20</div><div class="kw">1,821가구</div>
      <p>전국 <strong>8곳</strong> 청약 접수.</p></div>
    <div class="kcard"><div class="hot">수도권 비중</div><div class="kw">91.8%</div>
      <p>1,671가구가 <strong>수도권</strong>.</p></div>
    <div class="kcard"><div class="hot">아트팰리스</div><div class="kw">5,029만</div>
      <p>3.3㎡당, <strong>서초구 평균의 52%</strong>.</p></div>
    <div class="kcard"><div class="hot">반포124</div><div class="kw">12/17</div>
      <p>입주자모집공고 <strong>예정</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>최근 4주 전국 청약 물량 (가구)</h3>
    <span class="badge">이번 주는 전주의 5분의 1</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:56%">6,295</div><div class="barv" style="--h:56%"></div></div>
      <div class="col dim"><div class="v" style="--h:37.5%">4,215</div><div class="barv" style="--h:37.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">9,666</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v" style="--h:16.2%">1,821</div><div class="barv" style="--h:16.2%"></div></div>
    </div>
    <div class="collbl"><span>11월 4주</span><span>12월 1주</span><span>12월 2주</span><span>12월 3주</span></div>
    <p class="cap">리얼투데이 주간 집계(2026년 11월 21일~12월 13일 보도) 기준입니다. 오피스텔·민간임대·공공분양 포함 여부가 주마다 조금씩 다를 수 있습니다. 막대 길이는 9,666가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 12월 셋째 주 청약 일정, 서울은 서초 한 곳뿐"),
    ("02-dates", "12월 셋째 주 청약 일정, 날짜순"),
    ("03-types", "아트팰리스 146가구, 6개 타입"),
    ("04-half", "3.3㎡당 5,029만원, 서초구 평균의 52%"),
    ("05-week", "이번 주 1,821가구, 전주의 5분의 1"),
    ("06-check", "12월 셋째 주 청약 넣기 전 3가지"),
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

ARTICLE = '''<article data-tags="12월 셋째 주 청약 일정,청약일정,서초 롯데캐슬 아트팰리스,서초 청약,분양가상한제,디에이치 반포124,대신 해모로 클래시움,힐스테이트 울산역리버포레,영등 해모로 에클라임,견본주택">
  <h2>12월 셋째 주 청약 일정, 서울은 서초 한 곳뿐</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 12월 셋째 주 청약 일정, 서울은 서초 한 곳뿐"></span>

  <p><strong>3줄 요약</strong><br>12월 셋째 주(14~20일)에는 전국 8곳에서 1,821가구가 청약 접수를 받습니다. 전주 9,666가구의 5분의 1 수준입니다.<br>서울 아파트 분양은 서초 롯데캐슬 아트팰리스 146가구 한 곳이고, 14일 특별공급, 15일 1순위 해당지역, 16일 기타지역 순서입니다.<br>17일에는 디에이치 반포124 입주자모집공고가 예정돼 있어, 같은 서초구 분양가상한제 단지 두 곳의 일정이 한 주에 겹칩니다.</p>

  <p>12월 셋째 주 청약 일정은 물량만 보면 조용한 주입니다. 부동산 리서치업체 리얼투데이 집계로 14일부터 20일까지 전국 8곳에서 1,821가구가 청약을 받습니다. 지난주 9,666가구보다 7,845가구 적습니다. 조합원 취소분, 민간임대, 공공분양, 통합공공임대 고령자복지주택까지 넣은 숫자이고 행복주택은 뺐습니다.</p>
  <p>대신 물량이 수도권에 몰렸습니다. 1,821가구 가운데 1,671가구(91.8%)가 수도권입니다. 지난주는 세종, 부산 기장, 경북도청 신도시처럼 지방 대단지가 절반을 넘겼는데 이번 주는 반대입니다. 서울에서는 서초구 서초동 서초 롯데캐슬 아트팰리스와 교대역 도무스서초 민간임대 42가구가 접수를 받습니다.</p>
  <p>연말 분양은 보통 이 주를 지나며 더 줄어듭니다. 그래서 이번 주에는 접수 단지보다 18일 견본주택을 여는 지방 단지 네 곳과 17일 공고가 예정된 반포124를 함께 보는 편이 낫습니다. 아래에서 날짜순으로 정리했습니다.</p>

  <h3>12월 셋째 주 청약 일정, 날짜순으로 보면</h3>
  <div class="chart" data-img="카드뉴스 2번 · 12월 셋째 주 청약 일정, 날짜순">
    <h3>12월 셋째 주 청약 달력</h3>
    <h4>아트팰리스 특별공급</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">14일</span>
      <span class="desc">신혼·생애최초 등 특공 접수.</span></div>
    <h4>아트팰리스 1순위 해당지역</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">15일</span>
      <span class="desc">서울 2년 이상 거주자 우선.</span></div>
    <h4>1순위 기타지역 · 17일 2순위</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">16일</span>
      <span class="desc">경기·인천 거주자.</span></div>
    <h4>견본주택 4곳 개관</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">18일</span>
      <span class="desc">평택·부산·울산·익산.</span></div>
    <h4>아트팰리스 당첨자 발표</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">23일</span>
      <span class="desc">계약은 내년 1월 4~6일.</span></div>
    <p class="cap">리얼투데이 집계와 언론 보도(2026년 12월 9~13일) 기준입니다. 단지별 접수 단계와 날짜는 접수 전 청약홈 입주자모집공고에서 확인하십시오.</p>
  </div>
  <p>월요일인 14일은 서초 롯데캐슬 아트팰리스 특별공급으로 시작합니다. 15일에는 1순위 해당지역, 16일에는 1순위 기타지역, 17일에는 2순위 접수가 이어집니다. 해당지역은 서울에 2년 이상 산 사람이고, 경기·인천 거주자는 기타지역으로 16일에 넣습니다.</p>
  <p>17일은 일정이 두 개 겹칩니다. 아트팰리스 2순위 접수 날이면서, 서초구 반포동 디에이치 반포124의 입주자모집공고가 예정된 날입니다. 18일에는 평택, 부산 서구, 울산 울주군, 전북 익산에서 견본주택 네 곳이 문을 엽니다. 이 단지들의 청약은 다음 주 이후로 잡힙니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 기사 제목의 "14일 청약"은 특별공급 날짜입니다. 일반공급으로 넣는 사람은 15일이나 16일이 내 날짜이고, 거주 기간이 2년에 하루라도 모자라면 해당지역이 아니라 기타지역으로 넣어야 합니다. 거주 기간은 공고일 기준으로 셉니다.</p>
  <p>17일 2순위는 청약통장 가입 기간이나 예치금 기준을 채우지 못한 사람도 넣을 수 있는 단계입니다. 다만 1순위에서 공급 가구 수를 넘는 신청이 들어오면 2순위 접수는 열리지 않을 수 있습니다. 서초 분양가상한제 단지라 1순위 마감 가능성이 높으니, 2순위를 기대하기보다 1순위 자격을 먼저 확인하는 편이 현실적입니다.</p>

  <h3>15일 1순위 서초 롯데캐슬 아트팰리스, 146가구 6개 타입</h3>
  <div class="chart" data-img="카드뉴스 3번 · 아트팰리스 146가구, 6개 타입">
    <h3>서초 롯데캐슬 아트팰리스 타입별 공급 (가구)</h3>
    <div class="bar"><label>37㎡B</label>
      <div class="rail"><div class="fill" style="width:100%">31</div></div></div>
    <div class="bar"><label>39㎡B</label>
      <div class="rail"><div class="fill" style="width:100%">31</div></div></div>
    <div class="bar"><label>35㎡</label>
      <div class="rail"><div class="fill gray" style="width:77.4%">24</div></div></div>
    <div class="bar"><label>37㎡A</label>
      <div class="rail"><div class="fill gray" style="width:77.4%">24</div></div></div>
    <div class="bar"><label>37㎡C</label>
      <div class="rail"><div class="fill gray" style="width:71%">22</div></div></div>
    <div class="bar"><label>46㎡</label>
      <div class="rail"><div class="fill gray" style="width:45.2%">14</div></div></div>
    <p class="cap">언론 보도 정리(2026년 12월) 기준이며 특별공급을 포함한 가구 수입니다. 타입별 가구 수는 보도마다 조금씩 달라 공고문 확인이 필요합니다. 막대 길이는 31가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>서초 롯데캐슬 아트팰리스는 서초동 1448번지 일대를 재건축해 지하 5층에서 지상 최고 36층, 2개 동, 835가구로 짓는 단지입니다. 이 가운데 일반분양은 146가구이고, 남부터미널역에서 걸어서 1분 거리라는 점이 홍보 포인트입니다.</p>
  <p>눈여겨볼 것은 면적입니다. 전용 35~46㎡ 소형 6개 타입만 나옵니다. 59㎡나 84㎡는 일반분양에 없습니다. 가장 많은 타입은 37㎡B와 39㎡B로 각각 31가구이고, 가장 큰 46㎡는 14가구뿐입니다. 1인 가구나 신혼부부, 서초에 첫 집을 마련하려는 사람에게 맞춘 구성입니다.</p>
  <p>일반공급의 60%는 추첨으로 뽑습니다. 가점이 낮은 사람도 기회가 있다는 뜻입니다. 추첨 물량보다 신청자가 많으면 그중 75%를 무주택 세대 구성원에게 먼저 배정합니다. 1순위는 수도권에 사는 만 19세 이상 무주택 또는 1주택 세대주로, 청약통장 가입 2년 이상과 지역별 예치금 기준을 채워야 합니다.</p>

  <h3>3.3㎡당 5,029만원, 서초구 평균의 52%</h3>
  <div class="chart" data-img="카드뉴스 4번 · 3.3㎡당 5,029만원, 서초구 평균의 52%">
    <h3>3.3㎡당 가격 비교 (만원)</h3>
    <div class="bar"><label>서초구 평균 매매</label>
      <div class="rail"><div class="fill gray" style="width:100%">9,616</div></div></div>
    <div class="bar"><label>아트팰리스 분양가</label>
      <div class="rail"><div class="fill" style="width:52.3%">5,029</div></div></div>
    <p class="cap">롯데건설 제시 자료를 인용한 언론 보도(2026년 12월) 기준입니다. 서초구 평균은 구 전체 아파트 평균 매매가이며 단지 주변 실거래와 직접 비교한 값이 아닙니다. 막대 길이는 9,616만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>'시세 반값'이라는 말은 이 숫자에서 나왔습니다. 분양가상한제가 적용돼 3.3㎡당 평균 분양가가 5,029만원이고, 롯데건설이 제시한 서초구 아파트 평균 매매가 9,616만원의 52.3%입니다. 다만 서초구 평균에는 반포·잠원의 대형 신축이 섞여 있습니다. 소형 위주인 이 단지와 그대로 비교하면 차익이 커 보일 수 있으니, 같은 면적대 주변 거래와 따로 견줘 보는 편이 정확합니다.</p>
  <p>돈 계산은 이렇습니다. 46㎡ 분양가가 11억7,340만원이라면 계약금 10%는 1억1,734만원입니다. 이 단지는 중도금 없이 잔금 90%, 10억5,606만원을 입주 전에 내는 구조라고 알려졌습니다. 규제지역 주택담보대출비율(LTV) 40%를 가정하면 대출은 4억6,936만원이고, 나머지 7억404만원 정도를 자기 돈으로 채워야 합니다. 생애최초 여부와 소득, 잔금 시점의 대출 규제에 따라 이 숫자는 크게 달라집니다.</p>

  <h3>이번 주 물량 1,821가구, 수도권이 92%</h3>
  <div class="chart" data-img="카드뉴스 5번 · 이번 주 1,821가구, 전주의 5분의 1">
    <h3>최근 4주 전국 청약 물량 (가구)</h3>
    <div class="bar"><label>12월 둘째 주</label>
      <div class="rail"><div class="fill gray" style="width:100%">9,666</div></div></div>
    <div class="bar"><label>11월 넷째 주</label>
      <div class="rail"><div class="fill gray" style="width:65.1%">6,295</div></div></div>
    <div class="bar"><label>12월 첫째 주</label>
      <div class="rail"><div class="fill gray" style="width:43.6%">4,215</div></div></div>
    <div class="bar"><label>12월 셋째 주</label>
      <div class="rail"><div class="fill" style="width:18.8%">1,821</div></div></div>
    <p class="cap">리얼투데이 주간 집계(2026년 11월 21일~12월 13일 보도) 기준입니다. 막대 길이는 9,666가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>최근 4주를 놓고 보면 이번 주가 가장 적습니다. 11월 넷째 주 6,295가구, 12월 첫째 주 4,215가구, 둘째 주 9,666가구에 이어 셋째 주는 1,821가구입니다. 연말에 분양 일정을 내년으로 넘기는 단지가 많아 이런 흐름은 해마다 비슷하게 나타납니다.</p>
  <p>18일 견본주택을 여는 지방 단지는 부산 서구 대신 해모로 클래시움(일반분양 258가구), 울산 울주군 힐스테이트 울산역리버포레(436가구), 전북 익산 영등 해모로 에클라임(393가구), 그리고 경기 평택 한 곳입니다. 견본주택을 연 뒤 보통 일주일 안팎에 청약이 잡히니, 이 지역 실수요자라면 다음 주 청약 일정에서 다시 보게 될 단지들입니다.</p>

  <h3>17일 공고 예정 디에이치 반포124, 같은 서초구 분상제</h3>
  <p>이번 주 접수 단지는 아니지만 검색이 가장 많이 몰리는 곳은 디에이치 반포124입니다. 서초구 분양가심사위원회가 4일 3.3㎡당 9,768만원으로 정한 일반분양가는 아트팰리스보다 4,739만원 높습니다. 같은 서초구, 같은 분양가상한제 단지인데 입지와 면적, 택지비 차이가 이만큼 벌어집니다. 집 한 채 값으로 보면 반포124 84㎡ 예상가 약 33억2,000만원은 아트팰리스 46㎡ 11억7,340만원의 2.8배입니다.</p>
  <p>반포124 일반분양은 특별공급 930가구와 일반공급 871가구를 합쳐 1,801가구입니다. 보도된 일정은 17일 공고, 28일 특별공급이고 1순위 날짜와 당첨자 발표일은 공고문에서 나옵니다. 두 단지를 모두 노리는 사람이 챙길 점은 재당첨 제한입니다. 23일 아트팰리스에 당첨되면 분양가상한제 주택 당첨자로서 재당첨 제한을 받을 수 있고, 이것이 반포124 청약에 어떻게 걸리는지는 17일 공고문의 신청 자격 조항에서 확인해야 합니다.</p>

  <h3>12월 셋째 주 청약 일정, 넣기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 12월 셋째 주 청약 넣기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="dw31214-06-check.png" src="../images/cards/report/dw31214-06-check.png" alt="체크포인트 카드 · 1. 내 접수일, 2. 잔금 90%, 3. 반포124와 겹침" loading="lazy" width="1080" height="1080">
    <figcaption>이번 주 청약을 넣기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>내 접수일</strong>. 특공 14일, 서울 2년 이상 거주 15일, 경기·인천 16일입니다. 거주 기간은 공고일 기준입니다.</li>
    <li><strong>잔금 90%</strong>. 중도금이 없어 계약금 뒤 한 번에 큰돈이 듭니다. 46㎡면 잔금이 10억원을 넘습니다.</li>
    <li><strong>반포124와 겹침</strong>. 아트팰리스 당첨 뒤 재당첨 제한이 반포124에 걸리는지 17일 공고문에서 확인하십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>12월 셋째 주 청약 일정</strong>은 전국 8곳 1,821가구로 전주의 5분의 1이고, 91.8%가 수도권입니다. 서울 아파트 분양은 서초 롯데캐슬 아트팰리스 146가구 한 곳으로 14일 특공, 15일 1순위 해당지역, 16일 기타지역, 23일 발표입니다. <span class="mark">3.3㎡당 5,029만원으로 서초구 평균의 52%지만, 잔금 90%를 한 번에 내는 구조라 자금 계획이 먼저입니다.</span> 17일에는 디에이치 반포124 공고가 예정돼 있습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 접수일·분양가·타입별 가구 수는 언론 보도 기준이며, 최종 일정과 자격은 청약홈과 각 단지 입주자모집공고에서 확인하십시오. 대출 금액은 LTV 40%를 가정한 예시이며 디에이치 반포124 일정은 공고 전 예정입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 리얼투데이 12월 셋째 주 분양 집계(2026-12-12~13 보도, 아시아경제·딜사이트·대한경제·위클리오늘) · 서초 롯데캐슬 아트팰리스 분양 보도(2026-12-07~11, 한국경제·서울경제·이뉴스투데이) · 디에이치 반포124 분양가 확정 보도(2026-12-04, MTN 등) · 청약홈<br>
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
KW = "12월 셋째 주 청약 일정"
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
