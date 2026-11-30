# -*- coding: utf-8 -*-
"""리포트 #144 (2026-12-01 화) 안산 주공4단지 재건축 시공사 호반건설. #143을 복제해 교체한다.

메인 검색어: 안산 주공4단지
요일 종류: 화요일 재건축 해설형 그대로.
핫이슈 훑기: 새 건 없음. 디에이치 반포124 분양가 재심의 12/4(한국경제 11/18)는 #130 뒤 2주 안이라 제외, 결과 나오면 후속.
  잠실 래미안아이파크 줍줍은 #133·#139 로 2편. 안산 주공4단지는 11/30 파이낸셜뉴스·헤럴드경제·서울경제·시사오늘·더퍼블릭 등 5곳 이상 보도.

수치와 검산
  사건일과 오늘의 간격: 총회 11/29, 보도 11/30 → 1~2일.
  안산 주공4단지: 상록구 성포동 588 일대 · 지하 2층~지상 35층 8개 동 1,117가구 · 연면적 17만5,799㎡ · 공사비 약 3,712억 (11/30 보도)
  호반건설 올해 정비사업 누적 1조5,249억 · 1월 고잔연립6구역 1,965억 587가구 (스마트투데이·호반 발표)
  하안주공5단지(#131): 1조698억 2,886가구 · 하안주공6·7단지(#140): 1조1,549억 3,240가구
  대시보드 세로 (11,549 → 86): 10,698 → 79.7 · 3,712 → 27.6 · 1,965 → 14.6
  가구당: 3.707 · 3.565 · 3.348 · 3.323억 → 카드3 (3.707 → 100): 96.2 · 90.3 · 89.6
  카드4 (1,117 → 100): 587 → 52.6
  연면적 3.3㎡당 단순 환산: 3,712억 / (175,799/3.3058) = 약 698만원

단정하지 않은 것
  · 기존 가구수·준공 연도: 확인 못 함, 쓰지 않음 · 총회 찬성률: 보도 없음
  · 가구수·층수는 계획, 공사비는 선정 때 금액 · 착공·입주 시점: 확인된 보도 없음
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-11-30-dec-week1-wangsuk.html"
SLUG, PRE = "2026-12-01-ansan-jugong4-hoban", "as4"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 144, "2026-12-01"
PREV_SLUG = "dec-week1-wangsuk"
BANNED = ["왕숙", "한신더휴"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "안산 주공4단지 재건축, 시공사 호반건설 3,712억"
DESC = ("안산 상록구 성포동 주공4단지 재건축 시공사로 호반건설이 11월 29일 총회에서 선정됐습니다. "
        "공사비 약 3,712억원, 지하 2층~지상 35층 8개 동 1,117가구 계획이고 착공까지는 인가 단계가 남았습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="공사비 약 3,712억, 35층 1,117가구 계획. 가구당 공사비 약 3억3,200만원꼴. 호반건설의 올해 안산 두 번째 재건축.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">안산 주공4단지,<br>시공사는 호반건설</h1>
  <p class="sub">안산 상록구 성포동 <strong>안산 주공4단지</strong> 재건축 시공사로 호반건설이 선정됐습니다. 공사비는 <strong>약 3,712억원</strong>입니다. <span class="mark">35층 1,117가구 계획이지만, 착공까지는 인가 단계가 남아 있습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 11/29 총회</div><div class="kw">호반건설</div>
      <p>안산 주공4단지 <strong>시공사</strong> 선정.</p></div>
    <div class="kcard"><div class="hot">공사비</div><div class="kw">3,712억</div>
      <p>선정 때 금액, <strong>본계약</strong>에서 변동.</p></div>
    <div class="kcard"><div class="hot">계획 규모</div><div class="kw">1,117가구</div>
      <p>지하 2층~지상 <strong>35층</strong>, 8개 동.</p></div>
    <div class="kcard"><div class="hot">가구당 공사비</div><div class="kw">3.3억</div>
      <p>3,712억 ÷ 1,117가구 <strong>단순 계산</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>올해 경기 서남부 재건축 시공사 선정 공사비 (원)</h3>
    <span class="badge">안산 주공4단지는 3천억원대</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">1.15조</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:79.7%">1.07조</div><div class="barv" style="--h:79.7%"></div></div>
      <div class="col"><div class="v gtx" style="--h:27.6%">3,712억</div><div class="barv" style="--h:27.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:14.6%">1,965억</div><div class="barv" style="--h:14.6%"></div></div>
    </div>
    <div class="collbl"><span>하안주공6·7</span><span>하안주공5</span><span>안산 주공4</span><span>고잔연립6</span></div>
    <p class="cap">광명 하안주공6·7단지(IPARK현대산업개발, 예정 공사비)·하안주공5단지(한화 건설부문)·안산 주공4단지(호반건설, 11월 29일)·안산 고잔연립6구역(호반건설, 1월) 보도 금액입니다. 본계약에서 바뀔 수 있습니다. 막대 길이는 최댓값 1조1,549억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 안산 주공4단지 시공사 호반건설"),
    ("02-size", "안산 주공4단지, 숫자 셋으로 보면"),
    ("03-perhome", "가구당 공사비는 3억3천만원꼴"),
    ("04-two", "호반건설, 올해 안산에서 두 곳"),
    ("05-next", "안산 주공4단지, 착공까지 남은 단계"),
    ("06-check", "주공4단지 소유자가 볼 3가지"),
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

ARTICLE = '''<article data-tags="안산 주공4단지,안산주공4단지재건축,안산재건축,성포동재건축,호반건설,호반써밋,안산상록구,재건축시공사,안산아파트,경기재건축">
  <h2>안산 주공4단지 재건축, 시공사 호반건설 3,712억</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 안산 주공4단지 시공사 호반건설"></span>

  <p><strong>3줄 요약</strong><br>안산 주공4단지 재건축 시공사로 호반건설이 11월 29일 총회에서 선정됐습니다.<br>공사비는 약 3,712억원이고, 지하 2층~지상 35층 8개 동 1,117가구를 짓는 계획입니다.<br>호반건설은 올해 1월 고잔연립6구역에 이어 안산에서 두 번째 재건축을 따냈지만, 착공까지는 사업시행인가와 관리처분 단계가 남아 있습니다.</p>

  <p>안산 주공4단지 시공사가 정해졌습니다. 경기 안산시 상록구 성포동 588번지 일대 안산 주공4단지 재건축 조합이 11월 29일 연 시공사 선정 총회에서 호반건설이 뽑혔다고 파이낸셜뉴스와 헤럴드경제 등이 11월 30일 전했습니다. <span class="mark">총 공사비는 약 3,712억원으로, 호반건설이 올해 안산에서 따낸 두 번째 정비사업입니다.</span></p>

  <h3>안산 주공4단지 시공사, 호반건설로 정해졌다</h3>
  <div class="chart" data-img="카드뉴스 2번 · 안산 주공4단지, 숫자 셋으로 보면">
    <h3>안산 주공4단지 재건축 계획 (보도 기준)</h3>
    <h4>총 공사비</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">3,712억</span>
      <span class="desc">선정 때 금액, 본계약에서 바뀔 수 있다.</span></div>
    <h4>계획 가구</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1,117</span>
      <span class="desc">8개 동, 인가 단계에서 바뀔 수 있다.</span></div>
    <h4>최고 층수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">35층</span>
      <span class="desc">지하 2층~지상 35층 계획.</span></div>
    <p class="cap">파이낸셜뉴스·헤럴드경제·서울경제(2026년 11월 30일) 보도 기준입니다. 계획 가구수와 층수는 확정 전입니다.</p>
  </div>
  <p>결론부터 말하면 공사비 3천억원대, 35층 1,117가구 계획입니다. 연면적은 17만5,799㎡이고, 아파트 1,117가구와 부대복리시설을 함께 짓습니다. 보도된 공사비를 연면적으로 단순히 나누면 3.3㎡당 약 698만원꼴입니다. 다만 이 단가는 기사에 나온 숫자로 계산한 값이고, 조합이 공식 발표한 3.3㎡당 단가는 아닙니다.</p>
  <p>비교할 숫자가 하나 있습니다. 지난달 시공사를 정한 광명 하안주공5단지는 신탁사가 입찰 때 제시한 공사비가 3.3㎡당 800만원이었습니다. 계산 기준이 같은지는 확인되지 않아 두 숫자를 바로 견주기는 어렵지만, 안산 주공4단지 쪽이 크게 높은 수준은 아니라는 점은 읽을 수 있습니다. 정확한 단가는 본계약 내용이나 조합 총회 자료에서 나옵니다.</p>
  <p>호반건설은 외관에 커튼월룩 같은 특화 설계를 넣고, 시니어클럽과 골프연습장, 피트니스센터, 작은도서관, 다함께돌봄센터, 어린이집 같은 커뮤니티 시설을 짓겠다고 밝혔습니다. 다만 이런 설계 제안은 수주 단계의 약속이라, 실제로 어떤 시설이 얼마 크기로 들어갈지는 사업시행인가 설계에서 다시 정해집니다.</p>
  <p>누가 영향을 받는지도 짚어 둘 만합니다. 시공사가 없으면 설계를 구체화할 수 없고, 사업시행인가 신청도 늦어집니다. 그사이 오른 공사비는 그대로 사업비에 얹힙니다. 시공사가 정해졌다는 건 안산 주공4단지 소유자 입장에서 일정이 다음 칸으로 넘어갔다는 뜻입니다.</p>

  <h3>안산 주공4단지 가구당 공사비, 광명보다 조금 낮다</h3>
  <div class="chart" data-img="카드뉴스 3번 · 가구당 공사비는 3억3천만원꼴">
    <h3>가구당 공사비 (총 공사비 ÷ 계획 가구, 단순 계산)</h3>
    <div class="bar"><label>하안주공5</label>
      <div class="rail"><div class="fill gray" style="width:100%">3억7,100만</div></div></div>
    <div class="bar"><label>하안주공6·7</label>
      <div class="rail"><div class="fill gray" style="width:96.2%">3억5,600만</div></div></div>
    <div class="bar"><label>고잔연립6</label>
      <div class="rail"><div class="fill gray" style="width:90.3%">3억3,500만</div></div></div>
    <div class="bar"><label>안산 주공4</label>
      <div class="rail"><div class="fill" style="width:89.6%">3억3,200만</div></div></div>
    <p class="cap">하안주공5단지 1조698억원·2,886가구, 하안주공6·7단지 1조1,549억원·3,240가구, 고잔연립6구역 1,965억원·587가구, 안산 주공4단지 3,712억원·1,117가구로 나눈 값입니다. 분담금이 아닙니다. 막대 길이는 최댓값 3억7,100만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>3,712억원을 1,117가구로 나누면 한 가구에 약 3억3,200만원꼴입니다. 지난달 시공사를 정한 광명 하안주공5단지는 약 3억7,100만원, 하안주공6·7단지는 약 3억5,600만원꼴이었으니 조금 낮습니다. 같은 호반건설이 1월에 따낸 안산 고잔연립6구역은 약 3억3,500만원꼴로 거의 같습니다.</p>
  <p>이 숫자는 비교용입니다. 가구수가 늘어날수록, 층이 높을수록, 지하주차장이 깊을수록 가구당 공사비는 달라지고, 공사 기간과 물가 반영 조건에 따라서도 차이가 납니다. 그래서 "광명보다 싸다"고 단정하기보다 경기 서남부 재건축 공사비가 대체로 이 범위에 모여 있다고 보는 편이 정확합니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 가구당 공사비는 소유자가 낼 돈이 아닙니다. 실제 분담금은 공사비에서 일반분양 수입을 빼고, 이주비 이자와 사업비를 더한 뒤 각자의 종전 자산 가치로 나눠야 나옵니다. 이 계산은 관리처분계획 단계에서 처음 구체적인 숫자로 나옵니다.</p>
  <p>예를 들어 계산해 보면 감이 옵니다. 일반분양으로 공사비의 절반을 메운다고 가정하면, 남는 몫은 한 가구에 약 1억6,600만원꼴입니다. 일반분양 물량과 분양가가 정해지지 않았으니 이 가정은 방향을 보는 용도일 뿐이고, 실제 숫자는 관리처분 때 나옵니다.</p>
  <p>이름도 헷갈리기 쉽습니다. 안산에는 '주공' 이름이 붙은 단지가 여러 곳이고, 광명 하안주공4단지(하안주공3·4단지 통합 재건축, 포스코이앤씨)와도 이름이 겹칩니다. 이번에 호반건설이 선정된 곳은 안산시 상록구 성포동 588번지 일대 단지입니다. 매물이나 기사를 볼 때는 주소부터 확인하는 게 좋습니다.</p>

  <h3>호반건설, 올해 안산에서 두 곳</h3>
  <div class="chart" data-img="카드뉴스 4번 · 호반건설, 올해 안산에서 두 곳">
    <h3>호반건설 올해 안산 재건축 수주 (가구)</h3>
    <div class="bar"><label>주공4단지</label>
      <div class="rail"><div class="fill" style="width:100%">1,117</div></div></div>
    <div class="bar"><label>고잔연립6</label>
      <div class="rail"><div class="fill gray" style="width:52.6%">587</div></div></div>
    <p class="cap">호반건설 발표·파이낸셜뉴스(2026년 11월 30일), 스마트투데이(2026년 2월) 보도 기준입니다. 막대 길이는 최댓값 1,117가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>호반건설은 올해 1월 안산 고잔연립6구역 재건축(공사비 1,965억원, 587가구)을 따냈고, 이번 주공4단지가 두 번째입니다. 가구수로는 이번 단지가 두 배 가까이 큽니다. 두 곳을 합치면 안산에서만 1,700가구 넘게 호반건설 아파트가 들어서는 셈입니다.</p>
  <p>올해 호반건설의 정비사업 누적 수주액은 1조5,249억원으로 보도됐습니다. 서울 면목동 가로주택정비 3곳과 군포 금정3구역 재개발도 이 안에 들어 있습니다. 대형사들이 서울 압구정·목동·여의도 같은 대어에 몰리는 사이, 중견 건설사는 수도권 외곽 중소 규모 재건축으로 수주를 늘리는 흐름입니다.</p>
  <p>안산에서는 고잔동과 성포동 일대 노후 단지들의 재건축이 차례로 움직이고 있습니다. 먼저 시공사를 정한 곳의 공사비 수준은 이웃 단지가 입찰 조건을 정할 때 기준점이 되기 쉽습니다. 주변 단지 소유자라면 이번 3,712억원과 가구당 3억3천만원대라는 숫자를 기억해 둘 만합니다.</p>
  <p>숫자 하나를 더 보면, 이번 공사비 3,712억원은 광명 하안주공6·7단지 예정 공사비 1조1,549억원의 3분의 1 수준입니다. 가구수도 1,117가구로 하안주공6·7단지 계획 3,240가구의 3분의 1쯤입니다. 총액은 작아도 가구당으로 보면 비슷한 이유가 여기 있습니다. 단지 규모가 작을수록 총액은 줄지만, 한 집을 짓는 데 드는 돈은 크게 줄지 않는다는 뜻입니다.</p>

  <h3>안산 주공4단지, 착공까지 남은 단계</h3>
  <div class="chart" data-img="카드뉴스 5번 · 안산 주공4단지, 착공까지 남은 단계">
    <h3>시공사 선정 다음 순서 (날짜 미발표)</h3>
    <h4>공사 도급 본계약</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1단계</span>
      <span class="desc">3.3㎡당 단가와 물가 반영 조건이 정해진다.</span></div>
    <h4>사업시행인가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2단계</span>
      <span class="desc">가구수·평형이 공식 서류로 나온다.</span></div>
    <h4>관리처분인가</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">3단계</span>
      <span class="desc">소유자 분담금이 숫자로 나온다.</span></div>
    <p class="cap">재건축 일반 절차 순서입니다. 안산 주공4단지의 단계별 날짜는 보도되지 않았습니다. 조합 공지와 안산시 고시로 확인하십시오.</p>
  </div>
  <p>시공사 선정은 출발선입니다. 다음은 조합과 호반건설이 맺을 공사 도급 본계약입니다. 선정 때 금액은 3,712억원이지만, 3.3㎡당 단가와 물가 상승분을 어떻게 반영할지는 본계약에서 정해집니다. 최근 서울과 경기 여러 단지에서 본계약 협상 중 공사비가 올라간 사례가 있었습니다.</p>
  <p>가까운 날짜로는 본계약이 먼저입니다. 단지마다 다르지만 시공사 선정 총회에서 본계약까지는 몇 달 이상 걸리는 경우가 흔합니다. 그사이 조합은 설계 변경안과 공사비 내역을 놓고 건설사와 협상하고, 결과를 다시 총회에 올려 의결을 받습니다. 소유자라면 다음 총회 안건에 공사비 항목이 올라오는지를 먼저 보시면 됩니다.</p>
  <p>그다음이 사업시행인가입니다. 1,117가구와 35층이라는 숫자, 평형 구성은 이 단계에서 공식 서류로 굳습니다. 그 뒤 관리처분인가에서 소유자별 분담금이 나오고, 이주와 철거를 거쳐 착공합니다. 단계별 날짜는 아직 발표되지 않았습니다.</p>
  <p>이 단계에서 매수를 고민한다면 따로 봐야 할 것이 있습니다. 재건축 단지의 조합원 지위 양도와 입주권 요건은 단계마다, 지역마다 다릅니다. 일반론으로 판단하지 말고 조합과 안산시 재건축 담당 부서에 직접 확인하는 게 맞습니다.</p>

  <h3>주공4단지 소유자가 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 주공4단지 소유자가 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="as4-06-check.png" src="../images/cards/report/as4-06-check.png" alt="체크포인트 카드 · 1. 본계약 공사비, 2. 계획 가구수는 확정 전, 3. 다음 단계 일정" loading="lazy" width="1080" height="1080">
    <figcaption>안산 주공4단지 시공사 선정 뒤, 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>본계약 공사비</strong>. 3,712억원은 선정 때 금액입니다. 3.3㎡당 단가와 물가 반영 조건은 본계약에서 정해집니다.</li>
    <li><strong>계획 가구수는 확정 전</strong>. 1,117가구와 35층은 계획이고, 사업시행인가에서 바뀔 수 있습니다.</li>
    <li><strong>다음 단계 일정</strong>. 착공 시점은 아직 발표되지 않았습니다. 조합 공지와 안산시 고시로 보십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>안산 주공4단지</strong> 재건축 시공사로 호반건설이 선정됐습니다. 공사비 약 3,712억원에 지하 2층~지상 35층 8개 동 1,117가구를 짓는 계획이고, 가구당으로 나누면 약 3억3,200만원꼴로 광명 하안주공보다 조금 낮습니다. <span class="mark">호반건설은 1월 고잔연립6구역에 이어 안산에서 두 번째 재건축을 맡게 됐습니다.</span> 다만 착공까지는 본계약과 사업시행인가, 관리처분이 남아 있고, 가구수와 공사비는 그 과정에서 바뀔 수 있습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 공사비와 가구수·층수는 보도 기준이며 본계약과 인가 단계에서 바뀔 수 있습니다. 가구당 공사비와 3.3㎡당 단가는 보도 숫자로 계산한 값이며 분담금이 아닙니다. 거래 제한과 입주권 요건은 조합과 안산시에 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 파이낸셜뉴스·헤럴드경제·서울경제·시사오늘·더퍼블릭 안산 주공4단지 시공사 선정(2026-11-30) · 스마트투데이 고잔연립6구역 수주(2026-02) · 한국경제·헤럴드경제 하안주공6·7단지 시공사 선정(2026-11-24) · 서울경제 하안주공5단지 시공사 선정(2026-11)<br>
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
for v, h in ((10698, 79.7), (3712, 27.6), (1965, 14.6)):
    assert round(v / 11549 * 86, 1) == h
m = 10698 / 2886
for v, h in ((11549 / 3240, 96.2), (1965 / 587, 90.3), (3712 / 1117, 89.6)):
    assert round(v / m * 100, 1) == h
assert round(587 / 1117 * 100, 1) == 52.6
assert round(11549 / 3712, 1) == 3.1 and round(3240 / 1117, 1) == 2.9
KW = "안산 주공4단지"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 1)[1].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
