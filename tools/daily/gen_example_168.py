# -*- coding: utf-8 -*-
"""리포트 #168 (2026-12-23 수) 청년 버팀목 전세대출 39세 확대. #167을 복제해 교체한다.

메인 검색어: 청년 버팀목 전세대출
요일 종류: 수요일 대출·제도 Q&A형.
핫이슈 훑기: 새 핫이슈 없음(잠실 래미안아이파크 줍줍은 #139, 반포124 공고 연기는 #166 에서 씀).
정책 공지: 12/22 국무회의 2027 경제정책방향 '3대 민생 프로젝트'(정부 발표, 뉴스1·헤럴드경제·한국경제·파이낸셜뉴스) → 오늘 씀.

수치와 검산
  사건일과 오늘의 간격: 발표 12/22 → 1일.
  청년 버팀목 전세자금대출·청년 보증부 월세대출 연령 상한 만 34세 → 만 39세 (+5세)
  버팀목 전세 대상 보증금 상한 수도권 3억 → 4억, 지방 2억 → 3억 (각 +1억, 상승률 33.3% · 50%)
    · 한 보도는 '청년 버팀목은 지역 관계없이 4억 이하'로 적었다 → 지방 적용은 확인 필요로 둔다
  대출 한도: 현행 수준 유지(액수는 발표에 없음). 시행일: 미공개.
  금리: 연 2%대 초반~3%대 초반(한국경제 보도, 기사 시점)
  1/1 시행(8월 금융 종합대책): 1주택자 전세대출 보증비율 수도권·규제지역 80% → 70%, 그 외 90% → 80%
    비거주 1주택자(수도권·규제지역 아파트 세 놓은 경우) 전세대출 보증 신규·연장 원칙 금지
  공실 공공임대(3개월 이상 빈집) 전국 5만7,000가구 · 수도권 2만1,000가구 → 소득·자산 기준 한시 미적용
  대시보드 세로 (4억 → 86): 3억 → 64.5 · 2억 → 43
  카드4 가로 (90 → 100): 80 → 88.9 · 70 → 77.8
  예시: 보증금 4억 전셋집, 대출 2억 가정 시 보증 몫 80%면 1억6,000만 · 70%면 1억4,000만 (보증 몫 계산 예시일 뿐 한도 아님)

단정하지 않은 것
  · 시행일 · 대출 한도 액수 · 소득·자산 기준 변경 여부 · 지방 4억 적용 여부 · 현재 적용 금리
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-22-hanan12-gs.html"
SLUG, PRE = "2026-12-23-youth-beotimmok-39", "yb39"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 168, "2026-12-23"
PREV_SLUG = "hanan12-gs"
BANNED = ["하안주공", "GS건설"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "청년 버팀목 전세대출 39세까지, 수도권 전셋집 4억"
DESC = ("정부가 12월 22일 청년 버팀목 전세대출과 청년 보증부 월세대출의 연령 상한을 만 34세에서 39세로 올리기로 했습니다. 버팀목 대상 전셋집 보증금은 수도권 3억에서 4억원으로 높아집니다. "
        "대출 한도는 그대로이고 시행일은 아직 나오지 않았습니다. 1월 1일부터 바뀌는 전세대출 보증비율도 함께 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="만 34세에서 39세로, 수도권 보증금 3억에서 4억으로. 한도는 그대로, 시행일은 미정. 1월 1일 보증비율 80%에서 70%로.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">청년 버팀목 전세대출,<br>39세까지 넓어진다</h1>
  <p class="sub">정부가 <strong>12월 22일</strong> <strong>청년 버팀목 전세대출</strong>의 나이 기준을 만 34세에서 39세로 올리기로 했습니다. 수도권 대상 전셋집 보증금도 3억에서 4억원으로 높아집니다. <span class="mark">다만 대출 한도는 그대로이고, 언제부터 신청할 수 있는지는 아직 나오지 않았습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/22 발표</div><div class="kw">만 39세</div>
      <p>청년 버팀목 <strong>나이 상한</strong>, 지금 34세.</p></div>
    <div class="kcard"><div class="hot">수도권 보증금</div><div class="kw">4억</div>
      <p>대상 전셋집 기준, 지금 <strong>3억</strong>.</p></div>
    <div class="kcard"><div class="hot">대출 한도</div><div class="kw">그대로</div>
      <p>가계대출 한도는 <strong>현행 유지</strong>.</p></div>
    <div class="kcard"><div class="hot">1월 1일</div><div class="kw">70%</div>
      <p>1주택자 전세대출 <strong>보증비율</strong>, 지금 80%.</p></div>
  </div>

  <div class="colchart">
    <h3>버팀목 전세대출 대상 보증금 상한 (원)</h3>
    <span class="badge">수도권·지방 모두 1억씩 오른다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:64.5%">3억</div><div class="barv" style="--h:64.5%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">4억</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:43%">2억</div><div class="barv" style="--h:43%"></div></div>
      <div class="col"><div class="v gtx" style="--h:64.5%">3억</div><div class="barv" style="--h:64.5%"></div></div>
    </div>
    <div class="collbl"><span>수도권 지금</span><span>수도권 바뀐 뒤</span><span>지방 지금</span><span>지방 바뀐 뒤</span></div>
    <p class="cap">2027년 경제정책방향(2026년 12월 22일 국무회의) 보도 기준입니다. 시행일은 아직 발표되지 않았습니다. 막대 길이는 최댓값 4억원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 청년 버팀목 전세대출 39세까지"),
    ("02-age", "청년 버팀목, 몇 살까지 되나"),
    ("03-deposit", "대상 전셋집 보증금, 1억씩 오른다"),
    ("04-guarantee", "1월 1일부터 보증비율 10%p 낮아진다"),
    ("05-when", "언제부터 신청하나"),
    ("06-check", "청년 버팀목 신청 전 볼 3가지"),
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

ARTICLE = '''<article data-tags="청년 버팀목 전세대출,버팀목 전세대출,청년 전세대출,청년 월세대출,전세대출 39세,2027 경제정책방향,전세대출 보증비율,주택도시기금,청년 주거지원,공공임대">
  <h2>청년 버팀목 전세대출 39세까지, 수도권 전셋집 4억</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 청년 버팀목 전세대출 39세까지"></span>

  <p><strong>3줄 요약</strong><br>청년 버팀목 전세대출과 청년 보증부 월세대출을 받을 수 있는 나이가 만 34세에서 39세로 올라갑니다.<br>버팀목 대상 전셋집 보증금 기준은 수도권 3억에서 4억원, 지방 2억에서 3억원으로 높아집니다.<br>대출 한도는 그대로이고 시행일은 아직 나오지 않았으며, 1월 1일부터는 1주택자 전세대출 보증비율이 따로 낮아집니다.</p>

  <p>청년 버팀목 전세대출의 문이 넓어집니다. 정부는 12월 22일 국무회의에서 2027년 경제정책방향과 함께 '3대 민생 프로젝트'를 확정했고, 그 안의 주거 대책에 청년 버팀목 전세자금대출과 청년 보증부 월세대출의 나이 상한을 만 34세에서 39세로 올리는 내용이 들어갔습니다. <span class="mark">35세부터 39세까지, 지금은 일반 버팀목이나 시중은행 대출로 가야 했던 사람들이 청년 상품 대상에 새로 들어오는 셈입니다.</span> 검색창에 자주 오르는 질문 다섯 개로 나눠 정리했습니다.</p>

  <h3>청년 버팀목 전세대출, 몇 살까지 되나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 청년 버팀목, 몇 살까지 되나">
    <h3>청년 버팀목 나이 상한 (12월 22일 발표)</h3>
    <h4>지금</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">만 34세</span>
      <span class="desc">35세가 되면 청년 상품에서 빠진다.</span></div>
    <h4>바뀐 뒤</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">만 39세</span>
      <span class="desc">청년 버팀목 전세, 청년 보증부 월세 모두.</span></div>
    <h4>늘어나는 나이</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">5살</span>
      <span class="desc">35~39세가 새로 들어온다.</span></div>
    <p class="cap">2027년 경제정책방향(2026년 12월 22일) 뉴스1·헤럴드경제·한국경제 보도 기준입니다. 시행일은 미정입니다.</p>
  </div>
  <p>답부터 말하면 만 39세까지입니다. 지금은 만 34세가 상한이라, 생일이 지나 35세가 되면 청년 버팀목 대상에서 빠졌습니다. 이번 발표로 그 선이 다섯 살 뒤로 밀립니다. 전세 상품인 청년 버팀목 전세자금대출과 월세 상품인 청년 보증부 월세대출이 같이 바뀝니다.</p>
  <p>왜 39세일까요. 결혼과 첫 집 마련이 늦어지면서 30대 후반에도 혼자 전세나 월세를 사는 사람이 늘었습니다. 정부 대책 가운데 청년 나이를 39세까지 넓힌 사례는 이번이 처음이 아닙니다. 8월 대책 때도 청년 대상 전세대출 보증의 나이를 39세 이하로 올리는 방안이 나왔습니다. 이번에는 주택도시기금 정책대출 쪽에도 같은 기준을 맞춘 것으로 볼 수 있습니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 나이 기준만 바뀌었지 소득과 자산 기준이 바뀐다는 내용은 이번 발표에서 확인되지 않았습니다. 37세라도 소득이나 순자산이 기준을 넘으면 대상이 아닙니다. 현재 소득·자산 기준은 주택도시기금 누리집(기금e든든)과 취급 은행에서 확인하는 것이 정확합니다.</p>

  <h3>버팀목 전셋집 보증금 기준, 얼마까지 올라가나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 대상 전셋집 보증금, 1억씩 오른다">
    <h3>버팀목 대상 전셋집 보증금 상한</h3>
    <div class="bar"><label>수도권 바뀐 뒤</label>
      <div class="rail"><div class="fill" style="width:100%">4억</div></div></div>
    <div class="bar"><label>수도권 지금</label>
      <div class="rail"><div class="fill gray" style="width:75%">3억</div></div></div>
    <div class="bar"><label>지방 바뀐 뒤</label>
      <div class="rail"><div class="fill" style="width:75%">3억</div></div></div>
    <div class="bar"><label>지방 지금</label>
      <div class="rail"><div class="fill gray" style="width:50%">2억</div></div></div>
    <p class="cap">2027년 경제정책방향 보도 기준입니다. 한 보도는 청년 버팀목은 지역과 관계없이 4억원 이하로 적어, 지방 적용 기준은 시행 공고로 확인이 필요합니다. 막대 길이는 최댓값 4억원을 기준으로 맞췄습니다.</p>
  </div>
  <p>수도권은 3억에서 4억원, 지방은 2억에서 3억원으로 1억원씩 오릅니다. 오르는 비율로 보면 수도권은 33.3%, 지방은 50%입니다. 이 숫자는 빌릴 수 있는 돈이 아니라 대출을 받을 수 있는 집의 보증금 기준입니다. 보증금 3억5,000만원짜리 수도권 전셋집은 지금은 버팀목 대상이 아니지만, 바뀐 뒤에는 대상이 됩니다.</p>
  <p>이 기준이 중요한 이유는 서울 전셋값 때문입니다. 최근 서울은 전세 매물이 줄고 신축 전셋값이 크게 올라, 3억원 안쪽 전셋집은 아파트에서 거의 찾기 어렵고 빌라·오피스텔도 위치가 좋은 곳은 3억원을 넘는 경우가 많습니다. 기준을 4억원으로 올리면 고를 수 있는 집의 폭이 넓어집니다. 다만 빌릴 수 있는 돈의 상한이 그대로라, 보증금이 4억원인 집이라면 나머지는 자기 돈이나 다른 대출로 채워야 합니다.</p>
  <p>지방 기준은 보도마다 조금 다릅니다. 대부분의 기사는 지방 3억원으로 적었고, 한 기사는 청년 버팀목만은 지역과 관계없이 4억원 이하까지 지원한다고 적었습니다. 이 차이는 실제 시행 공고에서 정리될 부분이라, 지방에서 3억원이 넘는 집을 보고 있다면 공고가 나온 뒤 다시 확인하는 것이 안전합니다.</p>

  <h3>1월 1일부터 전세대출이 줄어든다던데요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 1월 1일부터 보증비율 10%p 낮아진다">
    <h3>1주택자 전세대출 보증비율 (1월 1일 시행)</h3>
    <div class="bar"><label>그 외 지역 지금</label>
      <div class="rail"><div class="fill gray" style="width:100%">90%</div></div></div>
    <div class="bar"><label>그 외 지역 1월</label>
      <div class="rail"><div class="fill" style="width:88.9%">80%</div></div></div>
    <div class="bar"><label>수도권 지금</label>
      <div class="rail"><div class="fill gray" style="width:88.9%">80%</div></div></div>
    <div class="bar"><label>수도권 1월</label>
      <div class="rail"><div class="fill" style="width:77.8%">70%</div></div></div>
    <p class="cap">8월 '부동산 시장 안정을 위한 금융 종합대책'에 따른 1월 1일 시행분입니다(파이낸셜뉴스 12월 21일 보도). 수도권은 규제지역 포함입니다. 막대 길이는 최댓값 90%를 기준으로 맞췄습니다.</p>
  </div>
  <p>이건 청년 버팀목과는 다른 이야기입니다. 1월 1일부터 집을 한 채 가진 사람이 전세대출을 받을 때 보증기관이 보증해 주는 비율이 10%포인트 낮아집니다. 수도권과 규제지역은 80%에서 70%로, 그 밖의 지역은 90%에서 80%로 내려갑니다. 보증비율이 낮아지면 은행이 떠안는 몫이 커져, 은행이 대출을 더 깐깐하게 내줄 가능성이 있습니다.</p>
  <p>예를 들어 2억원을 빌리는 경우 보증 몫은 80%일 때 1억6,000만원, 70%일 때 1억4,000만원입니다. 보증 몫이 2,000만원 줄어드는 셈인데, 이것이 곧 대출 한도가 2,000만원 줄어든다는 뜻은 아닙니다. 실제 한도와 금리는 은행 심사에 따라 달라집니다.</p>
  <p>수도권과 규제지역 아파트를 세 놓고 다른 곳에 전세로 사는 비거주 1주택자는 더 크게 바뀝니다. 1월 1일부터 이런 경우 전세대출 보증의 신규 취급과 만기 연장이 원칙적으로 막힙니다. 무주택 청년이 받는 버팀목과는 대상이 다르지만, 같은 시기에 나오는 소식이라 함께 알아 두면 헷갈리지 않습니다.</p>

  <h3>청년 버팀목 전세대출, 언제부터 신청하나요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 언제부터 신청하나">
    <h3>청년 버팀목·전세대출 일정</h3>
    <h4>12월 22일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">발표</span>
      <span class="desc">2027년 경제정책방향 국무회의 확정.</span></div>
    <h4>1월 1일</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">시행</span>
      <span class="desc">1주택자 보증비율 인하, 버팀목과 별개.</span></div>
    <h4>39세 확대</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">미정</span>
      <span class="desc">시행일 아직 발표 안 됨.</span></div>
    <p class="cap">12월 22일 발표 보도 기준입니다. 청년 버팀목 나이·보증금 기준 변경의 시행일은 아직 공개되지 않았습니다.</p>
  </div>
  <p>아직은 신청할 수 없습니다. 12월 22일은 방향을 확정한 날이고, 청년 버팀목 나이 확대와 보증금 기준 상향이 언제부터 적용되는지는 발표되지 않았습니다. 정책대출은 보통 주택도시기금 운용 기준을 고친 뒤 취급 은행 창구에 반영되므로, 발표와 실제 신청 사이에 시간이 걸립니다.</p>
  <p>지금 35세에서 39세이고 전세 계약을 앞두고 있다면 날짜가 중요합니다. 계약을 먼저 하고 대출을 나중에 받는 구조라, 계약 시점에 제도가 시행되지 않았으면 지금 기준으로 심사를 받게 됩니다. 잔금일이 내년 봄 이후라면 시행 공고를 기다려 볼 여지가 있고, 잔금이 당장 1~2월이라면 지금 기준으로 받을 수 있는 대출부터 알아보는 것이 현실적입니다.</p>
  <p>금리는 이번 발표에서 따로 바뀌지 않았습니다. 청년 버팀목 금리는 보도 기준 연 2%대 초반에서 3%대 초반으로, 시중은행 전세대출보다 1~2%포인트 낮은 편입니다. 2억원을 빌린다면 금리 1%포인트 차이가 1년 이자로 200만원, 한 달로 따지면 약 16만7,000원입니다. 39세 확대가 35세 이상에게 의미가 큰 이유가 이 금리 차이입니다.</p>

  <h3>집 없는 청년이 같이 볼 공공임대도 바뀌었나요?</h3>
  <p>바뀌었습니다. 같은 날 발표에는 3개월 넘게 비어 있는 공공임대주택에 소득·자산 기준을 한시적으로 적용하지 않는 내용도 들어갔습니다. 대상은 전국 5만7,000가구, 이 가운데 수도권이 2만1,000가구입니다. 소득 기준 때문에 공공임대를 포기했던 맞벌이나 30대 직장인도 빈집에는 신청할 길이 열리는 셈입니다.</p>
  <p>공공임대 공급 계획도 함께 나왔습니다. 정부는 내년 공적주택 22만가구를 공급하고, 중산층에게도 최대 20년까지 살 수 있는 임대주택을 내놓겠다고 밝혔습니다. 내년 주거 안정에 쓰는 돈은 35조원 규모로 보도됐습니다. 청년 버팀목으로 전셋집을 구할지, 공공임대를 기다릴지 고민하는 사람에게는 선택지가 두 갈래로 늘어나는 셈입니다. 공공임대는 당첨까지 시간이 걸리고, 버팀목은 시행일이 아직 정해지지 않았다는 점이 둘 다 변수입니다.</p>
  <p>다만 빈집이 된 데는 이유가 있는 경우가 많습니다. 역에서 멀거나 면적이 좁거나 오래된 단지일 수 있으니, 공고가 나오면 위치와 면적, 임대료를 먼저 보고 버팀목으로 얻을 수 있는 전셋집과 견줘 보는 것이 좋습니다. 어느 단지가 대상인지와 접수 일정은 LH와 SH 공고로 나옵니다.</p>

  <h3>청년 버팀목 신청 전 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 청년 버팀목 신청 전 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="yb39-06-check.png" src="../images/cards/report/yb39-06-check.png" alt="체크포인트 카드 · 1. 시행일, 2. 소득·자산 기준, 3. 보증금과 한도" loading="lazy" width="1080" height="1080">
    <figcaption>청년 버팀목 전세대출 39세 확대, 신청 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>시행일</strong>. 12월 22일은 발표일입니다. 39세 확대가 언제부터 적용되는지는 시행 공고로 나옵니다.</li>
    <li><strong>소득·자산 기준</strong>. 나이만 넓어졌습니다. 소득과 순자산 기준은 기금e든든과 취급 은행에서 확인합니다.</li>
    <li><strong>보증금과 한도</strong>. 4억원은 집의 보증금 기준이지 빌리는 돈이 아닙니다. 한도는 지금 수준 그대로입니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>청년 버팀목 전세대출</strong>을 받을 수 있는 나이가 만 34세에서 39세로 올라가고, 대상 전셋집 보증금은 수도권 4억원, 지방 3억원으로 높아집니다. <span class="mark">35세에서 39세 사이 무주택자라면 시중은행 대출보다 금리가 낮은 정책대출을 다시 쓸 수 있게 되는 변화입니다.</span> 다만 대출 한도는 그대로이고 시행일은 아직 나오지 않았습니다. 1월 1일부터는 1주택자 전세대출 보증비율이 따로 낮아지니, 내 상황이 어느 쪽에 해당하는지부터 나눠 보는 것이 순서입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 대출 권유가 아닙니다. 나이·보증금 기준은 2026년 12월 22일 발표 보도 기준이며 시행 공고에서 바뀔 수 있습니다. 소득·자산 기준과 실제 한도·금리는 주택도시기금과 취급 은행 심사로 정해집니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 정부 2027년 경제정책방향·3대 민생 프로젝트(2026-12-22 국무회의) · 뉴스1·헤럴드경제·한국경제 청년 버팀목 39세 확대(2026-12-22) · 파이낸셜뉴스 내년 주거안정 35조·공적주택 22만가구(2026-12-21~22) · 파이낸셜뉴스 1월 전세대출 보증비율 인하(2026-12-21)<br>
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
for v, h in ((3, 64.5), (2, 43.0)):
    assert round(v / 4 * 86, 1) == h
assert round(80 / 90 * 100, 1) == 88.9 and round(70 / 90 * 100, 1) == 77.8
assert round(1 / 3 * 100, 1) == 33.3 and 2e8 * 0.8 == 1.6e8 and 2e8 * 0.7 == 1.4e8
assert round(2e8 * 0.01 / 12) == 166667
KW = "청년 버팀목 전세대출"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 1)[1].split("</p>", 1)[0])[:40]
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
