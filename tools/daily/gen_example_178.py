# -*- coding: utf-8 -*-
"""리포트 #178 (2027-01-02 토) 미리내집 9차 823가구 접수 D-2(1/4~6). #177을 복제해 교체한다.

메인 검색어: 미리내집
요일 종류: 토요일 구 단위 동네 리포트 대신 공공임대 접수 직전 일정형(D-1·D-day 예외 취지, 월요일 접수라 주말 D-2).
핫이슈 훑기: 반포124 로또 청약 1/4 특공(한국경제 12/31·서울경제·파이낸셜뉴스 12/24) → 1/3(D-1)에 씀.
정책 공지: 새 보도자료·공고 없음(서울시 미리내집 9차 12/21 공고는 #166).
검색량: 반포124 163.6 · 신생아 특례대출 129.7 · 디딤돌대출 98.6 · GTX 67.9 · 전세대출 67.7 · 청약 52.4 · 청년 전세대출 50 · SH 행복주택 44.5 · LH 청약 40.7 · 미리내집 35.9
  반포124: #175(12/30), 특공 D-1 인 1/3 에 씀. 신생아·디딤돌: 새 사실 없음(#173). GTX: 새 사실 없음(#174). 전세대출: #176.
  청약·청년 전세대출: 묶음 새 사실은 1/4 월요일 묶음. 행복주택: D-1 1/10. → 미리내집 (새 사실: 접수 1/4 월요일, D-2)

수치와 검산
  사건일과 오늘의 간격: 접수 시작 2027-01-04 → D-2. 공고 12/21 (12일 전, 배경으로 내림).
  823 = 신규 387(6개 단지) + 재공급 436(81개 단지). 마곡엠밸리16단지 240.
  보증금: 마곡 59㎡ 4억8,360만 · 84㎡ 6억1,932만 · 오티에르 포레 59㎡ 약 5억1,324만 · 아크로 리츠카운티 44㎡ 6억450만 · 힐스테이트 마포더퍼스트 59㎡ 6억4,662만
  분할납부 70%: 59㎡ 3억3,852만 · 84㎡ 4억3,352만. 버팀목 신혼 4억 초과 769/823 = 93.4%(MTN 12/21).
  대시보드 세로 (823 → 86): 436 → 45.6 · 387 → 40.4 · 240 → 25.1
단정하지 않은 것: 소득·자산 기준 금액(공고문 14~19쪽) · 우선순위 배점 · 중복 신청 · 분할납부 이자율
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2027-01-01-jongbu-14.html"
SLUG, PRE = "2027-01-02-mirinae-d2", "mr02"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 178, "2027-01-02"
PREV_SLUG = "jongbu-14"
BANNED = ["jb01", "종부세", "공정시장가액"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "미리내집 823가구, 월요일부터 접수합니다"
DESC = ("서울시 신혼부부 장기전세 미리내집 9차 823가구 접수가 1월 4일(월)부터 6일까지 SH 인터넷청약시스템에서 열립니다. "
        "자격, 단지별 보증금, 입주 때 내는 돈(분할납부 70%)을 접수 전에 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="접수 1월 4~6일, 발표 5월 31일. 신규 387 + 재공급 436, 마곡엠밸리16단지 59㎡ 보증금 4억8,360만원, 입주 때 70%만 내는 분할납부.">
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
  <div class="eyebrow">2027 · 1월 부동산 키워드 리포트 #{NO}</div>
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">미리내집 823가구,<br>월요일부터 접수합니다</h1>
  <p class="sub"><strong>1월 4일(월)부터 6일까지</strong> SH 인터넷청약시스템 접수입니다. <span class="mark">주말에 자격과 보증금부터 맞춰 보세요.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 접수</div><div class="kw">1월 4일</div>
      <p><strong>월요일부터</strong> 6일까지.</p></div>
    <div class="kcard"><div class="hot">모집</div><div class="kw">823가구</div>
      <p>87개 단지, <strong>역대 최대</strong>.</p></div>
    <div class="kcard"><div class="hot">마곡 59㎡</div><div class="kw">4억8,360만</div>
      <p>보증금, <strong>시세 80% 이하</strong>.</p></div>
    <div class="kcard"><div class="hot">당첨 발표</div><div class="kw">5월 31일</div>
      <p>접수부터 <strong>다섯 달</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>미리내집 9차 모집 물량 (가구)</h3>
    <span class="badge">접수 1월 4~6일</span>
    <div class="cols">
      <div class="col"><div class="v" style="--h:86%">823</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:45.6%">436</div><div class="barv" style="--h:45.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:40.4%">387</div><div class="barv" style="--h:40.4%"></div></div>
      <div class="col"><div class="v" style="--h:25.1%">240</div><div class="barv" style="--h:25.1%"></div></div>
    </div>
    <div class="collbl"><span>전체</span><span>재공급</span><span>신규</span><span>마곡16</span></div>
    <p class="cap">서울시 제9차 미리내집 입주자 모집 발표(2026년 12월 20~21일) 보도 기준입니다. 재공급은 기존 81개 단지, 신규는 5개 구 6개 단지입니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 미리내집 823가구, 월요일부터 접수"),
    ("02-when", "접수는 월~수 사흘, 발표는 5월 31일"),
    ("03-who", "신혼 7년, 서울 거주, 무주택"),
    ("04-deposit", "같은 59㎡도 보증금이 1억6천만원 차이"),
    ("05-split", "입주 때는 보증금의 70%만"),
    ("06-check", "미리내집 접수 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="미리내집,미리내집 9차,미리내집 823가구,신혼부부 장기전세,SH 장기전세,마곡엠밸리16단지,미리내집 자격,미리내집 보증금,SH 인터넷청약시스템,신혼부부 청약">
  <h2>미리내집 823가구, 월요일부터 접수합니다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 미리내집 823가구, 월요일부터 접수"></span>

  <p><strong>3줄 요약</strong><br>서울시 신혼부부 장기전세 미리내집 9차 823가구 접수가 모레, 1월 4일 월요일부터 6일까지 열립니다.<br>공고일 현재 서울에 사는 무주택 신혼부부(혼인 7년 안)와 예비신혼부부가 대상이고, 당첨 발표는 5월 31일입니다.<br>마곡엠밸리16단지 59㎡ 보증금은 4억8,360만원이고, 분할납부를 고르면 입주 때 70%인 3억3,852만원만 냅니다.</p>

  <p>미리내집 접수가 모레부터입니다. 서울시가 지난달 21일 공고한 제9차 미리내집 823가구는 1월 4일부터 6일까지 SH 인터넷청약시스템에서 신청을 받습니다. 2024년 첫 공급 이후 한 번에 나온 물량으로는 가장 많습니다. 5개 구 6개 단지에서 387가구를 새로 공급하고, 이미 입주가 끝난 81개 단지에서 436가구를 다시 모집합니다. <span class="mark">접수는 사흘뿐이고, 그 사이 서류를 새로 떼기 어려운 날이 섞여 있으니 주말에 준비를 끝내 두는 편이 낫습니다.</span></p>

  <p>공고가 나온 지 열흘이 넘었지만 연말연시가 끼면서 공고문을 제대로 못 읽은 사람이 많습니다. 같은 주에 디에이치 반포124 특별공급(4일)과 1순위(5일)도 겹쳐 청약홈과 SH 사이트를 오가야 하는 주이기도 합니다. 미리내집은 청약홈이 아니라 SH 인터넷청약시스템에서 받는다는 점부터 기억해 두면 됩니다.</p>

  <h3>미리내집 접수는 월~수 사흘, 발표는 5월 31일</h3>
  <div class="chart" data-img="카드뉴스 2번 · 접수는 월~수 사흘, 발표는 5월 31일">
    <h3>미리내집 9차 일정</h3>
    <h4>접수</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1월 4~6일</span>
      <span class="desc">SH 인터넷청약시스템.</span></div>
    <h4>당첨 발표</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">5월 31일</span>
      <span class="desc">서류 심사를 거쳐 발표.</span></div>
    <h4>거주 기간</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">10년</span>
      <span class="desc">아이를 낳으면 최장 20년.</span></div>
    <p class="cap">서울시 제9차 미리내집 모집 발표(2026년 12월 20~21일) 보도 기준입니다. 단지별 일정은 SH 모집 공고문으로 확인하십시오.</p>
  </div>
  <p>결론부터 말하면 접수는 월요일부터 수요일까지 사흘입니다. 접수 기간 안이면 첫날 넣든 마지막 날 넣든 순서에 따른 유불리는 공고에 나와 있지 않습니다. 다만 첫날 오전에는 접속이 몰리는 일이 잦으니, 공동인증서나 간편인증을 미리 확인해 두고 여유 있는 시간에 넣는 편이 안전합니다.</p>
  <p>4일은 새해 첫 영업일이기도 합니다. 주민센터나 은행 일을 같이 보려는 사람이 몰리는 날이라, 혼인관계증명서나 주민등록등본처럼 확인이 필요한 서류가 있다면 정부24에서 주말에 미리 떼어 두는 편이 낫습니다. 접수 단계에서 서류를 바로 올리지 않더라도, 내 가족관계와 전입일을 종이로 한 번 확인해 두면 자격 판단에서 실수가 줄어듭니다.</p>
  <p>당첨 발표까지는 다섯 달 가까이 걸립니다. 그 사이 서류 제출과 소득·자산 조회가 이어집니다. 이 기간에 이사를 하거나 혼인신고 날짜가 바뀌면 자격 판단이 달라질 수 있으니, 접수 뒤 계획을 세울 때 이 일정을 같이 놓고 보는 게 좋습니다.</p>
  <p>거주 기간이 미리내집의 가장 큰 장점입니다. 기본 최장 10년이고, 사는 동안 아이를 낳으면 최장 20년까지 늘어납니다. 2년마다 전세 재계약을 걱정해야 하는 일반 전세와 비교하면 같은 보증금이라도 무게가 다릅니다.</p>

  <h3>미리내집 자격, 신혼 7년·서울 거주·무주택</h3>
  <div class="chart" data-img="카드뉴스 3번 · 신혼 7년, 서울 거주, 무주택">
    <h3>미리내집 신청 자격, 세 줄로</h3>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">7년</span>
      <span class="desc">혼인신고 7년 안, 예비신혼부부도 가능.</span></div>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">서울</span>
      <span class="desc">공고일(12월 21일) 현재 서울 거주.</span></div>
    <div class="statrow"><span class="big" style="white-space:nowrap">5년</span>
      <span class="desc">부부 모두 최근 5년 주택 소유 이력 없음.</span></div>
    <p class="cap">서울시 발표 보도 기준입니다. 면적별 소득·부동산·자동차 기준은 공고문 표(14~19쪽)로 확인하십시오.</p>
  </div>
  <p>신청하려면 공고일 현재 서울에 사는 무주택 세대 구성원이어야 합니다. 혼인신고를 한 지 7년이 안 된 신혼부부이거나, 입주 전까지 혼인신고를 마칠 예비신혼부부가 대상입니다. 부부 모두 공고일 기준 최근 5년 안에 집을 가진 적이 없어야 한다고 보도됐습니다.</p>
  <p>자주 헷갈리는 점은 기준일입니다. 자격은 접수일이 아니라 공고일인 12월 21일 기준으로 따집니다. 그 뒤에 서울로 전입했다면 자격이 안 될 수 있고, 반대로 그 뒤에 집을 팔았다고 무주택으로 인정되는 것도 아닙니다. 애매하면 SH 공고문의 기준일 조항을 먼저 봐야 합니다.</p>
  <p>소득과 자산 기준은 신청하는 면적에 따라 다르게 적용됩니다. 공고문 14쪽부터 19쪽까지 표로 나와 있는데, 도시근로자 가구당 월평균 소득 대비 비율과 부동산·자동차 가액 상한이 함께 붙습니다. 맞벌이 여부와 가구원 수에 따라 숫자가 달라지므로, 여기서는 금액을 단정하지 않고 공고문 표로 넘깁니다.</p>
  <p>소득 기준이 고민인 맞벌이 부부라면 순서를 바꿔 보는 것도 방법입니다. 면적마다 기준이 다르게 붙으니, 먼저 부부 합산 월소득과 차량 가액을 적어 두고, 공고문 표에서 그 숫자가 들어가는 면적부터 고르면 고를 단지가 자연스럽게 줄어듭니다.</p>

  <h3>미리내집 보증금, 같은 59㎡도 1억6천만원 차이</h3>
  <div class="chart" data-img="카드뉴스 4번 · 같은 59㎡도 보증금이 1억6천만원 차이">
    <h3>단지별 미리내집 보증금</h3>
    <div class="bar"><label>마곡엠밸리16 59㎡</label>
      <div class="rail"><div class="fill" style="width:74.8%">4억8,360만</div></div></div>
    <div class="bar"><label>오티에르 포레 59㎡</label>
      <div class="rail"><div class="fill gray" style="width:79.4%">약 5억1,324만</div></div></div>
    <div class="bar"><label>아크로 리츠카운티 44㎡</label>
      <div class="rail"><div class="fill gray" style="width:93.5%">6억450만</div></div></div>
    <div class="bar"><label>힐스테이트 마포더퍼스트 59㎡</label>
      <div class="rail"><div class="fill gray" style="width:100%">6억4,662만</div></div></div>
    <p class="cap">서울시 발표 보도(2026년 12월 20~21일) 기준입니다. 막대는 6억4,662만원을 100으로 맞췄습니다.</p>
  </div>
  <p>미리내집 보증금은 주변 전세 시세의 80% 이하로 정합니다. 새로 나오는 물량 가운데 가장 큰 마곡엠밸리16단지(240가구)는 59㎡가 4억8,360만원, 84㎡가 6억1,932만원입니다. 같은 59㎡라도 마포 힐스테이트 마포더퍼스트는 6억4,662만원이라, 지역에 따라 1억6,000만원 넘게 벌어집니다.</p>
  <p>왜 중요한가는 대출에서 드러납니다. MTN 분석에 따르면 823가구 가운데 769가구, 93.4%의 보증금이 신혼부부 전용 버팀목 전세자금대출 기준인 4억원을 넘습니다. 정책대출만으로 보증금을 맞추기 어려운 집이 대부분이라는 뜻입니다. 은행 전세대출을 함께 쓸 수 있는지, 한도가 얼마인지는 접수 전에 거래 은행에 물어보는 게 순서입니다.</p>
  <p>재공급 436가구에는 반포와 청담처럼 선호 지역 단지도 섞여 있습니다. 보증금이 높은 대신 경쟁도 셀 가능성이 큽니다. 한 단지만 보고 넣기보다, 내가 낼 수 있는 보증금 범위 안에서 출퇴근 거리가 맞는 단지를 두세 곳 추려 두면 접수 당일 고민이 줄어듭니다.</p>

  <h3>입주 때는 보증금의 70%만</h3>
  <div class="chart" data-img="카드뉴스 5번 · 입주 때는 보증금의 70%만">
    <h3>마곡엠밸리16단지, 분할납부를 고르면</h3>
    <h4>59㎡</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">3억3,852만</span>
      <span class="desc">입주 때 내는 돈(70%).</span></div>
    <h4>84㎡</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">4억3,352만</span>
      <span class="desc">입주 때 내는 돈(70%).</span></div>
    <p class="cap">보증금 × 70%의 단순 계산입니다. 미룬 30%에 붙는 이자와 조건은 공고문으로 확인하십시오.</p>
  </div>
  <p>목돈 부담을 줄이는 장치가 보증금 분할납부입니다. 입주 때 보증금의 70%만 내고, 나머지 30%는 퇴거할 때까지 미룰 수 있습니다. 마곡엠밸리16단지 59㎡라면 입주 때 3억3,852만원, 84㎡라면 4억3,352만원입니다. 59㎡는 분할납부를 고르면 버팀목 기준 4억원 안으로 들어옵니다.</p>
  <p>시세와 견주면 이렇습니다. 보증금이 시세의 80% 이하이고 그중 70%만 먼저 내니, 입주 때 내는 돈은 주변 전세의 56% 이하가 됩니다. 10억원짜리 전세 시세 단지라면 보증금은 8억원 이하, 입주 때는 5억6,000만원 이하라는 계산입니다.</p>
  <p>다만 미룬 30%가 공짜는 아닙니다. 미룬 금액에는 이자가 붙습니다. 그 이자와 전세대출 이자를 나란히 놓고 어느 쪽이 싼지 따져 봐야 합니다. 이자율은 공고문에 적힌 기준을 따르므로 여기서는 숫자를 넣지 않았습니다.</p>

  <h3>미리내집 다음은 SH 행복주택, 11일 접수</h3>
  <p>미리내집 자격이 안 되거나 보증금이 부담스럽다면 바로 다음 주 일정을 보면 됩니다. SH 2026년 3차 행복주택 486가구가 1월 11일부터 13일까지 접수를 받습니다. 빈 집 121가구와 예비 입주자 365가구로, 서울 18개 구 44개 단지에 걸쳐 있습니다. 29㎡는 보증금 6,100만원에 월 24만원부터, 59㎡는 보증금 1억7,000만원에 월 65만원 수준으로 보도됐습니다.</p>
  <p>두 제도는 성격이 다릅니다. 미리내집은 월세 없이 보증금만 내는 장기전세이고, 행복주택은 보증금이 낮은 대신 매달 임대료를 냅니다. 목돈이 있으면 미리내집, 목돈이 적고 월 지출을 감당할 수 있으면 행복주택 쪽이 맞는 경우가 많습니다. 행복주택은 입주가 7월로 잡혀 있어 미리내집 발표(5월 31일)보다 입주 시점도 빠릅니다.</p>

  <h3>미리내집 접수 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 미리내집 접수 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="mr02-06-check.png" src="../images/cards/report/mr02-06-check.png" alt="체크포인트 카드 · 1. 공고일 기준 자격, 2. 면적별 소득·자산 표, 3. 보증금 마련 계획" loading="lazy" width="1080" height="1080">
    <figcaption>미리내집 접수 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>공고일 기준 자격</strong>. 12월 21일 현재 서울 거주, 무주택, 혼인 7년 안인지 봅니다.</li>
    <li><strong>면적별 소득·자산 표</strong>. 공고문 14~19쪽에서 신청할 면적의 소득·부동산·자동차 기준을 확인합니다.</li>
    <li><strong>보증금 마련 계획</strong>. 분할납부 70%와 전세대출 한도를 함께 놓고 넣을 단지를 고릅니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>미리내집</strong> 9차 823가구 접수가 1월 4일 월요일부터 6일까지 SH 인터넷청약시스템에서 열립니다. 신규 387가구와 재공급 436가구이고, 마곡엠밸리16단지 59㎡ 보증금은 4억8,360만원입니다. <span class="mark">자격은 공고일 기준이고 발표는 5월 31일이니, 주말에 공고문 표로 자격과 보증금 계획부터 맞춰 두면 됩니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 물량·보증금·일정은 서울시 제9차 미리내집 모집 발표 보도 기준이며, 단지별 보증금과 소득·자산 기준, 분할납부 이자는 SH 모집 공고문이 기준입니다. 분할납부 금액은 보증금의 70%를 곱한 단순 계산입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 서울시 제9차 미리내집 입주자 모집 발표(2026-12-20~21, 이투데이·머니투데이·뉴데일리·경향신문 보도) · MTN 미리내집 보증금과 정책대출(2026-12-21) · SH 2026년 3차 행복주택 공고(2026-12-23, 파이낸셜뉴스·뉴스핌 보도) · 한국경제·서울경제 디에이치 반포124 청약 일정(2026-12-24~31) · SH 인터넷청약시스템<br>
  © 2027 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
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
assert round(436/823*86,1)==45.6 and round(387/823*86,1)==40.4 and round(240/823*86,1)==25.1 and round(48360/64662*100,1)==74.8 and round(51324/64662*100,1)==79.4 and round(60450/64662*100,1)==93.5 and round(48360*0.7)==33852 and round(61932*0.7)==43352 and round(769/823*100,1)==93.4 and 387+436==823
KW = "미리내집"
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
