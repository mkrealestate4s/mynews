# -*- coding: utf-8 -*-
"""리포트 #147 (2026-12-03 목) 디에이치 반포124 분양가 재심의 D-1. #146을 복제해 교체한다.

메인 검색어: 디에이치 반포124
요일 종류: 목요일 청약 단지 한 곳 깊게 · 비교형 (조합 요구가 vs 시장 전망 vs 원베일리 실거래).
핫이슈 훑기: 반포124 분양가 심의 보류·재심의(MTN 11/18 · 매일경제 · 블로그 정리) / 청량리 줍줍(1년 전 기사 섞임, 보류)

수치와 검산
  사건일과 오늘의 간격: 서초구 분양가심의위 보류 11/18 → 15일. 리드는 '재심의 12/4 14시 = D-1' (새 사건).
    #130(11/19, 2주 전)은 보류 소식 없이 '공고 11/27 예정'으로 썼다. 새 숫자 = 재심의 일정·조합 요구 1억 이상·공고 지연.
  조합 요구 3.3㎡당 1억원 이상(보도) · 시장 전망 8,000만원 이상 · 9,000만원대 초반 거론(관측)
  84㎡(공급 34평 가정): 1억 34억 · 9,000만 30억6,000 · 8,000만 27억2,000 · 차이 1억 vs 8천 = 6억8,000
  59㎡(25평 가정): 1억 25억 · 9,000만 22억5,000 · 8,000만 20억
  원베일리 84㎡: 2025.3 70억 · 2025.6 72억 (보도)
  대시보드 세로 (2억 → 86): 1억 43 · 9,000만 38.7 · 8,000만 34.4
  카드2 가로 (72 → 100): 70 97.2 · 34 47.2 · 30.6 42.5 · 27.2 37.8
  카드5: 34 − 2 = 32 · 30.6 − 2 = 28.6 · 27.2 − 2 = 25.2

단정하지 않은 것
  · 분양가: 미정(재심의 결과 전) · 심의위 적정가 의견: 블로그 출처라 쓰지 않음
  · 일정: 공고·특공·1순위 모두 미정 · 원베일리 지금 시세: 2025년 거래
  · 대출 한도: 2025년 10·15 대책 보도 기준, 개인 한도는 은행
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-02-jeonse-loan-nonresident.html"
SLUG, PRE = "2026-12-03-banpo124-price-review", "dbr"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 147, "2026-12-03"
PREV_SLUG = "jeonse-loan-nonresident"
BANNED = ["전세대출", "jsl-"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "디에이치 반포124 분양가, 내일 재심의"
DESC = ("디에이치 반포124 분양가가 12월 4일 서초구 분양가심의위원회에서 다시 심의됩니다. 11월 18일 한 차례 보류됐고, "
        "모집공고와 청약 일정은 정해지지 않았습니다. 3.3㎡당 8,000만원과 1억원이면 84㎡ 분양가가 6억8,000만원 벌어집니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="11월 18일 보류, 12월 4일 재심의. 조합 요구 3.3㎡당 1억원 이상, 시장 전망 8,000만원 이상. 84㎡면 27억~34억.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">디에이치 반포124,<br>분양가 내일 재심의</h1>
  <p class="sub"><strong>디에이치 반포124</strong> 분양가가 <strong>12월 4일</strong> 서초구 분양가심의위원회에서 다시 심의됩니다. 11월 18일 한 차례 결론을 내지 못했고, 11월 27일로 잡혀 있던 모집공고도 밀렸습니다. <span class="mark">분양가와 청약 날짜는 아직 정해지지 않았습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 재심의 D-1</div><div class="kw">12월 4일</div>
      <p>서초구 <strong>분양가심의위</strong> 오후 2시.</p></div>
    <div class="kcard"><div class="hot">조합 요구</div><div class="kw">1억+</div>
      <p>3.3㎡당 <strong>1억원 이상</strong> (보도).</p></div>
    <div class="kcard"><div class="hot">84㎡ 차이</div><div class="kw">6.8억</div>
      <p>8,000만 vs <strong>1억원</strong> 가정.</p></div>
    <div class="kcard"><div class="hot">모집공고</div><div class="kw">미정</div>
      <p>당초 <strong>11월 27일</strong>에서 밀림.</p></div>
  </div>

  <div class="colchart">
    <h3>3.3㎡당 가격, 원베일리와 반포124 거론가 (원)</h3>
    <span class="badge">어느 쪽이든 절반 아래</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">2억</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:43%">1억</div><div class="barv" style="--h:43%"></div></div>
      <div class="col"><div class="v gtx" style="--h:38.7%">9,000만</div><div class="barv" style="--h:38.7%"></div></div>
      <div class="col"><div class="v gtx" style="--h:34.4%">8,000만</div><div class="barv" style="--h:34.4%"></div></div>
    </div>
    <div class="collbl"><span>원베일리 84㎡ 거래</span><span>조합 요구</span><span>거론되는 값</span><span>시장 전망</span></div>
    <p class="cap">원베일리는 2025년 3월 84㎡ 70억원 거래로 3.3㎡당 2억원을 처음 넘었다는 보도 기준입니다. 반포124 세 값은 보도된 요구가와 전망치로 확정 분양가가 아닙니다. 막대 길이는 최댓값 2억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 디에이치 반포124 분양가 내일 재심의"),
    ("02-vs", "디에이치 반포124 84㎡, 어느 값이든 원베일리 절반 아래"),
    ("03-when", "디에이치 반포124, 보류에서 재심의까지"),
    ("04-gap", "1,000만원 차이가 84㎡에선 3억4,000만원"),
    ("05-cash", "대출은 2억, 나머지는 내 돈"),
    ("06-check", "반포124 재심의 뒤 볼 것 3가지"),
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


ARTICLE = '''<article data-tags="디에이치반포124,반포124,분양가심의,반포주공1단지,래미안원베일리,반포청약,분양가상한제,로또청약,서초구청약,현대건설">
  <h2>디에이치 반포124 분양가, 내일 재심의</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 디에이치 반포124 분양가 내일 재심의"></span>

  <p><strong>3줄 요약</strong><br>디에이치 반포124 분양가가 12월 4일 오후 2시 서초구 분양가심의위원회에서 다시 심의됩니다.<br>11월 18일 첫 심의에서 결론이 나지 않아 11월 27일 예정이던 모집공고와 12월 7·8일 청약 계획이 모두 밀렸습니다.<br>조합은 3.3㎡당 1억원 이상을 요구했고 시장은 8,000만원 이상을 봅니다. 84㎡로 치면 27억원대와 34억원의 차이입니다.</p>

  <p>디에이치 반포124 분양가가 내일 다시 심의대에 오릅니다. 반포주공1단지 1·2·4주구를 재건축한 5,007가구 단지이고, 일반분양만 1,800가구가 넘습니다. 서초구 분양가심의위원회는 11월 18일 일반분양가를 심의했지만 최종 결정을 내리지 않고 12월 4일 오후 2시에 재심의하기로 했습니다. <span class="mark">분양가상한제 단지가 재심의로 넘어가는 일은 흔치 않다는 평가가 나옵니다.</span> 2주 전 글에서는 공고가 11월 27일로 예정돼 있다고 썼는데, 그 일정이 이 보류로 멈춘 상태입니다.</p>

  <h3>디에이치 반포124 분양가, 어느 값이든 원베일리 절반 아래</h3>
  <div class="chart" data-img="카드뉴스 2번 · 디에이치 반포124 84㎡, 어느 값이든 원베일리 절반 아래">
    <h3>전용 84㎡ 가격 비교 (억원)</h3>
    <div class="bar"><label>원베일리 2025.6</label>
      <div class="rail"><div class="fill gray" style="width:100%">72</div></div></div>
    <div class="bar"><label>원베일리 2025.3</label>
      <div class="rail"><div class="fill gray" style="width:97.2%">70</div></div></div>
    <div class="bar"><label>반포124 1억 가정</label>
      <div class="rail"><div class="fill" style="width:47.2%">34</div></div></div>
    <div class="bar"><label>반포124 9,000만 가정</label>
      <div class="rail"><div class="fill" style="width:42.5%">30.6</div></div></div>
    <div class="bar"><label>반포124 8,000만 가정</label>
      <div class="rail"><div class="fill" style="width:37.8%">27.2</div></div></div>
    <p class="cap">원베일리는 2025년 3월 70억원(12층) 거래와 2025년 6월 72억원 거래 보도 기준입니다. 반포124는 3.3㎡당 단가에 84㎡ 공급면적 34평을 곱한 가정치입니다. 막대 길이는 최댓값 72억원을 기준으로 맞췄습니다.</p>
  </div>
  <p>심의 결과가 어느 쪽으로 나와도 옆 단지의 절반이 안 됩니다. 조합 요구대로 3.3㎡당 1억원이면 84㎡가 34억원, 시장 전망 하단인 8,000만원이면 27억2,000만원입니다. 업계에서 많이 거론되는 9,000만원대 초반이면 30억원 안팎입니다. 길 건너 래미안 원베일리 84㎡는 2025년 3월 70억원, 6월 72억원 거래가 보도됐습니다.</p>
  <p>이런 차이가 나는 건 분양가상한제 때문입니다. 서초구는 상한제 적용 지역이라 분양가를 주변 시세가 아니라 땅값(택지비)과 건축비를 더해 정합니다. 그래서 새 아파트가 옆 기존 아파트보다 싸게 나오고, 당첨되면 시세차익이 크다는 뜻에서 '로또 청약'이라고 부릅니다. 이번 재심의도 결국 이 더하기의 한 항목을 두고 벌어지는 일입니다.</p>
  <p>원베일리 비교에는 단서가 붙습니다. 원베일리 가격은 2025년 거래라 지금 시세가 아닙니다. 최근 거래는 국토교통부 실거래가 공개시스템에서 거래월을 보고 맞춰 봐야 합니다. 그리고 반포124 입주는 2027년 하반기로 보도됐기 때문에, 입주 때 시세가 얼마일지는 관측일 뿐 정해진 이익이 아닙니다.</p>

  <h3>디에이치 반포124 재심의, 왜 미뤄졌나</h3>
  <div class="chart" data-img="카드뉴스 3번 · 디에이치 반포124, 보류에서 재심의까지">
    <h3>디에이치 반포124 분양가 심의 흐름</h3>
    <h4>첫 심의</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">11/18</span>
      <span class="desc">결론 없이 보류. 추가 검토 결정.</span></div>
    <h4>재심의</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">12/4</span>
      <span class="desc">오후 2시, 서초구 분양가심의위원회.</span></div>
    <h4>모집공고</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">미정</span>
      <span class="desc">당초 11/27. 재심의 뒤 다시 잡힌다.</span></div>
    <p class="cap">MTN(2026년 11월 18일)·매일경제 보도 기준입니다. 공고와 특별공급, 1순위 날짜는 아직 발표되지 않았습니다.</p>
  </div>
  <p>보류 이유로는 두 가지가 전해집니다. 하나는 5,007가구 초대형 단지라 사회적 관심이 높아 신중하게 봐야 한다는 점이고, 다른 하나는 건축비 가산비용을 더 검토해야 한다는 점입니다. 서초구는 가산비용을 다시 보기 위해 조합에 소명자료를 요청한 것으로 알려졌습니다. 내일은 이 자료를 어떻게 받아들이느냐가 관건입니다.</p>
  <p>가산비용은 기본형 건축비 위에 얹는 돈입니다. 고급 마감재나 커뮤니티 시설, 지하 깊은 주차장처럼 단지마다 다른 비용을 따로 인정받는 항목이라, 여기서 얼마를 인정받느냐에 따라 3.3㎡당 단가가 수백만원씩 움직입니다. 조합은 공사비가 오른 만큼 높게 인정해 달라는 입장이고, 구청은 상한제 취지에 맞게 따져 보겠다는 입장입니다.</p>
  <p>청약 일정도 같이 멈췄습니다. 10월에 보도된 계획은 11월 27일 공고, 12월 7일 특별공급, 12월 8일 1순위, 12월 16일 특별공급 당첨 발표였습니다. 지금은 새 날짜가 하나도 정해지지 않았습니다. 내일 분양가가 확정되면 그 뒤로 공고 날짜가 잡히고, 다시 보류되면 해를 넘길 수도 있습니다.</p>
  <p>지난 계획을 기준으로 보면 공고부터 1순위 접수까지 열하루였습니다. 내일 분양가가 확정되고 비슷한 간격으로 일정이 잡힌다면, 공고를 보고 나서 자금과 자격을 따져 볼 시간은 열흘 남짓입니다. 그래서 공고가 뜨기 전인 지금이 서류와 통장을 챙겨 둘 시간입니다.</p>
  <p>그동안 할 수 있는 일은 자격 점검입니다. 서초구는 투기과열지구라 1순위 조건이 까다롭습니다. 청약통장 가입 2년이 지나야 하고, 세대주여야 하며, 5년 안에 다른 집에 당첨된 적이 없어야 합니다. 예치금도 면적별로 달라 서울 84㎡ 이하는 300만원, 그보다 크면 더 필요합니다. 서울 거주 기간 요건은 공고문에 나오니 최근 이사한 분은 전입일부터 확인해 두는 게 좋습니다.</p>

  <h3>3.3㎡당 1,000만원 차이, 내 분양가로는 얼마</h3>
  <div class="chart" data-img="카드뉴스 4번 · 1,000만원 차이가 84㎡에선 3억4,000만원">
    <h3>평형별 분양가 가정 (억원)</h3>
    <h4>84㎡</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">27.2~34</span>
      <span class="desc">8,000만~1억 가정. 1,000만원마다 3.4억.</span></div>
    <h4>59㎡</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">20~25</span>
      <span class="desc">같은 가정. 1,000만원마다 2.5억.</span></div>
    <p class="cap">84㎡는 공급면적 34평, 59㎡는 25평으로 가정해 계산했습니다. 실제 공급면적과 타입별 분양가는 모집공고로 나옵니다.</p>
  </div>
  <p>3.3㎡당 단가가 1,000만원 움직이면 84㎡ 분양가는 3억4,000만원이 움직입니다. 8,000만원과 1억원 사이를 다 놓고 보면 6억8,000만원 차이입니다. 59㎡는 25평 기준으로 1,000만원마다 2억5,000만원이라, 8,000만원이면 20억원, 1억원이면 25억원입니다. 그래서 내일 심의 결과는 단지 전체가 아니라 평형별로 따로 계산해 봐야 합니다.</p>
  <p>물량은 84㎡에 몰려 있습니다. 보도된 일반분양 구성으로는 84㎡가 1,358가구로 넷 중 세 집이고, 59㎡ 281가구, 99㎡ 82가구, 114㎡와 130㎡가 각 44가구입니다. 합계는 매체에 따라 1,801가구와 1,832가구로 다르게 나오고, 최종 숫자는 공고문에 나옵니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 조합 요구가 1억원이라는 건 신청한 값이지 결정된 값이 아닙니다. 상한제 단지는 심의위원회가 정한 상한 안에서만 분양가를 정할 수 있어서, 요구가와 최종가가 다른 경우가 많습니다. 내일 나오는 숫자가 곧 분양가 상한이 됩니다.</p>
  <p>누가 가장 크게 영향을 받는지도 평형으로 갈립니다. 84㎡는 물량이 가장 많아 가점이 조금 낮아도 노려볼 여지가 있지만, 단가가 1,000만원 오를 때마다 준비할 현금이 3억원 넘게 늘어납니다. 59㎡는 물량이 적고 가격이 상대적으로 낮아 신청이 몰릴 가능성이 큽니다. 99㎡ 이상은 물량이 적고 가격이 높아 자금 여력이 있는 소수가 겨루는 구조입니다.</p>

  <h3>디에이치 반포124, 자기 돈은 얼마 필요하나</h3>
  <div class="chart" data-img="카드뉴스 5번 · 대출은 2억, 나머지는 내 돈">
    <h3>84㎡ 자기 돈 계산 (억원)</h3>
    <div class="bar"><label>1억 가정</label>
      <div class="rail"><div class="fill" style="width:100%">32</div></div></div>
    <div class="bar"><label>9,000만 가정</label>
      <div class="rail"><div class="fill" style="width:89.4%">28.6</div></div></div>
    <div class="bar"><label>8,000만 가정</label>
      <div class="rail"><div class="fill" style="width:78.8%">25.2</div></div></div>
    <p class="cap">분양가에서 잔금 주택담보대출 2억원(분양가 25억원 초과 시 한도, 보도)을 뺀 값입니다. 막대 길이는 최댓값 32억원을 기준으로 맞췄습니다. 개인 한도는 은행에서 다릅니다.</p>
  </div>
  <p>84㎡는 어느 값으로 정해져도 25억원을 넘습니다. 2025년 10·15 대책 이후 수도권 규제지역에서는 집값이 25억원을 넘으면 주택담보대출 한도가 2억원이라고 보도됐습니다. 그래서 1억원이면 32억원, 9,000만원이면 28억6,000만원, 8,000만원이어도 25억2,000만원이 내 돈이어야 합니다.</p>
  <p>59㎡는 사정이 다릅니다. 8,000만원이나 9,000만원이면 20억원에서 22억5,000만원으로 25억원 아래라, 보도된 기준으로 15억원 초과 25억원 이하 구간의 한도 4억원이 적용됩니다. 1억원이면 딱 25억원이라 경계에 걸립니다. 같은 단지에서도 평형에 따라 필요한 현금이 2억원씩 갈리는 셈입니다.</p>
  <p>그래서 이 단지는 당첨 가능성보다 자금 계획이 먼저입니다. 계약금 비율과 중도금 대출 알선 여부는 공고에 나오는데 아직 공개되지 않았습니다. 당첨된 뒤 돈을 못 맞춰 계약을 포기하면 재당첨 제한 같은 불이익이 따를 수 있으니, 내일 숫자가 나오면 내 평형부터 다시 계산해 보는 게 좋습니다.</p>

  <h3>반포124 재심의 뒤 볼 것 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 반포124 재심의 뒤 볼 것 3가지 (체크리스트)">
    <img class="card-art" data-file="dbr-06-check.png" src="../images/cards/report/dbr-06-check.png" alt="체크포인트 카드 · 1. 12월 4일 확정 단가, 2. 새 공고 날짜, 3. 내 평형 자기 돈" loading="lazy" width="1080" height="1080">
    <figcaption>디에이치 반포124 재심의 뒤, 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>12월 4일 확정 단가</strong>. 3.3㎡당 얼마로 정해졌는지, 또 보류인지부터 봅니다.</li>
    <li><strong>새 공고 날짜</strong>. 공고부터 1순위까지 열흘 남짓이라 통장 순위와 무주택 여부를 미리 챙겨 둡니다.</li>
    <li><strong>내 평형 자기 돈</strong>. 84㎡는 어느 값이든 25억원을 넘어 대출이 2억원입니다. 내 한도는 은행에서 확인하십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>디에이치 반포124</strong> 분양가는 12월 4일 오후 2시 서초구 분양가심의위원회 재심의에서 정해집니다. 조합은 3.3㎡당 1억원 이상, 시장은 8,000만원 이상을 봤고, 84㎡로 치면 27억2,000만원에서 34억원 사이입니다. <span class="mark">어느 값이든 원베일리 84㎡ 거래가의 절반이 안 되지만, 분양가도 청약 날짜도 아직 확정 전입니다.</span> 84㎡는 대출이 2억원이라 자기 돈이 25억원을 넘습니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 분양가는 보도된 요구가·전망치에 따른 가정 계산이고 확정 분양가는 분양가심의 결과와 입주자 모집공고로 확인하십시오. 원베일리 가격은 2025년 거래 보도 기준이며 현재 시세가 아닙니다. 청약 일정은 미정이고, 대출 한도는 개인별로 은행에서 확인해야 합니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: MTN 디에이치 반포124 분양가 심의 보류(2026-11-18) · 매일경제 반포124 재심의 보도(2026-11) · 비즈워치 반포124 12월 분양 예정(2026-11-12) · 이코노미스트 반포124 일반분양 1,801가구(2026-11-12) · 아이뉴스24 반포124 분양 계획(2026-11) · 헤럴드경제 원베일리 국평 72억(2025) · 국토교통부 실거래가 공개시스템<br>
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
for v, h in ((1, 43), (0.9, 38.7), (0.8, 34.4)):
    assert round(v / 2 * 86, 1) == h
for v, w in ((70, 97.2), (34, 47.2), (30.6, 42.5), (27.2, 37.8)):
    assert round(v / 72 * 100, 1) == w
for v, w in ((28.6, 89.4), (25.2, 78.8)):
    assert round(v / 32 * 100, 1) == w
assert round(34 - 2, 1) == 32 and round(30.6 - 2, 1) == 28.6 and round(27.2 - 2, 1) == 25.2
assert round(8000 * 34 / 10000, 1) == 27.2 and round(34 - 27.2, 1) == 6.8
KW = "디에이치 반포124"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 2)[2].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith("디에이치반포124")
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
