# -*- coding: utf-8 -*-
"""리포트 #166 (2026-12-21 월 · 일정형 묶음) 미리내집 823가구 공고 + 12월 넷째 주 청약 일정. #165 포스트에 얹었다.

메인 검색어: 미리내집
글 종류: 월요일 일정형(여러 단지 한 편).
핫이슈 훑기: 미리내집 823가구 역대 최대(아시아경제·헤럴드경제·이투데이·이데일리 12/20~21) → 오늘 씀.
   반포124 공고 또 연기(SBS Biz·딜사이트 12/18) → 섹션으로.
정책 공지: 서울시 미리내집 9차 모집 공고(12/21 게시, 보도 12/20) → 오늘 씀.

수치와 검산
  사건일과 오늘의 간격: 미리내집 보도 12/20 · 공고 12/21 → 0~1일 · 리얼투데이 주간 집계 12/18~20 보도 → 1~3일.
  미리내집 823 = 신규 6개 단지 387 + 재공급 81개 단지 436 ✓ · 87개 단지 · 5개 자치구
     카드3 가로(436 → 100): 387 → 88.8
  마곡엠밸리16단지 240가구 · 59㎡ 4억8,360만 · 84㎡ 6억1,932만
     분할납부 70%: 4억8,360 × 0.7 = 3억3,852 ✓ · 6억1,932 × 0.7 = 4억3,352 ✓
     카드4 가로(6억1,932 → 100): 4억8,360 → 78.1 · 4억3,352 → 70.0 · 3억3,852 → 54.7
  보증금 시세 80% 이하 · 분할 시 입주 때 56% 이하(0.8 × 0.7) ✓ · 최장 10년, 출산 시 20년
  접수 2027-01-04~06 SH · 당첨 발표 5/31(보도) · 일반주택형 12/24 공고 예정 · 누적 8,928호
  주간 물량(리얼투데이): 12월 첫째 주 4,215(#143) · 둘째 9,666(#152) · 셋째 1,821(#159) · 넷째 3,929
     대시보드 세로(9,666 → 86%): 4,215 → 37.5 · 1,821 → 16.2 · 3,929 → 35.0
     3,929 ÷ 1,821 = 2.16배 · 10곳 · 21 특공 · 22 1순위 · 23 2순위 · 서울·인천 없음 · 평택 약 2,000(2,122 보도)
  아트팰리스 발표 12/23 · 계약 2027-01-04~06(#162)
  반포124: 12/18 공고 연기(서류 보완) · 빨라야 24일 공고 전망 · 청약 1월로 · 1,801가구

단정하지 않은 것
  · 남한산성입구역 한신더휴 아르크엘 일반분양 가구 수는 보도마다 다르다 → 공고문 확인
  · 평택 고덕 블록별 가구·분양가는 보도마다 다르다 → 합계만
  · 미리내집 신규 6개 단지 전체 이름·보증금은 일부만 보도 → 공고문 확인
  · 반포124 24일 공고는 업계 전망
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-20-seoul-jeonse-listings.html"
SLUG, PRE = "2026-12-21-mirinae-823-dec-week4", "mr1221"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 166, "2026-12-21"
PREV_SLUG = "seoul-jeonse-listings"
BANNED = ["2만2,923", "16억5,000만"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "미리내집 823가구 오늘 공고, 12월 넷째 주 청약 일정"
DESC = ("서울시 신혼부부 장기전세 미리내집 823가구 모집 공고가 21일 나옵니다. 역대 최대이고 마곡엠밸리16단지 240가구가 포함됐습니다. "
        "접수는 1월 4~6일입니다. 이번 주 전국 10곳 3,929가구 청약 일정과 디에이치 반포124 공고 연기까지 날짜순으로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="미리내집 823가구(신규 387·재공급 436), 접수 1월 4~6일. 이번 주 전국 10곳 3,929가구 청약.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">미리내집 823가구,<br>오늘 공고 나온다</h1>
  <p class="sub">신혼부부 장기전세 <strong>미리내집</strong>이 역대 최대 규모로 나옵니다. 접수는 1월 4~6일. 이번 주 전국 청약은 10곳 3,929가구입니다. <span class="mark">서울 아파트 청약은 이번 주 없습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 21일 공고</div><div class="kw">823가구</div>
      <p><strong>미리내집</strong> 9차, 역대 최대.</p></div>
    <div class="kcard"><div class="hot">접수</div><div class="kw">1월 4~6일</div>
      <p>SH 인터넷청약시스템.</p></div>
    <div class="kcard"><div class="hot">이번 주 청약</div><div class="kw">3,929가구</div>
      <p>전국 <strong>10곳</strong>, 서울·인천 없음.</p></div>
    <div class="kcard"><div class="hot">반포124</div><div class="kw">또 연기</div>
      <p>청약은 <strong>1월</strong>로 넘어갈 듯.</p></div>
  </div>

  <div class="colchart">
    <h3>주간 전국 청약 물량 (가구)</h3>
    <span class="badge">넷째 주 전주의 2.2배</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:37.5%">4,215</div><div class="barv" style="--h:37.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">9,666</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:16.2%">1,821</div><div class="barv" style="--h:16.2%"></div></div>
      <div class="col"><div class="v" style="--h:35%">3,929</div><div class="barv" style="--h:35%"></div></div>
    </div>
    <div class="collbl"><span>12월 첫째 주</span><span>둘째 주</span><span>셋째 주</span><span>넷째 주</span></div>
    <p class="cap">리얼투데이 주간 집계(보도) 기준입니다. 조합원 취소분, 공공지원 민간임대, 민간참여 공공분양을 포함하고 행복주택은 뺀 숫자입니다. 미리내집은 이 집계에 들어가지 않습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 미리내집 823가구 오늘 공고"),
    ("02-calendar", "이번 주 청약 달력, 날짜순으로"),
    ("03-mix", "미리내집 823가구, 신규 387 · 재공급 436"),
    ("04-deposit", "마곡엠밸리16단지 보증금, 입주 때 얼마"),
    ("05-weekly", "이번 주 전국 3,929가구, 서울은 0"),
    ("06-check", "미리내집 신청 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="미리내집,미리내집 823가구,신혼부부 장기전세,마곡엠밸리16단지,SH 장기전세,12월 넷째 주 청약,남한산성입구역 한신더휴 아르크엘,평택 고덕 공공분양,디에이치 반포124,청약 일정">
  <h2>미리내집 823가구 오늘 공고, 12월 넷째 주 청약 일정</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 미리내집 823가구 오늘 공고"></span>

  <p><strong>3줄 요약</strong><br>서울시 신혼부부 장기전세 미리내집 823가구 모집 공고가 오늘(21일) 나오고, 접수는 1월 4~6일입니다.<br>이번 주 전국 청약은 10곳 3,929가구인데 서울과 인천은 한 곳도 없고, 22일 1순위가 몰려 있습니다.<br>디에이치 반포124는 모집공고가 또 밀려 청약이 내년 1월로 넘어갈 가능성이 커졌습니다.</p>

  <p>미리내집 모집 공고가 오늘 나옵니다. 서울시는 신혼부부용 장기전세주택 미리내집 823가구를 모집한다고 밝혔습니다. 2024년 첫 공급 이후 한 번에 나오는 물량으로는 가장 많습니다. 강서구 마곡동과 서초구 방배동 등 5개 자치구 6개 단지에서 387가구를 새로 공급하고, 기존 81개 단지에서 436가구를 다시 내놓습니다. 단지 수로는 모두 87곳입니다.</p>
  <p>이번 주 청약 시장은 조용한 편입니다. 리얼투데이 집계로 12월 넷째 주 전국 청약은 10곳 3,929가구입니다. 전주 1,821가구보다는 두 배 넘게 늘었지만, 둘째 주 9,666가구에 비하면 절반이 안 됩니다. 서울과 인천에는 청약 단지가 없고 경기와 부산이 중심입니다. 서울에서 집을 찾는 신혼부부라면 이번 주는 일반 분양보다 미리내집 공고문을 먼저 읽는 편이 시간을 아끼는 길입니다.</p>
  <p>연말이라 일정이 짧게 끊깁니다. 25일 성탄절이 끼면서 청약 접수는 21~23일 사흘에 몰렸고, 미리내집 접수는 새해 첫 주로 넘어갔습니다. 공고를 읽고 서류를 챙길 시간이 2주 정도 있는 셈입니다.</p>

  <h3>이번 주 날짜별 청약 일정</h3>
  <div class="chart" data-img="카드뉴스 2번 · 이번 주 청약 달력, 날짜순으로">
    <h3>12월 넷째 주 달력</h3>
    <div class="statrow"><span class="big" style="white-space:nowrap">21일</span>
      <span class="desc">미리내집 공고 · 특별공급</span></div>
    <div class="statrow"><span class="big" style="white-space:nowrap">22일</span>
      <span class="desc">1순위 (성남·평택 등)</span></div>
    <div class="statrow"><span class="big" style="white-space:nowrap">23일</span>
      <span class="desc">2순위 · 아트팰리스 발표</span></div>
    <div class="statrow"><span class="big" style="white-space:nowrap">24일</span>
      <span class="desc">일반주택형 미리내집 공고 예정</span></div>
    <div class="statrow"><span class="big" style="white-space:nowrap">1월 4일</span>
      <span class="desc">미리내집 접수 (6일까지)</span></div>
    <p class="cap">리얼투데이 집계, 서울시 발표 보도 기준입니다. 단지마다 일정이 다를 수 있으니 청약홈과 SH 공고문으로 확인하십시오.</p>
  </div>
  <p>월요일인 21일은 특별공급, 22일은 1순위, 23일은 2순위 접수입니다. 이번 주 단지 대부분이 이 순서를 따릅니다. 같은 23일에는 지난주 1순위를 받은 서초 롯데캐슬 아트팰리스의 당첨자 발표가 있습니다. 1순위 92가구에 2,257명이 몰려 24.5대 1이었던 단지라, 당첨 가점 커트라인이 얼마에서 끊겼는지 함께 나옵니다. 계약은 1월 4~6일로 미리내집 접수와 날짜가 겹칩니다.</p>
  <p>24일에는 서울시가 아파트형과 별도로 일반주택형 미리내집 공고를 낼 예정입니다. 아파트형 공고를 보고 맞는 단지가 없으면 24일 공고를 한 번 더 보면 됩니다. 두 공고는 주택 유형과 단지가 다르니, 같은 사람이 어느 쪽에 넣을 수 있는지는 각 공고문의 중복 신청 조항을 확인해야 합니다.</p>

  <h3>미리내집 823가구, 무엇이 나오나</h3>
  <div class="chart" data-img="카드뉴스 3번 · 미리내집 823가구, 신규 387 · 재공급 436">
    <h3>미리내집 9차 모집 구성 (가구)</h3>
    <div class="bar"><label>재공급 (81개 단지)</label>
      <div class="rail"><div class="fill" style="width:100%">436</div></div></div>
    <div class="bar"><label>신규 (6개 단지)</label>
      <div class="rail"><div class="fill" style="width:88.8%">387</div></div></div>
    <p class="cap">서울시 발표(헤럴드경제·이투데이·아시아경제 보도) 기준입니다. 막대 길이는 436가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>새로 나오는 물량에서 가장 큰 곳은 강서구 마곡엠밸리16단지 240가구입니다. 신규 387가구의 60%가 넘습니다. 그 밖에 성동구 성수동1가 오티에르 포레 9가구, 강동구 둔촌동 올림픽파크 서한포레스트 9가구, 마포구 공덕동 마포자이힐스테이트 라첼스 8가구가 보도됐고, 서초구 방배동 단지도 포함됐습니다. 재공급 436가구는 이미 입주한 81개 단지에서 빈 집을 다시 모집하는 물량이라, 마포·반포·청담처럼 선호도가 높은 지역 단지가 섞여 있습니다.</p>
  <p>왜 중요한가를 숫자로 보면 이렇습니다. 미리내집은 2024년 첫 공급 이후 이번까지 누적 8,928가구가 됩니다. 서울시가 세운 올해 목표 4,000가구도 이번 모집으로 채운다고 밝혔습니다. 지난 8월 아파트형 모집이 496가구였으니 이번에는 그보다 1.7배 가까이 많습니다. 서울 전세 매물이 줄고 전셋값이 오르는 시기라, 시세보다 낮은 보증금으로 길게 살 수 있는 집의 가치가 더 커졌습니다.</p>

  <h3>미리내집 보증금, 마곡엠밸리16단지는 얼마</h3>
  <div class="chart" data-img="카드뉴스 4번 · 마곡엠밸리16단지 보증금, 입주 때 얼마">
    <h3>마곡엠밸리16단지 전세보증금 (원)</h3>
    <div class="bar"><label>84㎡ 보증금</label>
      <div class="rail"><div class="fill" style="width:100%">6억1,932만</div></div></div>
    <div class="bar"><label>59㎡ 보증금</label>
      <div class="rail"><div class="fill" style="width:78.1%">4억8,360만</div></div></div>
    <div class="bar"><label>84㎡ 분할납부 때 입주금</label>
      <div class="rail"><div class="fill gray" style="width:70%"></div><span class="railval">4억3,352만</span></div></div>
    <div class="bar"><label>59㎡ 분할납부 때 입주금</label>
      <div class="rail"><div class="fill gray" style="width:54.7%"></div><span class="railval">3억3,852만</span></div></div>
    <p class="cap">보증금은 서울시 발표 보도 기준입니다. 분할납부 입주금은 보증금의 70%로 계산한 예시이며, 나머지 30%에는 이자가 붙습니다. 막대 길이는 6억1,932만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>미리내집 보증금은 주변 전세 시세의 80% 이하로 정합니다. 마곡엠밸리16단지는 59㎡가 4억8,360만원, 84㎡가 6억1,932만원입니다. 다른 단지 보도치를 보면 힐스테이트 마포더퍼스트 59㎡ 6억4,662만원, 아크로 리츠카운티 44㎡ 6억450만원, 오티에르 포레 59㎡ 약 5억1,324만원입니다. 같은 59㎡라도 지역에 따라 1억5,000만원 넘게 차이가 납니다.</p>
  <p>입주 때 목돈 부담을 줄이는 방법이 분할납부입니다. 보증금의 70%만 내고 들어가 나머지 30%는 나갈 때까지 미룰 수 있습니다. 마곡엠밸리16단지 59㎡라면 입주 때 3억3,852만원, 84㎡라면 4억3,352만원입니다. 시세 대비로는 80%의 70%라 입주 때 내는 돈이 주변 전세의 56% 이하가 됩니다. 다만 미룬 30%에는 이자가 붙으니, 이자와 전세대출 이자를 나란히 놓고 어느 쪽이 싼지 따져 봐야 합니다.</p>
  <p>자주 헷갈리는 점은 거주 기간입니다. 기본은 최장 10년이고, 그 사이 아이를 낳으면 최장 20년까지 늘어납니다. 신청 자격은 공고일 현재 서울에 사는 무주택 세대 구성원으로, 혼인신고 7년 이내 신혼부부나 입주 전까지 혼인을 증명할 수 있는 예비신혼부부입니다. 소득과 자산 기준, 우선순위 배점은 공고문 표로 확인해야 합니다. 당첨자 발표는 5월 31일로 보도돼 접수부터 발표까지 다섯 달 가까이 걸립니다.</p>

  <h3>22일 1순위, 성남 남한산성입구역·평택 고덕</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 이번 주 전국 3,929가구, 서울은 0"></span>
  <p>이번 주 일반 청약에서 수도권 실수요자가 볼 곳은 두 지역입니다. 성남시 중원구 금광동 남한산성입구역 한신더휴 아르크엘은 22일 1순위를 받습니다. 지하철 8호선 남한산성입구역을 걸어서 이용할 수 있고 잠실역까지 갈아타지 않고 갈 수 있다는 점이 내세워졌습니다. 다만 전체 가구 수와 일반분양 물량이 매체마다 다르게 보도돼, 정확한 숫자는 청약홈 공고문으로 확인하는 것이 안전합니다.</p>
  <p>물량은 평택이 가장 많습니다. 평택 고덕국제신도시에서 민간참여 공공분양 2,000가구 남짓이 이번 주 청약에 나서, 이번 주 전국 물량의 절반을 넘습니다. 공공분양은 민영 아파트와 달리 무주택 요건과 소득·자산 기준이 붙고 청약통장도 납입 횟수와 금액을 봅니다. 민영 1순위처럼 생각하고 넣었다가 부적격이 나오는 일이 잦은 유형이니, 내 통장의 인정 금액을 청약홈 순위확인서로 먼저 뽑아 보는 것이 순서입니다.</p>
  <p>서울과 인천은 이번 주 청약이 없습니다. 견본주택도 전국에서 한 곳만 문을 엽니다. 연말 공급이 끊기는 시기라, 서울 분양을 기다리는 사람은 새해 1월 일정과 반포124 공고 날짜를 함께 보면 됩니다.</p>

  <h3>디에이치 반포124 공고, 또 밀렸다</h3>
  <p>서초구 디에이치 반포124의 입주자모집공고가 또 연기됐습니다. 조합이 낸 서류 일부가 미비해 서초구가 보완을 요구한 것으로 알려졌습니다. 업계에서는 빨라야 24일 공고가 나올 것으로 보고 있고, 당초 28일로 잡혔던 특별공급은 내년 1월로 넘어갈 가능성이 큽니다. 3.3㎡당 9,768만원으로 분양가상한제 단지 가운데 가장 비싼 분양가가 정해진 단지이고, 일반분양은 1,801가구입니다.</p>
  <p>이 단지를 기다리는 사람이 챙길 것은 날짜가 바뀌어도 그대로인 조건입니다. 자격과 순위는 공고일 기준으로 따지기 때문에, 공고가 밀리면 그 사이 통장 가입 기간이나 무주택 기간이 달라질 수 있습니다. 반대로 공고일 전까지 바꿔야 할 것이 있다면 시간이 조금 더 생긴 셈입니다. 공고가 나오는 날 계약금과 잔금 일정, 재당첨 제한을 공고문으로 다시 보는 것이 좋습니다.</p>

  <h3>미리내집 신청 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 미리내집 신청 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="mr1221-06-check.png" src="../images/cards/report/mr1221-06-check.png" alt="체크포인트 카드 · 1. 혼인 7년 안, 2. 공고일 서울 거주, 3. 분할납부 이자" loading="lazy" width="1080" height="1080">
    <figcaption>미리내집 신청 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>혼인 7년 안</strong>. 예비신혼부부는 입주 전까지 혼인을 증명해야 합니다.</li>
    <li><strong>공고일 서울 거주</strong>. 무주택 세대 구성원이어야 합니다.</li>
    <li><strong>분할납부 이자</strong>. 미룬 30%의 이자와 전세대출 이자를 비교합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>미리내집</strong> 823가구 공고가 오늘 나오고, 접수는 1월 4~6일입니다. 마곡엠밸리16단지 240가구를 포함해 신규 387가구, 재공급 436가구입니다. <span class="mark">이번 주 서울 아파트 청약은 없습니다.</span> 전국 10곳 3,929가구는 22일 1순위에 몰려 있고, 23일에는 아트팰리스 당첨자가 발표됩니다. 반포124는 공고가 또 밀려 1월 청약이 유력하니, 신혼부부는 미리내집 공고문부터 읽고 서류를 챙겨 두면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 미리내집 단지별 보증금·자격은 21일 게시되는 SH 모집 공고문이 기준입니다. 청약 일정은 리얼투데이 집계 보도 기준이며 단지별로 다를 수 있으니 청약홈에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 서울시 미리내집 9차 모집 발표(2026-12-20, 헤럴드경제·이투데이·아시아경제·이데일리 보도) · 리얼투데이 12월 넷째 주 분양 일정(서울경제·서울경제TV 2026-12-18~20) · SBS Biz·딜사이트 디에이치 반포124 공고 연기(2026-12-18) · 청약홈<br>
  © 2026 부동산 인사이트 · 데이터 기준일 {DATE} · <a href="../index.html">← 홈으로</a>
</footer>'''
KW = "미리내집"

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
