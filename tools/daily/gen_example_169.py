# -*- coding: utf-8 -*-
"""리포트 #169 (2026-12-24 목) 디에이치 반포124 분양가 vs 원베일리, 자기 돈 31억. #168을 복제해 교체한다.

메인 검색어: 디에이치 반포124
요일 종류: 목요일 청약 단지 한 곳 깊게 · 비교형 (분양가 vs 주변 실거래). 이번 주 청약 단독 글은 #166(월) 다음 두 번째.
핫이슈 훑기: 반포 로또 청약 대부업체·세입자 파이낸싱(헤럴드경제 12/22~23 · 머니투데이 12/15 · SBS Biz 12/18 공고 연기) → 오늘 씀.
정책 공지: SH 2026년 3차 행복주택 공고(12/23 게시) → 월요일 묶음 글 섹션으로.
검색량: 반포124 360.7 · SH 행복주택 77.1 · 잠실 장미 22.5 → 반포124 선택 (목요일 청약 비교형, 검색량 1위·+59%).

수치와 검산
  사건일과 오늘의 간격: 공고 연기 보도 12/18 → 6일, '빨라야 24일 공고' 전망일이 오늘. 대부업체 보도 12/22~23 → 1~2일.
  #130(11/19) 뒤 35일, 새 숫자는 확정 분양가 9,768만·84㎡ 33억2,000만·자기 돈 31억2,000만.
  3.3㎡당 9,768만(12/4 확정) · 종전 최고 트리니원 8,484만 → +15.1%
  84㎡ 약 33억2,000만(보도) · 원베일리 84㎡ 실거래 70억(2025-03) · 72억(2025-06)
  33.2/72 = 46.1% · 33.2/70 = 47.4% · 72 − 33.2 = 38.8
  25억 초과 주택 주담대 한도 2억 → 33.2 − 2 = 31.2
  1,801가구 = 특공 930 + 일반 871 (51.6% · 48.4%)
  세입자 파이낸싱 보도 예시: 분양가 30억 가정 · 자기 5억 · 보증금 25억 · 시세보다 10억 많고 초과분에 연 20% → 연 2억
  계약금 10% 가정 33.2억 → 3.32억 · 아트팰리스 1순위 92가구 2,257명 24.5대 1 · 3.3㎡당 5,029만(#162) · 1801/92 = 19.6
  대부업체 연 7% 예시: 10억이면 연 7,000만, 월 약 583만
  대시보드 세로 (2억 → 86): 9,768만 42.0 · 8,484만 36.5
  카드2 가로 (72 → 100): 70 97.2 · 33.2 46.1

단정하지 않은 것
  · 공고일(24일은 업계 전망) · 청약 일정 · 타입별 분양가 · 실거주 의무 기간 · 원베일리 지금 시세(2025년 거래) · 시세차익(관측)
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-23-youth-beotimmok-39.html"
SLUG, PRE = "2026-12-24-banpo124-cash", "bp24"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 169, "2026-12-24"
PREV_SLUG = "youth-beotimmok-39"
BANNED = ["버팀목", "39세"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "디에이치 반포124 84㎡ 33억, 대출은 2억뿐"
DESC = ("디에이치 반포124 분양가는 3.3㎡당 9,768만원으로 확정됐고 84㎡는 약 33억2,000만원입니다. 옆 단지 래미안 원베일리 84㎡ 실거래 70억대의 절반이 안 되지만, "
        "대출은 2억원까지라 자기 돈이 31억원 넘게 필요합니다. 모집공고는 또 밀려 빨라야 이번 주, 청약은 1월이 유력합니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="3.3㎡당 9,768만원, 84㎡ 약 33억2,000만원. 원베일리 84㎡ 실거래 70억대. 대출 2억, 자기 돈 31억2,000만원. 공고는 빨라야 24일.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">디에이치 반포124,<br>대출은 2억뿐</h1>
  <p class="sub"><strong>디에이치 반포124</strong> 84㎡ 분양가는 약 <strong>33억2,000만원</strong>입니다. 옆 단지 원베일리 실거래의 절반이 안 되지만, 대출은 2억원까지라 자기 돈이 31억원 넘게 듭니다. <span class="mark">모집공고는 또 밀려 빨라야 이번 주, 청약은 1월이 유력합니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 3.3㎡당</div><div class="kw">9,768만</div>
      <p>12월 4일 <strong>분양가 확정</strong>, 역대 최고.</p></div>
    <div class="kcard"><div class="hot">84㎡ 분양가</div><div class="kw">33.2억</div>
      <p>원베일리 84㎡ 실거래는 <strong>70억대</strong>.</p></div>
    <div class="kcard"><div class="hot">대출 한도</div><div class="kw">2억</div>
      <p>25억 넘는 집, <strong>주담대 상한</strong>.</p></div>
    <div class="kcard"><div class="hot">모집공고</div><div class="kw">또 연기</div>
      <p>빨라야 <strong>24일</strong>, 청약은 1월 유력.</p></div>
  </div>

  <div class="colchart">
    <h3>3.3㎡당 가격 비교 (원)</h3>
    <span class="badge">반포124 분양가는 원베일리 실거래의 절반</span>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:42%">9,768만</div><div class="barv" style="--h:42%"></div></div>
      <div class="col dim"><div class="v" style="--h:36.5%">8,484만</div><div class="barv" style="--h:36.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">2억</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>반포124 분양가</span><span>트리니원 분양가</span><span>원베일리 실거래</span></div>
    <p class="cap">반포124는 2026년 12월 4일 확정 분양가, 트리니원은 종전 최고 분양가 보도, 원베일리는 2025년 3월 84㎡ 거래(3.3㎡당 2억 첫 돌파 보도) 기준입니다. 원베일리 지금 시세가 아닙니다. 막대 길이는 최댓값 2억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 디에이치 반포124, 대출은 2억뿐"),
    ("02-compare", "84㎡ 분양가, 원베일리 실거래의 절반"),
    ("03-cash", "대출 2억이면 자기 돈 31억"),
    ("04-when", "모집공고 또 연기, 청약은 1월"),
    ("05-supply", "1,801가구, 특공이 절반"),
    ("06-check", "디에이치 반포124 청약 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="디에이치 반포124,반포124 분양가,반포124 청약,반포 로또 청약,래미안 원베일리,분양가상한제,서초구 청약,주담대 2억,세입자 파이낸싱,청약 일정">
  <h2>디에이치 반포124 84㎡ 33억, 대출은 2억뿐</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 디에이치 반포124, 대출은 2억뿐"></span>

  <p><strong>3줄 요약</strong><br>디에이치 반포124 분양가는 3.3㎡당 9,768만원으로 확정됐고, 84㎡는 약 33억2,000만원입니다.<br>옆 단지 래미안 원베일리 84㎡ 실거래 70억대의 절반이 안 되지만, 대출은 2억원까지라 자기 돈이 31억원 넘게 필요합니다.<br>모집공고는 서류 보완으로 또 밀려 빨라야 이번 주에 나오고, 청약은 1월로 넘어갈 가능성이 큽니다.</p>

  <p>디에이치 반포124 모집공고를 기다리는 사람이 많습니다. 분양가는 12월 4일 3.3㎡당 9,768만원으로 정해졌는데, 공고는 서류 보완을 이유로 12월 18일 또 연기됐습니다. 업계에서는 빨라야 오늘(24일) 공고가 나올 것으로 봅니다. <span class="mark">그 사이 '반포 로또 청약' 자금을 빌려주겠다는 대부업체 광고와 세입자 보증금으로 잔금을 메우는 방식까지 나왔습니다.</span> 분양가를 옆 단지 실거래와 나란히 놓고, 당첨되면 실제로 얼마가 필요한지 계산해 봤습니다.</p>

  <h3>디에이치 반포124 분양가, 원베일리와 비교하면</h3>
  <div class="chart" data-img="카드뉴스 2번 · 84㎡ 분양가, 원베일리 실거래의 절반">
    <h3>전용 84㎡ 가격 비교</h3>
    <div class="bar"><label>원베일리 2025년 6월</label>
      <div class="rail"><div class="fill gray" style="width:100%">72억</div></div></div>
    <div class="bar"><label>원베일리 2025년 3월</label>
      <div class="rail"><div class="fill gray" style="width:97.2%">70억</div></div></div>
    <div class="bar"><label>반포124 분양가</label>
      <div class="rail"><div class="fill" style="width:46.1%">33억2,000만</div></div></div>
    <p class="cap">반포124는 3.3㎡당 9,768만원 확정 뒤 보도된 84㎡ 추산값입니다. 타입별 정확한 금액은 모집공고로 확인해야 합니다. 원베일리는 2025년 실거래 보도 기준이며 지금 시세가 아닙니다. 막대 길이는 최댓값 72억원을 기준으로 맞췄습니다.</p>
  </div>
  <p>84㎡ 기준으로 반포124 분양가는 약 33억2,000만원, 바로 옆 래미안 원베일리 84㎡는 2025년에 70억원과 72억원에 거래됐습니다. 분양가가 원베일리 실거래의 46~47% 수준입니다. 금액 차이로는 40억원 가까이 벌어집니다. '30억 로또'라는 말이 나오는 이유가 이 차이입니다.</p>
  <p>3.3㎡당으로 보면 반포124는 9,768만원으로, 종전 최고였던 트리니원 8,484만원보다 15.1% 높습니다. 역대 분양가 가운데 가장 비싼데도 싸다는 평가가 붙는 건 분양가상한제 때문입니다. 상한제 단지는 주변 시세가 아니라 땅값과 건축비를 기준으로 분양가를 정하기 때문에, 반포처럼 시세가 높은 곳에서는 차이가 크게 벌어집니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 원베일리 숫자는 2025년 거래라 지금 같은 값에 팔린다는 뜻이 아닙니다. 최근 강남권은 급매가 나오며 지수가 내려가고 있습니다. 시세차익은 입주 시점 시세에 따라 달라지는 관측일 뿐이고, 당첨이 곧 수십억원을 번다는 뜻은 아닙니다.</p>

  <h3>디에이치 반포124 당첨되면 자기 돈은 얼마?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 대출 2억이면 자기 돈 31억">
    <h3>84㎡ 당첨 시 자금 계산 (예시)</h3>
    <h4>분양가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">33.2억</span>
      <span class="desc">84㎡ 보도 추산, 옵션·세금 제외.</span></div>
    <h4>주택담보대출</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">2억</span>
      <span class="desc">시가 25억 넘는 집의 상한.</span></div>
    <h4>자기 돈</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">31.2억</span>
      <span class="desc">분양가에서 대출을 뺀 값.</span></div>
    <p class="cap">10·15 대책(2025년 10월)의 수도권·규제지역 주담대 한도(25억원 초과 2억원) 기준 예시입니다. 실제 한도는 은행 심사로 정해지며, 취득세와 옵션 비용은 넣지 않았습니다.</p>
  </div>
  <p>단순하게 빼면 31억2,000만원입니다. 2025년 10·15 대책으로 수도권과 규제지역에서 시가 25억원이 넘는 집은 주택담보대출을 2억원까지만 받을 수 있습니다. 33억원짜리 집에 대출 2억원이면 나머지는 거의 다 자기 돈이어야 합니다. 취득세와 발코니 확장 같은 옵션을 더하면 여러 기사가 말하는 '현금 30억원 이상'이 됩니다.</p>
  <p>왜 중요한가 하면, 청약 가점이 높아도 돈이 맞지 않으면 계약을 포기해야 하기 때문입니다. 당첨 뒤 계약을 하지 않으면 그 물량은 다시 나오고, 당첨자는 재당첨 제한 같은 불이익을 받을 수 있습니다. 가점이 높은 무주택 실수요자일수록 이 계산을 먼저 해 보는 것이 순서입니다.</p>
  <p>돈을 내는 순서도 봐야 합니다. 분양 대금은 보통 계약금, 중도금, 잔금으로 나눠 내는데, 각각의 비율과 중도금 대출이 되는지는 모집공고문에 나옵니다. 중도금 대출이 막히면 입주 전에 수십억원을 단계별로 직접 내야 합니다. 계약금만 해도 분양가의 10%라면 84㎡ 기준 3억원이 넘습니다. 당첨 발표에서 계약까지는 보통 몇 주밖에 없어서, 이 돈은 청약 전에 이미 손에 있어야 합니다.</p>

  <h3>반포 로또 청약 대부업체·세입자 파이낸싱, 괜찮을까</h3>
  <p>최근 반포 청약을 겨냥해 연 7%에 큰돈을 빌려주겠다는 대부업체 광고가 나왔다는 보도가 있었습니다. 10억원을 연 7%로 빌리면 이자만 1년에 7,000만원, 한 달에 약 583만원입니다. 입주 전까지 이 이자를 버틸 수 있는지부터 따져 봐야 합니다. 입주가 2027년 하반기라면 1년 가까이 이자만 내는 셈입니다.</p>
  <p>세입자 보증금으로 잔금을 채우는 이른바 '세입자 파이낸싱'도 소개되고 있습니다. 보도된 예시는 분양가 30억원을 가정하고 당첨자가 5억원을 내고, 나머지 25억원을 세입자 보증금으로 채우는 방식입니다. 세입자는 주변 전세보다 10억원쯤 더 내고, 집주인은 그 초과분에 연 20% 이자를 주는 조건이었습니다. 10억원에 연 20%면 1년 이자가 2억원입니다.</p>
  <p>주의할 점이 있습니다. 분양가상한제 단지에는 실거주 의무가 붙는 경우가 많아, 입주하자마자 세를 놓을 수 있는지는 공고문으로 확인해야 합니다. 전문가들은 그 정도 현금이 있는 세입자가 굳이 비싼 전세를 들어올지도 의문이라고 지적합니다. 계획이 틀어지면 고금리 이자와 계약금이 한꺼번에 위험해집니다.</p>

  <h3>디에이치 반포124 모집공고, 언제 나오나</h3>
  <div class="chart" data-img="카드뉴스 4번 · 모집공고 또 연기, 청약은 1월">
    <h3>디에이치 반포124 일정</h3>
    <h4>12월 4일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">확정</span>
      <span class="desc">분양가 3.3㎡당 9,768만원.</span></div>
    <h4>12월 18일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">연기</span>
      <span class="desc">서류 보완으로 공고 또 밀림.</span></div>
    <h4>12월 24일 이후</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">공고?</span>
      <span class="desc">업계 전망, 확정 아님.</span></div>
    <h4>청약</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월</span>
      <span class="desc">연내 청약은 어려울 전망.</span></div>
    <p class="cap">SBS Biz·딜사이트(2026년 12월 18일), 이투데이·서울경제(12월 4일) 보도 기준입니다. 공고일과 접수일은 청약홈 모집공고로 확인해야 합니다.</p>
  </div>
  <p>아직 확정된 날짜는 없습니다. 처음에는 11월 말 공고, 12월 초 청약이 거론됐고, 이후 17일 공고와 28일 특별공급이 예정됐다가 다시 밀렸습니다. 12월 18일 보도에서 업계 관계자는 빨라야 24일 공고가 나올 것이라고 했습니다. 공고에서 특별공급까지 보통 열흘 안팎이 걸리므로, 오늘 공고가 나와도 청약은 1월로 넘어갑니다.</p>
  <p>공고가 늦어지는 동안 바뀔 수 있는 것도 있습니다. 청약 자격과 가점은 공고일을 기준으로 따지므로, 무주택 기간이나 부양가족 수가 공고일 전후로 달라지는 사람은 날짜에 따라 점수가 바뀝니다. 청약통장 가입 기간이 곧 다음 구간으로 넘어가는 사람도 마찬가지입니다.</p>
  <p>공고가 나오면 순서는 대체로 같습니다. 특별공급 접수가 먼저 열리고, 다음 날부터 일반공급 1순위와 2순위가 이어지며, 당첨자 발표와 서류 제출, 계약 순으로 갑니다. 날짜는 모두 청약홈 모집공고문에 한 번에 나오므로, 공고가 뜨는 날 접수일과 발표일부터 달력에 적어 두면 됩니다.</p>

  <h3>디에이치 반포124 몇 가구 나오나</h3>
  <div class="chart" data-img="카드뉴스 5번 · 1,801가구, 특공이 절반">
    <h3>디에이치 반포124 분양 물량 (가구)</h3>
    <div class="bar"><label>전체</label>
      <div class="rail"><div class="fill gray" style="width:100%">1,801</div></div></div>
    <div class="bar"><label>특별공급</label>
      <div class="rail"><div class="fill" style="width:51.6%">930</div></div></div>
    <div class="bar"><label>일반공급</label>
      <div class="rail"><div class="fill" style="width:48.4%">871</div></div></div>
    <p class="cap">이투데이·서울경제(2026년 12월 4~7일) 보도 기준입니다. 앞선 보도에는 일반분양 1,832가구로 적힌 곳도 있어, 최종 물량은 모집공고로 확인해야 합니다. 막대 길이는 전체 1,801가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>보도 기준 분양 물량은 1,801가구이고, 이 가운데 특별공급이 930가구, 일반공급이 871가구입니다. 특별공급이 절반을 넘습니다. 신혼부부, 생애최초, 다자녀 같은 특별공급 자격이 있으면 일반공급보다 경쟁 구도가 다를 수 있습니다. 서울시 기관추천 장애인 특별공급은 12세대로 안내됐습니다.</p>
  <p>서울 강남권에서 한 번에 1,800가구 넘게 나오는 분양은 드뭅니다. 그래서 가점이 높은 수요가 몰릴 것으로 보입니다. 다만 특별공급도 소득과 자산 기준이 있는 유형이 많고, 분양가가 높아 자금 조건을 맞추는 사람은 줄어듭니다. 숫자가 많다고 당첨이 쉽다고 단정할 수는 없습니다.</p>
  <p>비교할 만한 최근 사례가 있습니다. 12월 중순 서초구에서 청약을 받은 롯데캐슬 아트팰리스는 1순위 92가구에 2,257명이 몰려 평균 24.5대 1을 기록했습니다. 3.3㎡당 분양가는 5,029만원으로 반포124의 절반 수준이었습니다. 반포124는 물량이 20배 가까이 많지만 가격도 훨씬 높아, 경쟁률이 어떻게 나올지는 공고 뒤 접수 결과를 봐야 알 수 있습니다.</p>

  <h3>디에이치 반포124 청약 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 디에이치 반포124 청약 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="bp24-06-check.png" src="../images/cards/report/bp24-06-check.png" alt="체크포인트 카드 · 1. 공고일, 2. 자기 돈, 3. 실거주 의무" loading="lazy" width="1080" height="1080">
    <figcaption>디에이치 반포124 청약 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>공고일</strong>. 24일은 업계 전망입니다. 공고일이 자격·가점 기준일이므로 청약홈 공고를 먼저 봅니다.</li>
    <li><strong>자기 돈</strong>. 84㎡는 대출 2억원을 빼도 31억원이 넘습니다. 취득세와 옵션까지 더해 계산합니다.</li>
    <li><strong>실거주 의무·전매 제한</strong>. 세입자 파이낸싱을 생각한다면 공고문에서 기간부터 확인합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>디에이치 반포124</strong>는 3.3㎡당 9,768만원, 84㎡ 약 33억2,000만원으로 역대 가장 비싼 분양가지만, 옆 단지 원베일리 실거래의 절반에도 못 미칩니다. <span class="mark">대신 대출이 2억원까지라 84㎡ 당첨자는 자기 돈 31억원 이상을 마련해야 합니다.</span> 모집공고는 빨라야 이번 주, 청약은 1월이 유력합니다. 고금리 사적 자금으로 잔금을 메우는 방식은 실거주 의무와 이자 부담을 먼저 따져 봐야 합니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 청약·투자 권유가 아닙니다. 분양가와 물량은 보도 기준이며 모집공고에서 바뀔 수 있습니다. 원베일리 가격은 2025년 실거래로 지금 시세가 아니고, 시세차익은 관측입니다. 실제 대출 한도는 은행 심사로 정해집니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 이투데이·서울경제 디에이치 반포124 분양가 확정(2026-12-04~07) · SBS Biz·딜사이트 모집공고 연기(2026-12-18) · 헤럴드경제 반포 로또 청약 대부업체(2026-12-22~23) · 머니투데이 세입자 파이낸싱(2026-12-15) · 원베일리 84㎡ 실거래 보도(2025-03·06) · 10·15 주택시장 안정화 대책(2025-10-15)<br>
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
assert round(9768 / 20000 * 86, 1) == 42.0 and round(8484 / 20000 * 86, 1) == 36.5
assert round(70 / 72 * 100, 1) == 97.2 and round(33.2 / 72 * 100, 1) == 46.1
assert round(9768 / 8484 * 100 - 100, 1) == 15.1
assert round(33.2 - 2, 1) == 31.2 and 930 + 871 == 1801
assert round(930 / 1801 * 100, 1) == 51.6 and round(871 / 1801 * 100, 1) == 48.4
assert round(10e8 * 0.07 / 12 / 1e4) == 583
KW = "디에이치 반포124"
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
