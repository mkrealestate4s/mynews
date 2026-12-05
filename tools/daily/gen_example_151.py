# -*- coding: utf-8 -*-
"""리포트 #151 (2026-12-06 일 · 전월세·실거래 비교형) 압구정 현대 185억 거래, 실거래가 공개 누락. #150 포스트에 얹었다.

메인 검색어: 압구정 현대 185억
글 종류: 비교형(일요일 실거래 사례). 핫이슈 훑기: 새 청약 핫이슈 없음(청량리 롯데캐슬 줍줍은 12/3 결과 기사, #148 때 제외).

수치와 검산
  사건일과 오늘의 간격: 누락 보도 12/1 → 5일 · 공개 12/2(보도 다음 날, 헤럴드경제 후속) → 4일.
  현대7차 76동 245.2㎡ 12층 185억 · 계약 7/4 · 등기 접수 10/30 · 12/1까지 미공개 · 압구정 재건축 단지 역대 최고가(보도)
  현대2차 10동 196.84㎡ 15층 120억5,000만 · 계약 9/14 · 등기 접수 11/27 · 직전 같은 동·면적·층 5/22 102억 → +18억5,000만
  계약→공개: 7/4 → 12/2 = 27+31+30+31+30+2 = 151일 · 신고 기한 계약 후 30일(부동산 거래신고법)
  3.3㎡당(전용 기준 단순 계산): 185억/245.2=7,545만/㎡ ×3.3058 = 2억4,942만 ≈ 2억4,900만
     120.5억/196.84=6,122만 → 2억237만 ≈ 2억200만 · 102억/196.84=5,182만 → 1억7,130만 ≈ 1억7,100만
  대시보드 세로 (185 → 86%): 120.5 → 56.0 · 102 → 47.4
  카드4 가로 3.3㎡당 (2.49 → 100): 2.02 → 81.1 · 1.71 → 68.7
  카드3 가로 (120.5 → 100): 102 → 84.6
  상승률 18.5/102 = 18.1%
  예시: 취득세 1주택 85㎡ 초과 9억 초과 3%+지방교육세 0.3%+농특세 0.2% = 3.5% → 185억 × 3.5% = 6억4,750만

단정하지 않은 것
  · 누락 원인: 국토부는 "같은 지번 여러 단지 매핑 오류 가능성"이라고만 함 · 120억5,000만 거래 공개 여부: 확인 못 함
  · 부동산원 통계 반영 여부: 불분명(보도) · 매수인·자금: 자료 없음 · 다주택 취득세: 개인별
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-05-gtx-de-route.html"
SLUG, PRE = "2026-12-06-apgujeong-185", "apg1206"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 151, "2026-12-06"
PREV_SLUG = "gtx-de-route"
BANNED = ["GTX", "철도망", "부천"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "압구정 현대 185억 거래, 실거래가엔 왜 안 떴나"
DESC = ("압구정 현대7차 245.2㎡가 7월 4일 185억원에 팔렸는데 12월 1일까지 실거래가 공개시스템에 나오지 않았습니다. "
        "현대2차 196.84㎡ 120억5,000만원 거래도 보도됐습니다. 직전 거래와 3.3㎡당 값을 비교하고, 실거래가를 볼 때 주의할 점을 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="현대7차 185억(7/4 계약) 151일 만에 공개, 현대2차 120억5,000만원은 넉 달 전보다 18억5,000만원 높았다. 국토부는 매핑 오류 가능성이라고 설명.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">압구정 185억,<br>151일 만에 공개</h1>
  <p class="sub"><strong>압구정 현대 185억</strong> 거래가 계약 다섯 달 가까이 실거래가 공개시스템에 나오지 않았습니다. 같은 구역 현대2차 120억5,000만원 거래도 보도됐습니다. <span class="mark">국토부는 전산 연계 오류 가능성을 말했지만 원인은 아직 확인되지 않았습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/1</div><div class="kw">185억</div>
      <p>현대7차 245.2㎡ <strong>역대 최고가</strong>.</p></div>
    <div class="kcard"><div class="hot">계약→공개</div><div class="kw">151일</div>
      <p>신고 기한은 <strong>30일</strong>.</p></div>
    <div class="kcard"><div class="hot">현대2차</div><div class="kw">120.5억</div>
      <p>넉 달 만에 <strong>+18.5억</strong>.</p></div>
    <div class="kcard"><div class="hot">3.3㎡당</div><div class="kw">2.49억</div>
      <p>전용 기준 <strong>단순 계산</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>압구정 현대 보도된 거래 3건 (억원)</h3>
    <span class="badge">185억은 102억의 1.8배</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:47.4%">102</div><div class="barv" style="--h:47.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:56%">120.5</div><div class="barv" style="--h:56%"></div></div>
      <div class="col"><div class="v" style="--h:86%">185</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>2차 5월</span><span>2차 9월</span><span>7차 7월</span></div>
    <p class="cap">헤럴드경제 보도(2026년 12월 1~2일) 기준입니다. 현대2차는 196.84㎡, 현대7차는 245.2㎡로 면적이 달라 값을 바로 비교하기는 어렵습니다. 막대 길이는 최댓값 185억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 압구정 현대 185억 거래, 실거래가엔 왜 안 떴나"),
    ("02-dates", "압구정 현대 185억, 계약부터 공개까지 151일"),
    ("03-hd2", "현대2차, 넉 달 만에 18억5,000만원"),
    ("04-pyeong", "3.3㎡당으로 바꾸면"),
    ("05-why", "실거래가가 늦게 뜨는 이유"),
    ("06-check", "실거래가 보고 집 보러 가기 전 3가지"),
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

ARTICLE = '''<article data-tags="압구정 현대 185억,압구정현대,압구정현대7차,압구정현대2차,압구정재건축,실거래가,실거래가공개시스템,신고가,강남아파트,토지거래허가구역">
  <h2>압구정 현대 185억 거래, 실거래가엔 왜 안 떴나</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 압구정 현대 185억 거래, 실거래가엔 왜 안 떴나"></span>

  <p><strong>3줄 요약</strong><br>압구정 현대7차 245.2㎡가 7월 4일 185억원에 팔렸는데, 12월 1일까지 국토교통부 실거래가 공개시스템에 나오지 않았습니다.<br>같은 구역 현대2차 196.84㎡도 9월 14일 120억5,000만원에 팔려, 넉 달 전 같은 동·면적·층 거래보다 18억5,000만원 높았습니다.<br>국토부는 같은 지번에 단지가 여러 개라 생긴 전산 연계 오류일 수 있다고 설명했지만, 실제 원인은 아직 확인되지 않았습니다.</p>

  <p>압구정 현대 185억 거래가 이번 주 부동산 기사에서 가장 많이 오르내린 숫자입니다. 서울 강남구 압구정동 현대7차 76동 전용 245.2㎡ 12층이 지난 7월 4일 185억원에 매매계약을 맺었고, 10월 30일 소유권이전등기까지 접수됐습니다. 압구정 재건축 단지를 통틀어 역대 최고가라는 보도가 나왔습니다. <span class="mark">그런데 이 거래는 12월 1일까지 실거래가 공개시스템에 보이지 않았습니다.</span></p>
  <p>헤럴드경제가 12월 1일 이 사실을 처음 보도했고, 다음 날 후속 기사에서 보도 하루 만에 거래가 공개됐다고 전했습니다. 계약일부터 따지면 151일이 걸린 셈입니다. 부동산 거래 신고는 계약일로부터 30일 안에 해야 하니, 신고 기한의 다섯 배 가까운 시간 동안 시장에서 보이지 않는 거래였습니다.</p>
  <p>이 일이 압구정 집주인만의 이야기가 아닌 이유가 있습니다. 집을 사고팔 때, 전세 시세를 가늠할 때, 은행이 담보 가치를 볼 때 모두 실거래가를 기준으로 삼습니다. 공개시스템에 빠진 거래가 있다면 같은 단지의 다른 사람들은 실제보다 낮은 시세를 보고 판단하게 됩니다. 반대로 공개가 늦은 신고가가 한꺼번에 뜨면 호가가 따라 뛰기도 합니다.</p>

  <h3>압구정 현대 185억, 계약부터 공개까지 151일</h3>
  <div class="chart" data-img="카드뉴스 2번 · 압구정 현대 185억, 계약부터 공개까지 151일">
    <h3>압구정 현대7차 185억 거래 흐름</h3>
    <h4>매매계약</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">7월 4일</span>
      <span class="desc">245.2㎡ 12층.</span></div>
    <h4>소유권이전등기 접수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">10월 30일</span>
      <span class="desc">등기까지 마쳤다.</span></div>
    <h4>누락 보도 → 공개</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 2일</span>
      <span class="desc">계약 후 151일.</span></div>
    <p class="cap">헤럴드경제 보도(2026년 12월 1~2일) 기준입니다. 공개 날짜는 후속 보도 제목("보도 하루 뒤 공개") 기준이며, 국토부의 공식 공개 경위 설명은 확인하지 못했습니다.</p>
  </div>
  <p>결론부터 말하면 거래 자체는 정상적으로 신고된 것으로 보입니다. 강남구청 관계자는 이 거래가 토지거래허가와 실거래 신고 절차를 모두 마쳤고 거래계약신고필증도 발급됐다고 밝혔습니다. 관련 전산 자료는 국토부로 넘겼다고 했습니다. 신고는 됐는데 공개시스템에만 나오지 않았다는 이야기입니다.</p>
  <p>압구정은 토지거래허가구역이라 거래 순서가 한 단계 더 깁니다. 계약 전에 구청 허가를 받고, 허가가 나면 계약하고 신고하는 식입니다. 그래서 계약일과 등기일 사이가 길어지는 경우는 흔하지만, 신고까지 마친 거래가 공개시스템에 몇 달씩 안 뜨는 것은 흔한 일이 아닙니다. 7월 계약이 12월에 나타났으니 그사이 압구정 현대 시세를 찾아본 사람은 이 거래를 몰랐던 셈입니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 실거래가 공개시스템에 뜨는 날짜는 신고일이 아니라 계약일입니다. 그래서 늦게 공개된 거래도 목록에는 7월 거래로 들어갑니다. 지난 몇 달 사이 시세 흐름을 볼 때 "7월에는 185억 거래가 없었다"고 생각했다면 그 판단이 뒤늦게 바뀌는 셈입니다.</p>

  <h3>압구정 현대2차 120억5,000만원, 넉 달 만에 18억5,000만원 올랐다</h3>
  <div class="chart" data-img="카드뉴스 3번 · 현대2차, 넉 달 만에 18억5,000만원">
    <h3>현대2차 10동 196.84㎡ 15층 (억원)</h3>
    <div class="bar"><label>5월 22일</label>
      <div class="rail"><div class="fill gray" style="width:84.6%">102억</div></div></div>
    <div class="bar"><label>9월 14일</label>
      <div class="rail"><div class="fill" style="width:100%">120억5,000만</div></div></div>
    <p class="cap">같은 동·면적·층 거래 비교, 헤럴드경제 보도 기준입니다. 막대 길이는 120억5,000만원을 기준으로 맞췄습니다. 9월 거래의 공개 여부는 확인하지 못했습니다.</p>
  </div>
  <p>같은 구역의 현대2차에서도 비슷한 거래가 나왔습니다. 현대2차 10동 전용 196.84㎡ 15층이 9월 14일 120억5,000만원에 계약됐고, 소유권이전등기는 11월 27일 접수됐습니다. 이 거래도 실거래가 공개시스템에 반영되지 않았다고 보도됐습니다.</p>
  <p>비교 대상이 분명해서 상승 폭이 잘 보입니다. 같은 동, 같은 면적, 같은 층의 직전 공개 거래는 5월 22일 102억원이었습니다. 약 넉 달 만에 18억5,000만원, 비율로는 18.1%가 높아졌습니다. 같은 기간 서울 아파트값이 오르다가 11월 말 95주 만에 하락으로 돌아섰다는 점을 생각하면, 압구정 대형 평형은 시장 흐름과 따로 움직였다고 볼 수 있습니다.</p>
  <p>현대2차 거래는 계약일 기준으로 보도 시점까지 78일이 지났습니다. 신고 기한 30일을 두 배 넘게 넘긴 셈이라, 이 거래도 현대7차와 같은 이유로 늦어진 것인지는 국토부 설명을 더 들어 봐야 합니다. 등기 접수가 11월 27일이었으니 소유권은 이미 넘어간 상태입니다.</p>
  <p>다만 이 숫자 하나로 압구정 전체 시세가 18% 올랐다고 말할 수는 없습니다. 거래가 드문 대형 평형은 한 건이 시세를 크게 흔듭니다. 같은 기간 다른 면적, 다른 동의 거래와 함께 봐야 하고, 지금처럼 일부 거래가 늦게 공개되는 상황이라면 그 비교 자체가 덜 정확해집니다.</p>

  <h3>압구정 현대 185억, 3.3㎡당으로 바꾸면 2억4,900만원</h3>
  <div class="chart" data-img="카드뉴스 4번 · 3.3㎡당으로 바꾸면">
    <h3>3.3㎡당 값 (전용 기준 단순 계산)</h3>
    <div class="bar"><label>현대7차 7월</label>
      <div class="rail"><div class="fill" style="width:100%">2억4,900만</div></div></div>
    <div class="bar"><label>현대2차 9월</label>
      <div class="rail"><div class="fill gray" style="width:81.1%">2억200만</div></div></div>
    <div class="bar"><label>현대2차 5월</label>
      <div class="rail"><div class="fill gray" style="width:68.7%">1억7,100만</div></div></div>
    <p class="cap">거래가를 전용면적으로 나누고 3.3058을 곱해 만원 아래를 정리한 값입니다. 공급면적 기준 시세와는 다릅니다. 막대 길이는 2억4,900만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>면적이 달라 총액만으로는 비교가 어렵습니다. 전용면적 기준으로 3.3㎡당 값을 단순 계산하면 현대7차 185억원은 약 2억4,900만원, 현대2차 9월 거래는 약 2억200만원, 5월 거래는 약 1억7,100만원입니다. 현대7차 거래가 3.3㎡당으로도 4,700만원가량 높습니다.</p>
  <p>예시로 계산해 보면 규모가 더 실감 납니다. 1주택자가 전용 85㎡를 넘는 집을 9억원 넘게 사면 취득세 3%에 지방교육세 0.3%, 농어촌특별세 0.2%가 붙어 3.5%입니다. 185억원이면 취득세 등만 약 6억4,750만원입니다. 다주택자라면 세율이 더 높아지니 개인별 세액은 따로 확인해야 합니다.</p>
  <p>이런 대형 거래가 주목받는 이유는 재건축 기대가 값에 얼마나 붙었는지를 보여 주기 때문입니다. 압구정 일대 아파트는 여러 구역으로 나뉘어 재건축을 추진하고 있습니다. 다만 재건축 뒤 받을 면적과 분담금은 단지와 동마다 다르니, 3.3㎡당 값만 보고 다른 동과 같은 값으로 보면 안 됩니다.</p>

  <h3>실거래가가 늦게 뜨는 이유와 확인하는 법</h3>
  <div class="chart" data-img="카드뉴스 5번 · 실거래가가 늦게 뜨는 이유">
    <h3>실거래가가 늦게 뜨는 이유</h3>
    <h4>신고 기한</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">30일</span>
      <span class="desc">계약일로부터.</span></div>
    <h4>국토부가 말한 가능성</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">같은 지번</span>
      <span class="desc">단지가 여러 개, 연계 오류.</span></div>
    <h4>통계 반영</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">불분명</span>
      <span class="desc">부동산원 통계, 보도 기준.</span></div>
    <p class="cap">국토교통부 해명과 헤럴드경제 보도(2026년 12월 1~2일) 기준입니다. 실제로 어떤 정보가 어긋났는지는 확인되지 않았습니다.</p>
  </div>
  <p>국토부는 전산상 매핑, 즉 데이터 연계 과정에서 오류가 생겼을 가능성을 내놨습니다. 같은 지번에 아파트 단지가 여러 개 있어 신고 자료를 공개시스템의 단지 정보와 연결하는 과정에서 어긋났을 수 있다는 설명입니다. 다만 이번 거래에서 실제로 그런 오류가 났는지, 어떤 정보가 맞지 않았는지는 확인되지 않았습니다.</p>
  <p>같은 지번의 다른 단지 거래는 정상 공개되고 있다는 보도도 있어, 문제가 특정 거래의 단지 연결에 몰려 있다는 해석이 나옵니다. 남은 문제는 통계입니다. 두 거래가 공개되지 않은 기간에 한국부동산원 주택가격 통계에 반영됐는지는 불분명하다고 보도됐습니다. 공개 데이터만 보는 민간 시세 서비스도 마찬가지로 이 거래를 놓쳤을 가능성이 있습니다.</p>
  <p>독자가 할 수 있는 일은 단순합니다. 관심 단지의 실거래가를 볼 때 최근 두세 달 거래는 아직 덜 들어왔을 수 있다고 생각하고 봅니다. 신고 기한이 30일이고 취소·정정 신고도 뒤늦게 붙기 때문입니다. 거래 취소 여부는 실거래가 공개시스템의 해제 사유 발생일 칸에서 볼 수 있고, 같은 단지라도 동·층·면적이 같은 거래끼리 비교해야 숫자가 맞습니다.</p>
  <p>다음에 볼 일정도 있습니다. 한국부동산원 주간 아파트 가격 동향은 12월 10일에 다음 발표가 나옵니다. 서울 전역 토지거래허가구역은 지정 기간이 12월 31일 끝나고, 국토부는 연장 여부를 검토하고 있다고 밝혔습니다. 압구정처럼 허가를 받아야 하는 곳의 거래 흐름은 이 결정에 따라 달라질 수 있습니다.</p>

  <h3>실거래가 보고 집 보러 가기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 실거래가 보고 집 보러 가기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="apg1206-06-check.png" src="../images/cards/report/apg1206-06-check.png" alt="체크포인트 카드 · 1. 계약일 기준, 2. 같은 동·면적·층, 3. 해제 여부" loading="lazy" width="1080" height="1080">
    <figcaption>실거래가를 보고 집을 보러 가기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>계약일 기준</strong>. 공개시스템 날짜는 계약일입니다. 최근 두세 달 거래는 아직 덜 들어왔을 수 있습니다.</li>
    <li><strong>같은 동·면적·층</strong>. 대형 평형은 거래가 드물어 한 건이 시세를 흔듭니다. 조건이 같은 거래끼리 비교하십시오.</li>
    <li><strong>해제 여부</strong>. 신고가 거래도 나중에 취소될 수 있습니다. 해제 사유 발생일 칸을 함께 보십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>압구정 현대 185억</strong> 거래는 7월 4일 계약, 10월 30일 등기 접수까지 마쳤지만 실거래가 공개시스템에는 12월 1일 보도 뒤에야 나타났습니다. 같은 구역 현대2차 196.84㎡도 120억5,000만원에 팔려 넉 달 전보다 18억5,000만원 높았습니다. <span class="mark">국토부는 전산 연계 오류 가능성을 말했지만 원인과 통계 반영 여부는 아직 확인되지 않았습니다.</span> 실거래가를 볼 때는 최근 거래가 덜 들어왔을 수 있다는 점을 염두에 두고, 조건이 같은 거래끼리 비교하는 것이 안전합니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 거래 내용은 언론 보도 기준이며 누락 원인은 확인되지 않았습니다. 3.3㎡당 값은 전용면적 기준 단순 계산으로 공급면적 기준 시세와 다릅니다. 취득세는 1주택 기준 예시이며 개인별로 다릅니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 헤럴드경제 압구정 현대7차·현대2차 실거래 공개 누락 보도(2026-12-01~02) · 국토교통부 해명(매핑 오류 가능성) · 강남구청 설명 · 국토교통부 실거래가 공개시스템 · 한국부동산원 주간 아파트 가격 동향(11/30 기준)<br>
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
KW = "압구정 현대 185억"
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
