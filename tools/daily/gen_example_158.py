# -*- coding: utf-8 -*-
"""리포트 #158 (2026-12-13 일 데일리) 성북구 전세 갱신 끝나면, 같은 집에 1억5천만원 더. #157 을 복제해 교체한다.

메인 검색어: 성북구 전세
틀: 비교형 (일요일 전월세·실거래 사례). 갱신 보증금 vs 신규 보증금 비교 막대가 주인공.
핫이슈 훑기: 48시간 안에 3개 매체 이상 같은 단지·사건 없음(청량리 줍줍 4만4,669명은 12/3 파이낸셜뉴스 1곳, 반포124 는 #152·#147 에서 다룸) → 없음.
중복 확인: 최근 7편(장미·주담대·세종·토허·목동8·청약 묶음·압구정) 중 전세 글 없음. #148(12/4) 은 매매 하락 주의형, #141(11/28) 은 송파 vs 성북 주간 변동.
  오늘은 '갱신권 쓴 계약 92건 실거래 비교'라는 새 숫자가 있어 다른 글이다.

수치와 검산
  사건일과 오늘의 간격: 부동산원 12/7 기준 발표 12/10 → 3일 · 헤럴드경제 성북 92건 분석 12월 둘째 주 → 1주 이내.
  헤럴드경제: 2024년 12월 성북구 갱신청구권 사용 전세 92건 · 58개 유형 · 56개(96.6%) 신규가 더 높음
    · 갱신 평균 4억5,567만 → 신규 평균 6억766만 (+1억5,199만, +33.4%) · 2년(24개월) 저축 시 월 약 633만
    · 50% 넘게 오른 유형 15개(25.9%) · 3억 이상 차이 6개
  부동산원 12/7 기준: 서울 전세 +0.10%, 96주 연속 · 전세지수 104.03 > 2022년 1월 103.83
    · 올해 누적 전세 9.78% (작년 같은 기간 3.21%) · 매매 누적 8.86% · 매매 2주 연속 하락
    · 성북 17.43 노원 16.43 도봉 13.49 강북 12.74 · 동북권 13.72
  헤럴드경제(부동산원): 성북 평균 전셋값 2025.9 4억6,441만 → 2026.9 5억3,994만 (16.3%)
  대시보드 세로 (17.43 → 86): 9.78 48.3 · 12.74 62.9 · 13.49 66.6 · 16.43 81.1
  카드2 (60,766 → 100): 45,567 75.0 · 카드3 세로 (56 → 86): 15 23.0 · 6 9.2
  카드5 (9.78 → 100): 8.86 90.6 · 3.21 32.8
  예시: 1억5,199만 × 연 4%(가정) ÷ 12 = 약 51만원

단정하지 않은 것
  · 92건 분석은 헤럴드경제 집계 · 개별 단지·평형 값은 실거래가 공개시스템에서 확인
  · 갱신청구권 재사용 여부는 개인 계약 이력마다 다르다 → 계약서·임대인 확인
  · 금리 4% 는 가정
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-12-jamsil-jangmi.html"
SLUG, PRE = "2026-12-13-seongbuk-jeonse", "sbj"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 158, "2026-12-13"
PREV_SLUG = "jamsil-jangmi"
BANNED = ["장미", "jmr-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "성북구 전세 갱신 끝나면, 같은 집에 1억5천만원 더"
DESC = ("성북구에서 2년 전 갱신청구권을 쓴 전세 92건을 보면 평균 보증금이 4억5,567만원에서 신규 6억766만원으로 올랐습니다. "
        "58개 유형 중 56개가 올랐고, 서울 전셋값은 96주째 상승 중입니다. 재계약 전에 볼 숫자를 비교해 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="갱신 평균 4억5,567만원 → 신규 6억766만원. 58개 유형 중 56개 상승, 성북구 올해 전셋값 17.43%.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">성북구 전세 갱신 끝나면,<br>같은 집에 1억5천만원 더</h1>
  <p class="sub"><strong>성북구 전세</strong>에서 2년 전 갱신청구권을 쓴 집은 이번에 더 쓸 카드가 없습니다. <span class="mark">같은 유형의 신규 전세 보증금은 평균 6억766만원으로, 2년 전 갱신 때보다 1억5,199만원 높습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 갱신 vs 신규</div><div class="kw">+1억5,199만</div>
      <p>성북구 92건, <strong>평균 차이</strong>.</p></div>
    <div class="kcard"><div class="hot">오른 유형</div><div class="kw">56/58</div>
      <p><strong>96.6%</strong>가 신규 보증금이 더 높다.</p></div>
    <div class="kcard"><div class="hot">성북 올해 누적</div><div class="kw">17.43%</div>
      <p>서울 25개 구 중 <strong>1위</strong>.</p></div>
    <div class="kcard"><div class="hot">서울 전셋값</div><div class="kw">96주</div>
      <p>12월 첫째 주까지 <strong>연속 상승</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>올해 아파트 전셋값 누적 상승률 (%)</h3>
    <span class="badge">12월 7일 기준</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:48.3%">9.78</div><div class="barv" style="--h:48.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:62.9%">12.74</div><div class="barv" style="--h:62.9%"></div></div>
      <div class="col dim"><div class="v" style="--h:66.6%">13.49</div><div class="barv" style="--h:66.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:81.1%">16.43</div><div class="barv" style="--h:81.1%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">17.43</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>서울</span><span>강북</span><span>도봉</span><span>노원</span><span>성북</span></div>
    <p class="cap">한국부동산원 주간 아파트 가격동향 2026년 12월 7일 기준(12월 10일 발표, 언론 보도) 올해 누적 상승률입니다. 막대 길이는 최댓값 17.43%를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 성북구 전세 갱신 끝나면, 같은 집에 1억5천만원 더"),
    ("02-compare", "2년 전 갱신 vs 지금 신규"),
    ("03-types", "58개 유형 중 56개가 올랐다"),
    ("04-save", "매달 633만원을 모아야 하는 셈"),
    ("05-seoul", "전셋값이 집값보다 더 올랐다"),
    ("06-check", "성북구 전세, 재계약 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="성북구 전세,성북구 아파트 전세,전세 재계약,계약갱신청구권,전세 갱신 만료,서울 전셋값,노원구 전세,전세 보증금,전세가격지수,동북권 전세">
  <h2>성북구 전세 갱신 끝나면, 같은 집에 1억5천만원 더</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 성북구 전세 갱신 끝나면, 같은 집에 1억5천만원 더"></span>

  <p><strong>3줄 요약</strong><br>성북구 전세에서 2년 전 갱신청구권을 쓴 92건을 보면, 같은 유형의 신규 보증금이 평균 1억5,199만원 높습니다.<br>58개 유형 가운데 56개가 올랐고, 성북구 전셋값은 올해만 17.43% 올라 서울에서 가장 많이 뛰었습니다.<br>갱신권을 이미 쓴 세입자는 이번 만기에 5% 상한을 쓸 수 없으니 재계약 조건을 미리 따져 봐야 합니다.</p>

  <p>성북구 전세가 서울에서 가장 빠르게 오르고 있습니다. 한국부동산원 12월 첫째 주(7일 기준) 조사에서 성북구 아파트 전셋값은 올해 들어 17.43% 올랐습니다. 노원구 16.43%, 도봉구 13.49%, 강북구 12.74%가 그 뒤를 이었고, 상위 네 곳이 모두 동북권입니다. 서울 전체 누적은 9.78%입니다. <span class="mark">이번 달은 2년 전 갱신한 계약의 만기가 돌아오는 때라, 실제 계약 숫자로 얼마나 더 드는지 비교해 봤습니다.</span></p>

  <h3>성북구 전세, 2년 전 갱신 4억5,567만원 vs 지금 신규 6억766만원</h3>
  <div class="chart" data-img="카드뉴스 2번 · 2년 전 갱신 vs 지금 신규">
    <h3>성북구 갱신 계약 92건, 평균 보증금 (만원)</h3>
    <div class="bar"><label>2024년 12월 갱신</label>
      <div class="rail"><div class="fill gray" style="width:75%">45,567</div></div></div>
    <div class="bar"><label>지금 신규</label>
      <div class="rail"><div class="fill" style="width:100%">60,766</div></div></div>
    <p class="cap">헤럴드경제가 국토교통부 실거래가 공개시스템의 2024년 12월 성북구 아파트 전세계약 중 계약갱신청구권을 쓴 92건을 같은 유형의 최근 신규 계약과 비교한 결과(2026년 12월 보도)입니다. 막대 길이는 6억766만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>결론부터 말하면, 같은 집에 계속 살려면 평균 1억5,199만원이 더 필요합니다. 헤럴드경제가 2024년 12월 성북구에서 갱신청구권을 쓴 아파트 전세 92건을 골라, 같은 단지·같은 면적의 최근 신규 계약과 나란히 놓은 결과입니다. 갱신 때 평균 4억5,567만원이던 보증금이 신규로는 6억766만원입니다. 33% 넘게 오른 셈입니다.</p>
  <p>이 비교가 의미 있는 이유는 같은 집끼리 맞췄기 때문입니다. 구 평균 전셋값은 새 아파트가 들어오거나 거래가 큰 평형에 몰리면 흔들립니다. 갱신 계약과 신규 계약을 유형별로 짝지으면 그런 착시가 줄어듭니다. 한국부동산원 통계로 본 성북구 평균 전셋값도 지난해 9월 4억6,441만원에서 올해 9월 5억3,994만원으로 16.3% 올랐습니다. 방향은 같고, 실제 계약에서는 폭이 더 큽니다.</p>
  <p>2년 전 갱신 계약은 대부분 5% 상한에 묶여 있었습니다. 그래서 그때 보증금은 시세보다 낮았고, 이번에 시세로 다시 맞추면 차이가 한꺼번에 드러납니다. 이 금액이 바로 세입자가 이번 만기에 마주하는 숫자입니다.</p>

  <h3>58개 유형 중 56개가 올랐다</h3>
  <div class="colchart" data-img="카드뉴스 3번 · 58개 유형 중 56개가 올랐다">
    <h3>성북구 갱신 계약 58개 유형 (개)</h3>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:86%">56</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:23%">15</div><div class="barv" style="--h:23%"></div></div>
      <div class="col dim"><div class="v" style="--h:9.2%">6</div><div class="barv" style="--h:9.2%"></div></div>
    </div>
    <div class="collbl"><span>신규가 더 높다</span><span>50% 넘게 올랐다</span><span>3억 넘게 차이</span></div>
    <p class="cap">헤럴드경제 2026년 12월 보도 기준입니다. 단지·면적이 같은 계약을 한 유형으로 묶었습니다. 막대 길이는 56개를 기준으로 맞췄습니다.</p>
  </div>
  <p>올랐다는 건 일부 단지 이야기가 아닙니다. 58개 유형 가운데 56개, 96.6%에서 신규 보증금이 갱신 때보다 높았습니다. 내렸거나 같은 유형은 두 곳뿐이었습니다.</p>
  <p>오른 폭도 작지 않습니다. 보증금이 50% 넘게 오른 유형이 15개로 네 곳 중 한 곳꼴(25.9%)입니다. 갱신 때와 신규 사이 차이가 3억원을 넘는 유형도 6개였습니다. 기사에 나온 한 30대 직장인은 4년 전 3억3,000만원에 들어간 집의 전셋값이 지난달 말 6억원까지 올랐다고 했습니다.</p>
  <p>내 집이 어느 쪽인지는 직접 확인하는 게 빠릅니다. 국토교통부 실거래가 공개시스템에서 단지와 면적을 고르면 최근 전세 계약일과 보증금이 나옵니다. 계약 구분 칸에 '갱신'과 '신규'가 따로 표시되니, 신규만 골라 최근 석 달 값을 보면 집주인이 부를 금액을 짐작할 수 있습니다.</p>
  <p>평균으로 보면 2년 전 보증금에서 33.4% 오른 셈입니다. 같은 비율을 대입하면 4억원 전세는 약 5억3,000만원, 3억원 전세는 약 4억원이 됩니다. 실제 오른 폭은 유형마다 달라 이 계산은 참고용입니다.</p>

  <h3>성북구 전세 1억5,199만원, 매달 633만원을 모아야 하는 셈</h3>
  <div class="chart" data-img="카드뉴스 4번 · 매달 633만원을 모아야 하는 셈">
    <h3>1억5,199만원을 마련하려면</h3>
    <h4>2년 동안 모은다면</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">633만원</span>
      <span class="desc">매달, 24개월 동안.</span></div>
    <h4>전세대출로 빌린다면 (연 4% 가정)</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">약 51만원</span>
      <span class="desc">매달 늘어나는 이자.</span></div>
    <p class="cap">1억5,199만원 ÷ 24개월, 1억5,199만원 × 연 4% ÷ 12개월로 단순 계산했습니다. 금리 4%는 가정이며 실제 금리·한도는 소득과 상품마다 다릅니다.</p>
  </div>
  <p>1억5,199만원을 2년 안에 대출 없이 모으려면 매달 약 633만원을 저축해야 합니다. 맞벌이 가구라도 쉽지 않은 금액입니다. 그래서 현실에서는 대부분 전세대출을 늘리거나 월세를 섞는 쪽을 고릅니다.</p>
  <p>대출로 메운다고 가정해 보겠습니다. 늘어난 1억5,199만원을 연 4%로 빌리면 이자만 매달 약 51만원이 더 나갑니다. 월세로 바꾸면 집주인이 정하는 전환율에 따라 부담이 달라지고, 보통 대출 이자보다 높게 잡힙니다. 어느 쪽이 싼지는 내 대출 한도와 금리를 먼저 받아 봐야 비교할 수 있습니다.</p>
  <p>보증금 일부를 월세로 돌리는 반전세도 흔한 선택지입니다. 매달 내는 돈은 늘지만 목돈 부담은 줄어듭니다. 전환 금액과 월세는 집주인과 합의하는 부분이라, 대출 이자로 계산한 51만원과 나란히 놓고 어느 쪽이 덜 드는지 따져 보면 됩니다.</p>
  <p>대출 한도도 변수입니다. 수도권 전세대출은 보증기관 보증 비율과 소득 요건에 따라 한도가 정해지고, 최근 몇 달 사이 규정이 여러 번 바뀌었습니다. 은행 창구나 주택도시보증공사·한국주택금융공사 누리집에서 내 조건으로 한도를 먼저 조회해 두는 게 순서입니다.</p>

  <h3>서울 전셋값 96주째, 집값보다 더 올랐다</h3>
  <div class="chart" data-img="카드뉴스 5번 · 전셋값이 집값보다 더 올랐다">
    <h3>서울 아파트 누적 상승률 (%)</h3>
    <div class="bar"><label>올해 전세</label>
      <div class="rail"><div class="fill" style="width:100%">9.78</div></div></div>
    <div class="bar"><label>올해 매매</label>
      <div class="rail"><div class="fill gray" style="width:90.6%">8.86</div></div></div>
    <div class="bar"><label>작년 같은 기간 전세</label>
      <div class="rail"><div class="fill gray" style="width:32.8%">3.21</div></div></div>
    <p class="cap">한국부동산원 주간 아파트 가격동향 2026년 12월 7일 기준(12월 10일 발표, 파이낸셜뉴스 등 보도)입니다. 막대 길이는 9.78%를 기준으로 맞췄습니다.</p>
  </div>
  <p>성북구만의 일이 아닙니다. 서울 아파트 전셋값은 12월 첫째 주 0.10% 올라 96주 연속 상승했습니다. 역대 세 번째로 긴 연속 상승입니다. 올해 누적 상승률은 9.78%로, 지난해 같은 기간 3.21%의 세 배 가까이 됩니다.</p>
  <p>눈여겨볼 점은 매매와의 차이입니다. 같은 기간 서울 매매가격 누적 상승률은 8.86%로 전세보다 낮고, 매매는 최근 2주 연속 내렸습니다. 집값은 식는데 전셋값은 계속 오르는 모양입니다. 서울 전세가격지수는 104.03으로 2022년 1월의 종전 최고치 103.83도 넘어섰습니다.</p>
  <p>권역으로 나누면 동북권이 13.72%로 서울 5개 권역 가운데 가장 많이 올랐습니다. 성북·노원·도봉·강북이 모두 이 권역입니다. 강남권 매매가 내리는 동안 전세는 외곽에서 더 빠르게 오른 셈이라, 집값 하락 소식만 보고 전세 구하기도 쉬워졌다고 생각하면 계산이 어긋납니다.</p>
  <p>보도들은 내년 상반기 서울 입주 물량이 적고 재건축 이주 수요가 대기 중이며, 계약갱신 만료가 몰려 있다는 점을 이유로 듭니다. 다만 모든 단지가 오르는 건 아니고, 일부 지역에서는 보증금을 낮춘 계약도 나옵니다. 다음 주간 통계는 12월 17일 발표됩니다.</p>

  <h3>갱신권을 이미 쓴 세입자가 헷갈리는 점</h3>
  <p>가장 많이 묻는 건 "한 번 더 5%만 올려 달라고 할 수 있나"입니다. 주택임대차보호법의 계약갱신청구권은 한 번만 쓸 수 있습니다. 2년 전에 썼다면 이번 만기에는 법이 정한 5% 상한을 다시 요구할 수 없고, 보증금은 집주인과 새로 합의해야 합니다.</p>
  <p>반대로 2년 전에 갱신권을 쓰지 않고 합의로 재계약했다면 아직 쓸 수 있는 경우가 있습니다. 계약서에 갱신청구권 사용 여부가 적혀 있는지 먼저 보고, 애매하면 집주인과 확인해 두는 게 좋습니다. 개인 계약 이력에 따라 답이 달라지니 일반론으로 판단하지 않는 게 안전합니다.</p>
  <p>시간도 챙겨야 합니다. 재계약이든 이사든 만기 6개월 전부터 2개월 전 사이에 의사를 주고받는 게 원칙입니다. 이 기간에 양쪽 모두 아무 말이 없으면 같은 조건으로 2년 계약이 다시 시작된 것으로 봅니다(묵시적 갱신). 이때 세입자는 언제든 해지를 통보할 수 있고, 통보 뒤 3개월이 지나면 효력이 생깁니다. 만기 6개월 전 날짜를 달력에 적어 두는 게 좋습니다. 이사를 고민한다면 성북구와 붙어 있는 구의 같은 면적 신규 전세를 함께 봐 두면 비교가 됩니다. 다만 노원·도봉·강북도 올해 12~16%대로 올라, 동북권 안에서 옮겨 다니는 것만으로 부담이 크게 줄지는 않습니다.</p>

  <h3>성북구 전세, 재계약 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 성북구 전세, 재계약 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="sbj-06-check.png" src="../images/cards/report/sbj-06-check.png" alt="체크포인트 카드 · 1. 내 집 신규 시세, 2. 갱신권 사용 여부, 3. 대출 한도 먼저" loading="lazy" width="1080" height="1080">
    <figcaption>성북구 전세 재계약 전에 볼 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>내 집 신규 시세</strong>. 실거래가 공개시스템에서 같은 단지·면적의 '신규' 계약만 골라 최근 석 달 값을 봅니다.</li>
    <li><strong>갱신권 사용 여부</strong>. 2년 전 계약서에 갱신청구권을 썼는지 확인합니다. 이미 썼다면 5% 상한은 없습니다.</li>
    <li><strong>대출 한도 먼저</strong>. 늘어날 금액을 대출로 메울 수 있는지 은행·보증기관에서 미리 조회합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>성북구 전세</strong>는 2년 전 갱신 때 평균 4억5,567만원이던 보증금이 같은 유형 신규로는 6억766만원입니다. 58개 유형 중 56개가 올랐고, 성북구 전셋값은 올해 17.43%로 서울에서 가장 많이 뛰었습니다. <span class="mark">갱신권을 이미 쓴 계약이라면 이번 만기에는 상한이 없으니, 신규 시세와 대출 한도를 먼저 확인한 뒤 협상에 들어가는 게 순서입니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 92건 비교는 언론사 집계이며 개별 단지·평형의 값은 다를 수 있습니다. 대출 이자는 연 4%를 가정한 단순 계산입니다. 계약갱신청구권 사용 여부와 대출 한도는 계약서·금융기관에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 한국부동산원 주간 아파트 가격동향(2026-12-10 발표) · 헤럴드경제(2026-12, 성북구 갱신 계약 92건 분석) · 파이낸셜뉴스 · 서울경제 · YTN(2026-12-10~11) · 국토교통부 실거래가 공개시스템<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''

exec(open("/tmp/claude-0/-home-user-mynews/6fd9f8de-0fe6-57ce-943d-ec3bb322fc9a/scratchpad/g_tail.py", encoding="utf-8").read())

for v, h in ((9.78, 48.3), (12.74, 62.9), (13.49, 66.6), (16.43, 81.1)):
    assert round(v / 17.43 * 86, 1) == h, (v, h)
assert round(45567 / 60766 * 100, 1) == 75.0
for v, h in ((15, 23.0), (6, 9.2)):
    assert round(v / 56 * 86, 1) == h
for v, h in ((8.86, 90.6), (3.21, 32.8)):
    assert round(v / 9.78 * 100, 1) == h
assert 60766 - 45567 == 15199 and round(15199 / 24) == 633 and round(15199 * 0.04 / 12) == 51
assert round(56 / 58 * 100, 1) == 96.6 and round(15 / 58 * 100, 1) == 25.9
KW = "성북구 전세"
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
