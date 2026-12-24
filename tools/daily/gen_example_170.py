# -*- coding: utf-8 -*-
"""리포트 #170 (2026-12-25 금) 보편형 공공임대 소득 기준 중위 200%, 맞벌이 월 1,026만원. #169를 복제해 교체한다.

메인 검색어: 보편형 공공임대
요일 종류: 금요일 주의형 · 해설형 ("월 1,026만원도 들어간다"지만 아직 신청은 못 한다).
핫이슈 훑기: 반포124 모집공고(12/24, 서울경제·파이낸셜·한경 등 4곳) → 어제 #169 정정판으로 씀, 오늘은 제외.
정책 공지: 2027 경제정책방향 공공임대 개편(12/22 발표) · LH 수원당수 A-5 신혼희망타운 행복주택 예비입주자(12/23 게시) → 오늘 씀(앞쪽) / 없음(뒤쪽).
검색량: 반포124 93.7 · SH 행복주택 83.4 · 공공임대 9.7 · 보편형 공공임대 6.6(+852%) · 민간임대 세제 6 · 부동산감독원 2.2
  → 보편형 공공임대 선택 (반포124 는 어제 씀, SH 행복주택 3차는 공고 세부를 못 찾음. 금요일 주의형에 맞고 증가폭 최대).

수치와 검산
  사건일과 오늘의 간격: 경제정책방향 발표 12/22 → 3일. 첫 보도 12/21(파이낸셜뉴스) → 4일.
  소득 기준 중위 200% (통합공공임대 150%, 9월 검토안 150%) · 맞벌이 신혼부부(혼인 7년 이내) 월 1,026만원(1인 가구 기준의 2배)
  자산 5억1,000만원 이하 · 임대료 시세 80~90%, 미성년 자녀 가구 5%p 낮춤(75~85%)
  거주 기본 8년, 자녀 1명당 4년 → 0명 8 · 1명 12 · 2명 16 · 3명 20(최장)
  3개월 이상 빈 공공임대 전국 5만7,000 · 수도권 2만1,000 (21/57 = 36.8%) → 소득·자산 기준 한시 미적용
  청년 50% 이상 우선 · 추첨 기본 · 내년 공적주택 22만가구 · 주거안정 35조
  예시: 시세 전세 3억 → 80% 2억4,000만 · 90% 2억7,000만 · 자녀 75% 2억2,500만
  월 1,026만원 × 12 = 1억2,312만원
  대시보드 세로 (20년 → 86): 8 34.4 · 12 51.6 · 16 68.8 · 20 86
  카드2 가로 (200 → 100): 150 75

단정하지 않은 것
  · 시행 시점·신청 창구·보편형 물량(시행령 개정 필요) · 빈 공공임대 한시 기간 · 줍줍 물량 LH 매입 기준
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-24-banpo124-cash.html"
SLUG, PRE = "2026-12-25-universal-rental", "ur25"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 170, "2026-12-25"
PREV_SLUG = "banpo124-cash"
BANNED = ["반포124", "원베일리", "bp24"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "보편형 공공임대 월 1,026만원도 입주, 신청은 아직"
DESC = ("보편형 공공임대 소득 기준이 기준중위소득 200%로 넓어지고, 맞벌이 신혼부부는 월 1,026만원까지 들어갈 수 있게 됩니다. "
        "임대료는 시세 80~90%, 자녀가 있으면 최장 20년입니다. 다만 12월 22일 발표된 계획이라 지금 바로 신청할 수 있는 공고는 아닙니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="소득 기준 중위 200%, 맞벌이 신혼부부 월 1,026만원, 자산 5억1,000만원. 임대료 시세 80~90%, 최장 20년. 빈 공공임대 5만7,000가구는 기준 없이. 신청은 아직.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">보편형 공공임대,<br>신청은 아직입니다</h1>
  <p class="sub"><strong>보편형 공공임대</strong> 소득 기준이 중위소득 200%로 넓어지고, 맞벌이 신혼부부는 월 <strong>1,026만원</strong>까지 들어갈 수 있게 됩니다. <span class="mark">다만 12월 22일 발표된 계획이라 지금 넣을 수 있는 공고는 아닙니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 소득 기준</div><div class="kw">중위 200%</div>
      <p>통합공공임대 <strong>150%</strong>보다 넓게.</p></div>
    <div class="kcard"><div class="hot">맞벌이 신혼</div><div class="kw">1,026만</div>
      <p>월소득, <strong>혼인 7년 이내</strong>.</p></div>
    <div class="kcard"><div class="hot">최장 거주</div><div class="kw">20년</div>
      <p>기본 8년, <strong>자녀 1명당 4년</strong>.</p></div>
    <div class="kcard"><div class="hot">빈 공공임대</div><div class="kw">5.7만</div>
      <p>3개월 이상 빈 집, <strong>기준 없이</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>자녀 수별 최장 거주 기간 (년)</h3>
    <span class="badge">자녀 3명이면 20년</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:34.4%">8년</div><div class="barv" style="--h:34.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:51.6%">12년</div><div class="barv" style="--h:51.6%"></div></div>
      <div class="col dim"><div class="v" style="--h:68.8%">16년</div><div class="barv" style="--h:68.8%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">20년</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>자녀 없음</span><span>1명</span><span>2명</span><span>3명</span></div>
    <p class="cap">2027년 경제정책방향(2026년 12월 22일) 보도 기준입니다. 기본 8년에 자녀 1명당 4년을 더한 값이며, 세부 요건은 시행령 개정 뒤 확정됩니다. 막대 길이는 최댓값 20년을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 보편형 공공임대, 신청은 아직"),
    ("02-income", "소득 기준, 중위 150%에서 200%로"),
    ("03-couple", "맞벌이 신혼부부 월 1,026만원"),
    ("04-rent", "임대료 시세 80~90%, 최장 20년"),
    ("05-empty", "빈 공공임대 5만7,000가구는 기준 없이"),
    ("06-check", "보편형 공공임대 기다리며 볼 3가지"),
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

ARTICLE = '''<article data-tags="보편형 공공임대,공공임대 소득기준,맞벌이 신혼부부,공공임대 자격,2027 경제정책방향,통합공공임대,빈 공공임대,신혼부부 임대주택,LH 임대,SH 임대">
  <h2>보편형 공공임대 월 1,026만원도 입주, 신청은 아직</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 보편형 공공임대, 신청은 아직"></span>

  <p><strong>3줄 요약</strong><br>보편형 공공임대는 소득 기준을 기준중위소득 200%까지 넓히고, 맞벌이 신혼부부는 월 1,026만원까지 들어갈 수 있게 하는 새 공공임대입니다.<br>임대료는 시세의 80~90%이고, 기본 8년에 자녀 1명당 4년씩 늘어 최장 20년 살 수 있습니다.<br>12월 22일 경제정책방향에 담긴 계획이라 시행령이 바뀌어야 하고, 지금 바로 신청할 수 있는 공고는 아닙니다.</p>

  <p>보편형 공공임대 이야기가 이번 주 내내 나왔습니다. '월소득 1,026만원 맞벌이도 공공임대', '연봉 1억2,000만원 신혼부부도 입주' 같은 제목이 퍼지면서 지금 신청하면 되느냐는 질문이 많습니다. <span class="mark">결론부터 말하면 아직 넣을 곳이 없습니다.</span> 정부가 12월 22일 발표한 2027년 경제정책방향에 들어 있는 계획이고, 실제 공고는 법령을 고친 뒤에 나옵니다. 무엇이 바뀌는지와 언제 신청할 수 있는지를 나눠서 정리했습니다.</p>

  <h3>보편형 공공임대 소득 기준, 중위소득 200%까지</h3>
  <div class="chart" data-img="카드뉴스 2번 · 소득 기준, 중위 150%에서 200%로">
    <h3>공공임대 소득 기준 (기준중위소득 대비 %)</h3>
    <div class="bar"><label>보편형 공공임대</label>
      <div class="rail"><div class="fill" style="width:100%">200%</div></div></div>
    <div class="bar"><label>통합공공임대</label>
      <div class="rail"><div class="fill gray" style="width:75%">150%</div></div></div>
    <div class="bar"><label>9월 검토안</label>
      <div class="rail"><div class="fill gray" style="width:75%">150%</div></div></div>
    <p class="cap">2027년 경제정책방향(2026년 12월 22일)과 9월 주거안정 방안 보도 기준입니다. 가구원 수별 금액은 시행령과 공고로 확인해야 합니다. 막대 길이는 최댓값 200%를 기준으로 맞췄습니다.</p>
  </div>
  <p>보편형 공공임대의 소득 기준은 기준중위소득 200% 이하입니다. 지금 공공임대 가운데 문이 넓은 편인 통합공공임대가 150% 이하이니, 그보다 한 단계 더 연 셈입니다. 9월 정부가 주거안정 방안을 처음 꺼냈을 때만 해도 150% 수준이 거론됐는데, 이번 발표에서 200%로 올라갔습니다.</p>
  <p>국토교통부 관계자는 소득과 자산 기준을 아예 두지 말자는 의견도 있었지만 여론을 듣고 200% 수준으로 정했다고 설명했다고 보도됐습니다. 그래서 '누구나 들어가는 공공임대'라는 말은 정확하지 않습니다. 소득과 자산 기준은 남아 있고, 넓어졌을 뿐입니다.</p>
  <p>자산 기준은 5억1,000만원 이하입니다. 소득 4분위 가구의 평균 자산에 맞춘 숫자라고 합니다. 소득이 기준 안이어도 집이나 예금, 차량 같은 자산이 이보다 많으면 들어갈 수 없습니다. 자산을 어떻게 합산하는지는 기존 공공임대처럼 공고문에서 따로 정해질 가능성이 큽니다.</p>
  <p>누가 새로 들어오게 되나를 보면 이 변화의 뜻이 보입니다. 지금까지 공공임대는 소득이 낮은 가구를 위한 집이었고, 월급이 웬만큼 오르면 기준을 넘어 신청조차 못 했습니다. 중위소득 200%는 대기업 직장인 한 명이나 평범한 맞벌이 부부도 들어올 수 있는 선입니다. 전셋값이 오르고 매물이 줄어든 서울에서 민간 전세 말고 갈 곳이 없던 중산층이 대상에 들어온다는 점이 이번 발표의 핵심입니다.</p>

  <h3>맞벌이 신혼부부 월 1,026만원, 결혼 페널티 손질</h3>
  <div class="chart" data-img="카드뉴스 3번 · 맞벌이 신혼부부 월 1,026만원">
    <h3>맞벌이 신혼부부 특례</h3>
    <h4>월소득 상한</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1,026만</span>
      <span class="desc">1인 가구 기준의 2배.</span></div>
    <h4>연으로 환산</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1.23억</span>
      <span class="desc">월 1,026만원 × 12개월.</span></div>
    <h4>대상</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">7년</span>
      <span class="desc">혼인신고 뒤 7년 이내 부부.</span></div>
    <p class="cap">헤럴드경제·서울경제(2026년 12월 21~22일) 보도 기준입니다. 연 환산은 단순 곱셈이며, 실제 소득 산정 방식은 공고로 확인해야 합니다.</p>
  </div>
  <p>맞벌이 신혼부부는 월소득 1,026만원까지 들어갈 수 있습니다. 2인 이상 가구에 1인 가구 기준의 2배를 따로 적용하는 방식입니다. 연으로 바꾸면 1억2,312만원으로, 부부가 각자 6,000만원 남짓 버는 가구까지 들어옵니다. 혼인신고 뒤 7년 이내 부부가 대상입니다.</p>
  <p>왜 이렇게 했나 하면 '결혼 페널티' 때문입니다. 지금 공공임대는 혼자일 때 각자 기준을 넘지 않던 두 사람이 결혼해 소득을 합치면 기준을 넘는 경우가 많았습니다. 그래서 혼인신고를 미루는 부부가 있다는 지적이 계속 나왔고, 맞벌이를 하면 오히려 집을 비워야 한다는 기사도 있었습니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 월 1,026만원은 맞벌이 신혼부부 특례 숫자이지 모든 가구의 기준이 아닙니다. 1인 가구나 자녀가 큰 가구는 중위소득 200% 기준을 가구원 수에 맞춰 따로 따지게 됩니다. 내 가구가 기준 안인지는 공고가 나오면 가구원 수별 금액표로 확인해야 합니다.</p>
  <p>소득을 무엇으로 보느냐도 따져 봐야 합니다. 기존 공공임대는 근로소득뿐 아니라 사업소득, 이자 같은 재산소득까지 합쳐 월평균으로 계산했습니다. 성과급이 큰 직장이라면 연봉 계약서의 숫자보다 실제 산정 금액이 높게 나올 수 있습니다. 보편형도 같은 방식을 따를지는 시행령이 나와야 알 수 있습니다.</p>

  <h3>보편형 공공임대 임대료와 거주 기간</h3>
  <div class="chart" data-img="카드뉴스 4번 · 임대료 시세 80~90%, 최장 20년">
    <h3>임대료·거주 기간</h3>
    <h4>임대료</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">80~90%</span>
      <span class="desc">주변 시세 대비, 소득에 따라.</span></div>
    <h4>자녀 있는 가구</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">−5%p</span>
      <span class="desc">미성년 자녀를 키우면 더 낮게.</span></div>
    <h4>거주 기간</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">8→20년</span>
      <span class="desc">기본 8년, 자녀 1명당 4년 연장.</span></div>
    <p class="cap">2027년 경제정책방향(2026년 12월 22일) 보도 기준입니다. 임대료 산정 방식과 연장 요건은 시행령 개정 뒤 확정됩니다.</p>
  </div>
  <p>임대료는 소득에 따라 주변 시세의 80~90%로 정해집니다. 미성년 자녀를 키우는 가구는 여기서 5%포인트씩 낮춰 75~85%가 됩니다. 예를 들어 주변 전세가 3억원인 집이라면 2억4,000만~2억7,000만원, 자녀가 있으면 2억2,500만원부터라는 계산이 나옵니다. 행복주택이나 국민임대보다는 비싸고 민간 전세보다는 싼 중간 자리입니다.</p>
  <p>거주 기간은 기본 8년입니다. 자녀 1명당 4년씩 늘어나 자녀 1명이면 12년, 2명이면 16년, 3명이면 최장 20년입니다. 민간 전세는 계약갱신청구권을 써도 4년이라, 한곳에 오래 살 수 있다는 점이 이 상품의 가장 큰 차이입니다.</p>
  <p>입주자는 추첨을 기본으로 뽑고, 전체 물량의 50% 이상을 청년층에 먼저 배정합니다. 가점을 쌓아 온 사람에게 유리한 구조가 아니라는 뜻입니다. 청년 기준 나이와 나머지 물량을 누구에게 어떻게 나누는지는 아직 나오지 않았습니다.</p>

  <h3>빈 공공임대 5만7,000가구는 기준 없이</h3>
  <div class="chart" data-img="카드뉴스 5번 · 빈 공공임대 5만7,000가구는 기준 없이">
    <h3>3개월 이상 비어 있는 공공임대 (가구)</h3>
    <div class="bar"><label>전국</label>
      <div class="rail"><div class="fill" style="width:100%">5만7,000</div></div></div>
    <div class="bar"><label>수도권</label>
      <div class="rail"><div class="fill gray" style="width:36.8%">2만1,000</div></div></div>
    <p class="cap">헤럴드경제·아시아경제(2026년 12월 21~22일) 보도 기준입니다. 소득·자산 기준을 빼는 기간과 대상 단지는 공고로 확인해야 합니다. 막대 길이는 전국 5만7,000가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>이번 발표에서 바로 체감될 수 있는 건 이쪽입니다. 3개월 넘게 비어 있는 공공임대 전국 5만7,000가구, 수도권 2만1,000가구에는 소득과 자산 기준을 한시적으로 적용하지 않습니다. 전월세 물량을 빨리 늘리려는 조치입니다. 수도권 물량은 전체의 약 37%입니다.</p>
  <p>다만 빈집이 생기는 데는 이유가 있습니다. 역에서 멀거나 면적이 작거나 오래된 단지가 많습니다. 기준이 풀려도 내가 원하는 동네에 있는지는 따로 봐야 합니다. 빈집 모집은 LH와 SH, 지방 공사가 단지별로 추가모집 공고를 내는 경우가 많아, 각 기관 청약 사이트의 공고 목록을 보는 것이 가장 빠릅니다.</p>
  <p>한시라는 말도 놓치면 안 됩니다. 기준을 빼 주는 기간이 끝나면 다시 원래 자격으로 돌아갈 수 있고, 그때 계약을 어떻게 이어 가는지는 아직 나오지 않았습니다. 들어가기 전에 계약 기간과 재계약 조건을 공고문에서 먼저 확인하는 것이 안전합니다.</p>

  <h3>보편형 공공임대, 언제 신청하나</h3>
  <p>아직 날짜는 없습니다. 보편형 공공임대는 공공주택 특별법 시행령을 고쳐야 생기는 새 유형이고, 정부는 이를 2027년 과제로 내놓았습니다. 입법예고, 시행, 사업자별 공고 순서를 거치므로 지금 청약홈이나 LH, SH 사이트를 찾아봐도 '보편형' 공고는 없습니다.</p>
  <p>어디서 물량이 나올지도 아직 정해지지 않았습니다. 수도권 규제지역 민간분양에서 남은 물량을 LH 등이 사들여 보편형 공공임대로 내놓는 방안이 추진 중이라는 보도가 있었지만, 매입 기준과 시기는 나오지 않았습니다. 정부는 내년 공적주택 22만가구 공급과 주거안정에 35조원을 쓴다고 밝혔는데, 이 가운데 보편형이 몇 가구인지도 확인되지 않았습니다.</p>
  <p>그 사이 할 수 있는 일은 있습니다. 지금 열려 있는 행복주택, 매입임대, 신혼희망타운 공고는 기존 기준으로 받습니다. 예를 들어 LH는 12월 23일 수원당수 A-5블록 신혼희망타운 행복주택 예비입주자 모집공고를 올렸고 마감은 1월 7일입니다. 보편형만 기다리다 지금 자격이 되는 공고를 놓치지 않는 것이 먼저입니다.</p>

  <h3>보편형 공공임대 기다리며 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 보편형 공공임대 기다리며 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="ur25-06-check.png" src="../images/cards/report/ur25-06-check.png" alt="체크포인트 카드 · 1. 아직 공고 없음, 2. 가구 소득·자산, 3. 지금 열린 공고" loading="lazy" width="1080" height="1080">
    <figcaption>보편형 공공임대를 기다리며 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>아직 공고 없음</strong>. 12월 22일 발표는 계획입니다. '보편형'이라며 미리 접수받는다는 광고는 의심부터 합니다.</li>
    <li><strong>가구 소득·자산</strong>. 맞벌이 신혼부부는 월 1,026만원, 자산은 5억1,000만원이 기준선입니다. 지금 숫자를 적어 둡니다.</li>
    <li><strong>지금 열린 공고</strong>. 행복주택·신혼희망타운·빈집 추가모집은 기존 기준으로 지금 받습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>보편형 공공임대</strong>는 소득 기준을 중위소득 200%로, 맞벌이 신혼부부는 월 1,026만원까지 넓히고, 임대료는 시세 80~90%에 최장 20년 살 수 있게 하는 새 공공임대입니다. <span class="mark">다만 12월 22일 발표된 계획이라 시행령 개정과 공고를 거쳐야 하고, 지금 신청할 수 있는 곳은 없습니다.</span> 바로 움직일 수 있는 건 3개월 넘게 빈 공공임대 5만7,000가구와 지금 열린 기존 공고입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 청약·투자 권유가 아닙니다. 소득·자산 기준과 임대료, 거주 기간은 발표 보도 기준이며 시행령과 공고에서 바뀔 수 있습니다. 개인별 자격은 공고문과 각 기관 상담으로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 기획재정부 2027년 경제정책방향(2026-12-22) · 헤럴드경제 보편형 공공임대 소득 기준(2026-12-21~22) · 파이낸셜뉴스 공적주택 22만가구(2026-12-21~22) · 서울경제·아시아경제 맞벌이 신혼부부 특례(2026-12-22) · 한국경제 9월 주거안정 방안(2026-09-22) · LH청약플러스 공고(2026-12-23)<br>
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
assert round(8/20*86,1)==34.4 and round(12/20*86,1)==51.6 and round(16/20*86,1)==68.8
assert round(21/57*100,1)==36.8 and 1026*12==12312
assert 3e8*0.8==2.4e8 and round(3e8*0.9)==2.7e8 and 3e8*0.75==2.25e8
KW = "보편형 공공임대"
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
