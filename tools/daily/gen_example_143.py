# -*- coding: utf-8 -*-
"""리포트 #143 (2026-11-30 월) 12월 첫째 주 청약 일정 · 왕숙 한신더휴 센텀 오늘 특공. #142를 복제해 교체한다.

메인 검색어: 12월 첫째 주 청약
요일 종류: 월요일 이번 주 청약·분양 일정 묶음(일정형).
핫이슈 훑기: 6검색 결과 최근 48시간 새 핫이슈 없음. 잠실 래미안아이파크 줍줍은 #133·#139 로 썼다.

수치와 검산
  사건일과 오늘의 간격: 주간 분양캘린더(리얼투데이) 11/27~28 보도 → 2~3일. 접수 11/30~12/4 → 오늘부터.
  전국 12곳 4,215가구 (파이낸셜뉴스·아시아타임즈·한국금융신문 11/27~28, 리얼투데이 집계) · 전주 6,295 (#135)
  왕숙 한신더휴 센텀(남양주 왕숙 A-17BL): 379가구 전부 59㎡(A 241 · B 63 · C 75) · 특공 11/30 · 1순위 12/1 · 2순위 12/2
    · 발표 12/8 · 서류 12/11~16 · 계약 2027-02-15~17 · 입주 2029년 7월 · 분양가 최고 6억750만(최저 보도 엇갈림)
    · 분상제 · 전매제한·거주의무 3년 · 재당첨 10년 · 나눔형 → 일반 공공분양, 환매·이익공유 의무 없음 (한국경제 11/20 · 아시아경제 11/23)
  더샵 천안라크원: 천안 부대동 1,290가구 중 일반 1,032 · 84~118㎡ · 1순위 12/1
  고창 데시앙 2·3블록 888 · 영주 트리븐 가흥 765(1순위 12/3) · 더샵 일산센트로 526가구 중 민간임대 229 우선 공급
  서초 롯데캐슬 아트팰리스: 견본주택 12/4 · 835가구 중 일반 146 · 35~46㎡ · 추첨 60% · 3.3㎡당 5,100만 안팎 업계 예상 · 입주 2027년 2월
  디에이치 반포124: 11/27 공고 계획 → 11/18 분양가 심의 보류, 12/4 재심의 보도 · 공고일 미정
  목동8단지 시공사 선정 총회 12/12 (서울경제 11/29)
  대시보드 세로 (6,295 → 86): 4,215 → 57.6 · 1,032 → 14.1 · 379 → 5.2
  카드3 가로 (241 → 100): 75 → 31.1 · 63 → 26.1
  카드4 가로 (1,032 → 100): 888 → 86.0 · 765 → 74.1 · 379 → 36.7
  예시 계산: 6억750만 × 10%(가정) = 6,075만원 · 4,215 / 6,295 = 67% · 차이 2,080

단정하지 않은 것
  · 왕숙 최저 분양가(5억6,923만 / 5억9,919만 보도 엇갈림) · 계약금 비율 → 공고문 확인
  · 아트팰리스 청약 날짜(보도 엇갈림), 분양가(업계 예상) · 반포124 재심의 결과·공고일
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-11-29-raedaepal-jeonse.html"
SLUG, PRE = "2026-11-30-dec-week1-wangsuk", "dw1"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 143, "2026-11-30"
PREV_SLUG = "raedaepal-jeonse"
BANNED = ["래대팰", "rdp-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "12월 첫째 주 청약 일정, 왕숙 379가구 오늘 특공"
DESC = ("12월 첫째 주 청약은 전국 12곳 4,215가구입니다. 남양주 왕숙 한신더휴 센텀이 오늘(30일) 특별공급, 1일 1순위를 받고 "
        "천안·영주 대단지가 이어지며 4일에는 서초 롯데캐슬 아트팰리스 견본주택이 문을 엽니다. 날짜순으로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="30일 왕숙 특공, 1일 왕숙·천안 1순위, 3일 영주 1순위, 4일 서초 아트팰리스 견본주택. 전국 4,215가구.">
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
  <div class="eyebrow">2026 · 11월 부동산 키워드 리포트 #{NO}</div>
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">12월 첫째 주 청약,<br>왕숙 오늘 특공</h1>
  <p class="sub">이번 주 청약은 전국 <strong>12곳 4,215가구</strong>입니다. 남양주 <strong>왕숙 한신더휴 센텀</strong>이 오늘 특별공급, 내일 1순위를 받고 천안·영주 대단지가 뒤를 잇습니다. <span class="mark">4일에는 서초 롯데캐슬 아트팰리스 견본주택이 문을 엽니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 11/30~12/4</div><div class="kw">4,215가구</div>
      <p>전국 <strong>12곳</strong> 청약 접수.</p></div>
    <div class="kcard"><div class="hot">오늘 특공</div><div class="kw">379가구</div>
      <p>왕숙 한신더휴 센텀, <strong>59㎡</strong> 한 면적.</p></div>
    <div class="kcard"><div class="hot">최고 분양가</div><div class="kw">6억750만</div>
      <p>분양가상한제 적용 <strong>공공분양</strong>.</p></div>
    <div class="kcard"><div class="hot">견본주택</div><div class="kw">4일</div>
      <p>서초 롯데캐슬 아트팰리스, <strong>일반 146가구</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>12월 첫째 주 청약 물량 (가구)</h3>
    <span class="badge">전주의 67%</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">6,295</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:57.6%">4,215</div><div class="barv" style="--h:57.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:14.1%">1,032</div><div class="barv" style="--h:14.1%"></div></div>
      <div class="col dim"><div class="v" style="--h:5.2%">379</div><div class="barv" style="--h:5.2%"></div></div>
    </div>
    <div class="collbl"><span>전주 전국</span><span>이번 주 전국</span><span>천안라크원</span><span>왕숙 센텀</span></div>
    <p class="cap">리얼투데이 집계(파이낸셜뉴스·아시아타임즈 11월 27~28일 보도) 기준이며 오피스텔을 포함합니다. 천안라크원은 일반분양 가구수입니다. 막대 길이는 최댓값 6,295가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 12월 첫째 주 청약, 왕숙 오늘 특공"),
    ("02-cal", "이번 주 청약 달력"),
    ("03-wangsuk", "왕숙 한신더휴 센텀 379가구 구성"),
    ("04-size", "이번 주 대단지 물량 비교"),
    ("05-seocho", "서초 롯데캐슬 아트팰리스 146가구"),
    ("06-check", "이번 주 청약 넣기 전 3가지"),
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

ARTICLE = '''<article data-tags="12월첫째주청약,이번주청약일정,왕숙한신더휴센텀,남양주왕숙,3기신도시청약,공공분양,더샵천안라크원,서초롯데캐슬아트팰리스,분양캘린더,청약일정">
  <h2>12월 첫째 주 청약 일정, 왕숙 379가구 오늘 특공</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 12월 첫째 주 청약, 왕숙 오늘 특공"></span>

  <p><strong>3줄 요약</strong><br>12월 첫째 주 청약은 전국 12곳 4,215가구로, 지난주 6,295가구보다 2,080가구 적습니다.<br>오늘(30일) 남양주 왕숙 한신더휴 센텀 특별공급을 시작으로 1일 왕숙·천안 1순위, 3일 영주 1순위가 열립니다.<br>4일에는 서초 롯데캐슬 아트팰리스 견본주택이 문을 열고, 같은 날 디에이치 반포124 분양가 재심의가 있다는 보도가 나왔습니다.</p>

  <p>12월 첫째 주 청약 일정이 오늘부터 시작됩니다. 부동산 정보업체 리얼투데이 집계로 이번 주 전국 12곳에서 4,215가구가 청약 접수를 받습니다. 지난주 6,295가구의 67% 수준입니다. 수도권에서는 3기 신도시 남양주 왕숙 공공분양이 가장 눈에 띄고, 지방에서는 천안·고창·영주에서 대단지가 나옵니다. 오늘은 날짜순으로 정리하고 서울 소식 두 가지를 덧붙입니다.</p>

  <h3>12월 첫째 주 청약 일정, 날짜순 달력</h3>
  <div class="chart" data-img="카드뉴스 2번 · 이번 주 청약 달력">
    <h3>이번 주 청약 (2026년 11월 30일~12월 4일)</h3>
    <h4>왕숙 한신더휴 센텀 특별공급</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">30일</span>
      <span class="desc">LH청약플러스 접수. 오늘입니다.</span></div>
    <h4>왕숙 1순위 · 더샵 천안라크원 1순위</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1일</span>
      <span class="desc">수도권 공공분양과 천안 대단지가 같은 날.</span></div>
    <h4>왕숙 2순위</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2일</span>
      <span class="desc">1순위에서 다 차면 받지 않을 수 있습니다.</span></div>
    <h4>영주 트리븐 가흥 1순위</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3일</span>
      <span class="desc">765가구 규모.</span></div>
    <h4>서초 롯데캐슬 아트팰리스 견본주택</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">4일</span>
      <span class="desc">용인 동일하이 파크밸리 2단지도 개관.</span></div>
    <p class="cap">리얼투데이 주간 분양캘린더와 각 단지 분양 보도 기준입니다. 단지별 일정은 청약홈·LH청약플러스 공고문으로 확인해야 합니다.</p>
  </div>
  <p>달력으로 보면 이번 주는 1일이 가장 붐빕니다. 왕숙 한신더휴 센텀 1순위와 더샵 천안라크원 1순위가 같은 날 열립니다. 다만 왕숙은 LH청약플러스, 천안라크원은 청약홈에서 받습니다. 접수 창구가 다르니 넣을 곳을 미리 정해 두고 사이트를 헷갈리지 않는 게 먼저입니다.</p>
  <p>물량이 지난주보다 줄어든 것도 볼 만합니다. 11월 넷째 주에는 연말 전에 분양을 마치려는 단지가 몰려 6,295가구까지 늘었는데, 이번 주는 4,215가구로 내려왔습니다. 그래도 12개 단지가 접수를 받아 한 주 물량으로는 적지 않은 편입니다. 집계에는 오피스텔과 민간임대가 섞여 있어 분양 아파트만 세면 이보다 적습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 고양 더샵 일산센트로도 이번 주 청약 목록에 들어 있지만 526가구 가운데 229가구를 장기일반민간임대로 먼저 공급합니다. 분양이 아니라 임대라 청약통장 조건과 계약 방식이 다릅니다. 목록에 이름이 같이 있다고 같은 종류의 청약으로 보면 안 됩니다.</p>

  <h3>30일 왕숙 한신더휴 센텀 특별공급</h3>
  <div class="chart" data-img="카드뉴스 3번 · 왕숙 한신더휴 센텀 379가구 구성">
    <h3>왕숙 한신더휴 센텀 타입별 공급 (가구)</h3>
    <div class="bar"><label>59㎡A</label>
      <div class="rail"><div class="fill" style="width:100%">241</div></div></div>
    <div class="bar"><label>59㎡C</label>
      <div class="rail"><div class="fill gray" style="width:31.1%">75</div></div></div>
    <div class="bar"><label>59㎡B</label>
      <div class="rail"><div class="fill gray" style="width:26.1%">63</div></div></div>
    <p class="cap">한국경제·아시아경제 분양 보도(11월 20·23일) 기준입니다. 남양주 왕숙 A-17블록, 전 가구 전용 59㎡입니다. 막대 길이는 최댓값 241가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>남양주 왕숙 한신더휴 센텀은 3기 신도시 왕숙지구 A-17블록에 들어서는 민간참여 공공분양 단지입니다. 지하 2층에서 지상 최고 29층, 4개 동 379가구이고 모든 가구가 전용 59㎡입니다. 타입별로는 59㎡A가 241가구로 가장 많고 59㎡C 75가구, 59㎡B 63가구입니다. 입주는 2029년 7월 예정입니다.</p>
  <p>오늘 특별공급, 1일 1순위, 2일 2순위를 받고 당첨자 발표는 12월 8일입니다. 당첨자 서류 접수는 12월 11일부터 16일까지, 정당계약은 2027년 2월 15일부터 17일까지입니다. 청약은 청약홈이 아니라 LH청약플러스에서 받습니다.</p>
  <p>왜 이 단지가 주목받는지는 조건에서 나옵니다. 당초 뉴:홈 나눔형(이익공유형)으로 계획됐다가 일반 공공분양으로 바뀌었습니다. 그래서 나중에 팔 때 LH에 되팔거나 시세 차익을 나눌 의무가 없습니다. 분양가상한제가 적용되고 전매제한과 거주의무는 각각 3년, 재당첨 제한은 10년입니다.</p>
  <p>분양가는 최고 6억750만원으로 보도됐습니다. 최저가는 기사마다 5억6,923만원, 5억9,919만원으로 달라 공고문으로 확인해야 합니다. 예시로 계약금이 10%라고 가정하면 6억750만원 가구는 6,075만원을 2월 계약 때 준비해야 합니다. 실제 계약금 비율과 중도금 일정은 공고문에 나온 대로 따라야 합니다.</p>
  <p>날짜를 이어 보면 자금 계획이 길게 잡힙니다. 2027년 2월 계약부터 2029년 7월 입주까지 2년 5개월 정도가 남고, 그사이 중도금을 나눠 냅니다. 거주의무 3년이 붙어 있어 입주한 뒤 직접 살아야 하고, 전세를 놓아 잔금을 맞추는 방식은 쓰기 어렵습니다. 잔금을 대출로 채울 생각이라면 입주 시점의 대출 규정을 다시 봐야 합니다.</p>

  <h3>1일 더샵 천안라크원, 3일 영주 트리븐 가흥</h3>
  <div class="chart" data-img="카드뉴스 4번 · 이번 주 대단지 물량 비교">
    <h3>이번 주 주요 단지 청약 물량 (가구)</h3>
    <div class="bar"><label>더샵 천안라크원</label>
      <div class="rail"><div class="fill" style="width:100%">1,032</div></div></div>
    <div class="bar"><label>고창 데시앙 2·3블록</label>
      <div class="rail"><div class="fill gray" style="width:86%">888</div></div></div>
    <div class="bar"><label>영주 트리븐 가흥</label>
      <div class="rail"><div class="fill gray" style="width:74.1%">765</div></div></div>
    <div class="bar"><label>왕숙 한신더휴 센텀</label>
      <div class="rail"><div class="fill gray" style="width:36.7%">379</div></div></div>
    <p class="cap">리얼투데이 주간 분양캘린더 보도 기준입니다. 천안라크원은 전체 1,290가구 중 일반분양 물량입니다. 막대 길이는 최댓값 1,032가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>이번 주 물량이 가장 큰 곳은 충남 천안시 부대동 더샵 천안라크원입니다. 전체 1,290가구 가운데 1,032가구를 일반분양하고 전용 84~118㎡로 구성됩니다. 1순위 접수는 1일입니다. 지방 대단지는 1순위 해당지역에서 마감되지 않으면 기타지역과 2순위로 넘어가니 경쟁률을 보고 넣는 사람도 많습니다.</p>
  <p>천안라크원은 이번 주 다른 단지와 면적 구성도 다릅니다. 왕숙이 59㎡ 한 가지인 데 비해 천안라크원은 84㎡부터 118㎡까지 중대형이 들어갑니다. 1~2인 가구는 왕숙, 자녀가 있는 4인 가구는 천안 쪽 면적을 먼저 보게 되는 구조입니다. 다만 거주지 요건이 달라 수도권에 사는 사람이 천안 1순위 해당지역으로 넣을 수는 없습니다.</p>
  <p>전북 고창 데시앙 2·3블록은 888가구, 경북 영주 트리븐 가흥은 765가구 규모입니다. 영주는 3일 1순위를 받습니다. 수도권에서는 왕숙 말고도 고양 한신더휴 퍼스트원과 의왕 백운밸리 리젠시빌 란트가 청약 목록에 올라 있습니다.</p>
  <p>규모로만 비교하면 왕숙 379가구는 천안라크원의 3분의 1 남짓입니다. 그래도 관심은 왕숙에 쏠립니다. 서울과 붙어 있는 3기 신도시이고 분양가상한제가 걸린 공공분양이라 시세보다 낮게 나올 것이란 기대가 있기 때문입니다. 반대로 지방 대단지는 물량이 많은 만큼 미분양 여부를 먼저 살피는 게 순서입니다.</p>

  <h3>4일 서초 롯데캐슬 아트팰리스 견본주택</h3>
  <div class="chart" data-img="카드뉴스 5번 · 서초 롯데캐슬 아트팰리스 146가구">
    <h3>서초 롯데캐슬 아트팰리스 (보도 기준)</h3>
    <h4>전체 835가구 중 일반분양</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">146가구</span>
      <span class="desc">전용 35~46㎡ 소형.</span></div>
    <h4>일반공급 추첨 비율</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">60%</span>
      <span class="desc">가점이 낮아도 기회가 있습니다.</span></div>
    <h4>3.3㎡당 분양가 (업계 예상)</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">5,100만</span>
      <span class="desc">확정 전. 공고로 확인.</span></div>
    <p class="cap">한국경제·서울경제 분양 보도(11월 24일 전후) 기준입니다. 분양가는 업계 예상치이고 청약 날짜는 보도마다 달라 입주자모집공고로 확인해야 합니다.</p>
  </div>
  <p>서울에서는 4일 서초구 서초동 롯데캐슬 아트팰리스가 견본주택을 엽니다. 남부터미널역 앞 재건축 단지로 전체 835가구 가운데 146가구를 일반분양합니다. 전용 35~46㎡ 소형으로만 구성되고 이미 지어진 뒤 분양하는 후분양이라 입주가 2027년 2월로 빠릅니다.</p>
  <p>일반공급의 60%를 추첨으로 뽑는다는 점이 눈에 띕니다. 청약 가점이 낮은 1~2인 가구도 강남권 새 아파트를 노려 볼 수 있는 구조입니다. 분양가는 3.3㎡당 5,100만원 안팎이 거론되지만 업계 예상일 뿐 확정이 아닙니다. 청약 날짜도 기사마다 달라 공고가 나와야 정해집니다.</p>
  <p>후분양 단지라는 점은 돈 흐름에서 차이가 납니다. 짓는 동안 중도금을 나눠 내는 보통 분양과 달리 계약하고 몇 달 안에 잔금까지 치러야 합니다. 예시로 3.3㎡당 5,100만원이면 공급면적 10평에 5억1,000만원이 됩니다. 실제 평형별 공급면적과 분양가는 공고문에 나오니 견본주택에 가기 전에 내 자금으로 어느 면적까지 되는지 계산해 두는 게 좋습니다.</p>
  <p>같은 4일에는 디에이치 반포124 분양가 재심의가 예정돼 있다는 보도가 나왔습니다. 당초 11월 27일로 잡혔던 입주자모집공고는 11월 18일 분양가 심의에서 결론이 나지 않아 미뤄졌습니다. <span class="mark">새 공고일은 아직 정해지지 않았습니다.</span> 일반분양 1,801가구 규모라 공고가 나오면 12월 청약 일정이 크게 바뀔 수 있습니다.</p>

  <h3>12월 첫째 주 청약 넣기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 이번 주 청약 넣기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="dw1-06-check.png" src="../images/cards/report/dw1-06-check.png" alt="체크포인트 카드 · 1. 접수 창구, 2. 공공분양 자격, 3. 계약 시점" loading="lazy" width="1080" height="1080">
    <figcaption>이번 주 청약 넣기 전에 볼 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>접수 창구</strong>. 왕숙은 LH청약플러스, 천안·영주·서초는 청약홈입니다.</li>
    <li><strong>공공분양 자격</strong>. 왕숙은 무주택 세대구성원 대상이며 소득·자산 기준은 공고문에서 확인합니다.</li>
    <li><strong>계약 시점</strong>. 왕숙은 발표 12월 8일, 계약 2027년 2월입니다. 자금 일정을 거꾸로 짜 두십시오.</li>
  </ol>
  <p>다음 주 날짜도 미리 적어 둡니다. 12월 8일 왕숙 당첨 발표, 12월 11~16일 서류 접수가 이어집니다. 정비사업 쪽에서는 12월 12일 목동8단지 재건축 시공사 선정 총회가 잡혀 있습니다. 반포124 재심의 결과가 나오면 새 공고일과 함께 다시 정리하겠습니다.</p>

  <h3>정리</h3>
  <p><strong>12월 첫째 주 청약</strong>은 전국 12곳 4,215가구입니다. 오늘 남양주 왕숙 한신더휴 센텀 특별공급, 1일 왕숙·천안라크원 1순위, 3일 영주 1순위가 열리고 4일 서초 롯데캐슬 아트팰리스 견본주택이 문을 엽니다. <span class="mark">왕숙은 59㎡ 최고 6억750만원, 환매·이익공유 의무가 없는 공공분양이니 무주택 실수요자라면 오늘 특공부터 챙겨 보시기 바랍니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 물량은 리얼투데이 집계(오피스텔 포함) 보도 기준이고, 분양가는 각 단지 분양 보도 기준입니다. 서초 롯데캐슬 아트팰리스 분양가는 업계 예상이며, 디에이치 반포124 공고일은 정해지지 않았습니다. 청약 자격과 일정은 청약홈·LH청약플러스 공고문으로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 파이낸셜뉴스·아시아타임즈·한국금융신문 12월 첫째 주 분양캘린더(리얼투데이 집계, 2026-11-27~28) · 한국경제·아시아경제 왕숙 한신더휴 센텀 분양(2026-11-20·23) · 한국경제·서울경제 서초 롯데캐슬 아트팰리스 분양(2026-11-24) · 디에이치 반포124 분양가 심의 보도(2026-11) · 서울경제 목동8단지 시공사 총회(2026-11-29)<br>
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
for v, h in ((4215, 57.6), (1032, 14.1), (379, 5.2)):
    assert round(v / 6295 * 86, 1) == h
for v, h in ((75, 31.1), (63, 26.1)):
    assert round(v / 241 * 100, 1) == h
for v, h in ((888, 86.0), (765, 74.1), (379, 36.7)):
    assert round(v / 1032 * 100, 1) == h
assert 241 + 63 + 75 == 379 and 6295 - 4215 == 2080 and round(4215 / 6295 * 100) == 67
assert round(60750 * 0.1) == 6075 and 5100 * 10 == 51000
KW = "12월 첫째 주 청약"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 2)[2].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith(KW.replace(" ", ""))
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
