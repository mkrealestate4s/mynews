# -*- coding: utf-8 -*-
"""리포트 #145 (2026-12-01 화 저녁, 추가 발행 x1 · 공장 블로그 요청 #7) 2026 종부세 고지, 작년 대비 상승률. #144를 복제해 교체한다.

메인 검색어: 2026 종부세
대표 키워드: 종합부동산세 2025년 대비 상승률 (대상자 증가·세액 증가·2027년 전망·분납)
틀: Q&A형 (대표 메모의 질문 네 개를 소제목으로). 아침 #144 는 화요일 재건축 해설형 그대로 발행됨.
중복 확인: #137(11/25) 은 비거주 1주택 공제 국회 심의 전 Q&A. 이번 글은 11/26 고지 현황(새 숫자)과 11/30 재경위 의결(새 사건), 분납이 리드.

수치와 검산
  사건일과 오늘의 간격: 고지 현황 발표 11/26 → 5일. 재경위 의결 11/30 → 1일. 납부 기한 12/15 → D-14.
  재정경제부 '2026년도 종합부동산세 고지'(11/26, 파이낸셜뉴스·이투데이·국세신문·센머니·아이뉴스24 보도)
    전체 81만7천명(+18만8천, 30.0%) · 6조원(+7천억, 13.7%)
    주택분 72만6천명(작년 54만, +18만7천, 34.5%) · 2조3천억(작년 1조7천억, +6천억, 35.3%)
    1세대 1주택 23만1천명(+53.0% → 작년 약 15만1천) · 3,660억(+118.0% → 작년 약 1,679억) · 1인당 158만6천원(+42.4% → 작년 약 111만4천)
    다주택 43만8천명(+10만8천, 32.8%) · 9,670억(+3,631억, 60.1%) · 평균 약 220만원(단순 나눗셈)
    개인 1인당 주택분 199만4천원(작년 160만6천, +38만8천, 24.1%, 2022년 이후 최고)
    토지분 11만3천명 · 3조7천억 (둘 다 +3.4%)
    서울 주택분 45만9,263명(+40.1% → 작년 약 32만8천, +약 13만) · 8,253억 → 1조3,390억(+62.2%)
    과표 25억 초과 9천명(+121.7%) · 3,288억(+96.3%)
    작년 고지 5조3천억 → 결정 4조9천억
    서울 공동주택 공시가격 18.6% 상승(아이뉴스24) · 현실화율 69% 4년째 동결
  재경위 11/30: 실거주 1주택 공제 14억 · 비거주 12억(정부 수정안대로) · 공정시장가액비율 60→70% · 비거주 예외 3→4년. 본회의 남음.
  대시보드 세로 (199.4 → 86): 160.6 → 69.3 · 158.6 → 68.4 · 111.4 → 48.0
  카드2 (72.6 → 100): 54 → 74.4 · 23.1 → 31.8 · 15.1 → 20.8
  카드3 (118 → 100): 62.2 → 52.7 · 60.1 → 50.9 · 35.3 → 29.9 · 13.7 → 11.6
  카드5 과세표준 (실거주, 공시가 그대로 가정): 16억 (16−12)×0.6=2.4 → (16−14)×0.7=1.4 · 30억 18×0.6=10.8 → 16×0.7=11.2
     (11.2 → 100): 10.8 → 96.4 · 2.4 → 21.4 · 1.4 → 12.5 · 갈림길 (P−12)×0.6=(P−14)×0.7 → P=26
  분납(종부세법 제20조): 250만원 초과 · 250~500만은 250만 초과분 · 500만 초과는 절반 이하 · 6개월 안(2027-06-15)

단정하지 않은 것
  · 개정안 적용 시점: 보도가 2027년 과세분·2028년 시행으로 엇갈림 → 본회의 뒤 부칙 확인으로 처리
  · 세율 상향·세액공제 개편: 보도 엇갈려 계산에 넣지 않음
  · 납부유예 세부 요건: 기한(12/12)만 쓰고 요건은 홈택스 확인으로
  · 분납 기준에 농특세 포함 여부: 기사마다 250만·300만이 섞여 고지서 확인으로
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-01-ansan-jugong4-hoban.html"
SLUG, PRE = "2026-12-01-jongbu-2026-rise", "jb26"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 145, "2026-12-01"
PREV_SLUG = "ansan-jugong4-hoban"
BANNED = ["안산", "호반", "주공4"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "2026 종부세, 1주택자 세금 118% 늘었다"
DESC = ("2026 종부세 주택분은 72만6천명에게 2조3천억원이 고지돼 작년보다 인원 34.5%, 세액 35.3% 늘었습니다. "
        "1세대 1주택자 세액은 118% 늘었고, 내년 공제 개편안과 올해 분납 방법까지 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="대상자 18만7천명 증가, 1주택자 1인당 158만6천원. 2027년 실거주 공제 14억·비율 70% 상임위 통과. 250만원 넘으면 12월 15일까지 분납 신청.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">2026 종부세,<br>작년보다 얼마나 늘었나</h1>
  <p class="sub"><strong>2026 종부세</strong> 주택분은 72만6천명에게 <strong>2조3천억원</strong>이 고지됐습니다. 작년보다 인원은 34.5%, 세액은 35.3% 늘었습니다. <span class="mark">1세대 1주택자 세액은 118% 늘었고, 납부와 분납 신청은 12월 15일까지입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 11/26 고지</div><div class="kw">72.6만명</div>
      <p>주택분 고지 인원, 작년보다 <strong>34.5%</strong> 증가.</p></div>
    <div class="kcard"><div class="hot">주택분 세액</div><div class="kw">2.3조</div>
      <p>작년 1조7천억원에서 <strong>35.3%</strong> 증가.</p></div>
    <div class="kcard"><div class="hot">1세대 1주택</div><div class="kw">+118%</div>
      <p>세액 3,660억원, <strong>인원은 53%</strong> 증가.</p></div>
    <div class="kcard"><div class="hot">납부 기한</div><div class="kw">12/15</div>
      <p>250만원 넘으면 <strong>분납 신청</strong>도 이날까지.</p></div>
  </div>

  <div class="colchart">
    <h3>종부세 1인당 평균 주택분 세액 (원)</h3>
    <span class="badge">1주택자 평균 42.4% 증가</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:69.3%">160.6만</div><div class="barv" style="--h:69.3%"></div></div>
      <div class="col"><div class="v" style="--h:86%">199.4만</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:48%">약 111만</div><div class="barv" style="--h:48%"></div></div>
      <div class="col"><div class="v gtx" style="--h:68.4%">158.6만</div><div class="barv" style="--h:68.4%"></div></div>
    </div>
    <div class="collbl"><span>개인 2025</span><span>개인 2026</span><span>1주택 2025</span><span>1주택 2026</span></div>
    <p class="cap">재정경제부 2026년도 종합부동산세 고지 현황(11월 26일) 보도 기준입니다. 1주택 2025년 값은 올해 158만6천원과 증가율 42.4%로 거꾸로 계산한 값입니다. 막대 길이는 최댓값 199만4천원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 2026 종부세, 작년보다 얼마나 늘었나"),
    ("02-people", "2026 종부세 대상, 1년 새 18만7천명 늘었다"),
    ("03-rate", "세금은 1주택자가 가장 많이 늘었다"),
    ("04-seoul", "늘어난 18만7천명 중 13만명이 서울"),
    ("05-2027", "2027년, 실거주 1주택은 공시가 26억이 갈림길"),
    ("06-check", "종부세 고지서 받고 볼 3가지"),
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

ARTICLE = '''<article data-tags="2026 종부세,종부세,종합부동산세,종부세고지서,종부세분납,종부세납부,1주택자종부세,공정시장가액비율,종부세개편,보유세">
  <h2>2026 종부세, 1주택자 세금 118% 늘었다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 2026 종부세, 작년보다 얼마나 늘었나"></span>

  <p><strong>3줄 요약</strong><br>2026 종부세 주택분은 72만6천명에게 2조3천억원이 고지돼, 작년보다 인원은 34.5%, 세액은 35.3% 늘었습니다.<br>1세대 1주택자 세액이 3,660억원으로 118% 늘어 증가 폭이 가장 컸고, 정부는 공시가격 상승을 주된 이유로 꼽았습니다.<br>내년 실거주 1주택 공제 14억원·공정시장가액비율 70% 개정안은 11월 30일 국회 상임위를 통과했고, 올해 세금이 250만원을 넘으면 12월 15일까지 분납을 신청할 수 있습니다.</p>

  <p>2026 종부세 고지서가 나왔습니다. 재정경제부가 11월 26일 발표한 올해 종합부동산세 고지 현황을 보면, 주택분과 토지분을 합쳐 81만7천명에게 6조원이 고지됐습니다. 작년보다 인원은 18만8천명(30.0%), 세액은 7천억원(13.7%) 늘었습니다. <span class="mark">납부 기한은 12월 15일입니다.</span> 대상자, 세액, 내년 전망, 분납까지 자주 받는 질문 다섯 개로 나눠 정리했습니다.</p>

  <h3>2026 종부세, 작년보다 몇 명 늘었나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · 2026 종부세 대상, 1년 새 18만7천명 늘었다">
    <h3>주택분 종부세 고지 인원 (명)</h3>
    <div class="bar"><label>주택분 2026</label>
      <div class="rail"><div class="fill" style="width:100%">72만6천</div></div></div>
    <div class="bar"><label>주택분 2025</label>
      <div class="rail"><div class="fill gray" style="width:74.4%">54만</div></div></div>
    <div class="bar"><label>1주택 2026</label>
      <div class="rail"><div class="fill" style="width:31.8%"></div><span class="railval">23만1천</span></div></div>
    <div class="bar"><label>1주택 2025</label>
      <div class="rail"><div class="fill gray" style="width:20.8%"></div><span class="railval">약 15만1천</span></div></div>
    <p class="cap">재정경제부 2026년도 종합부동산세 고지 현황(11월 26일) 보도 기준입니다. 1주택 2025년 값은 올해 인원과 증가율 53.0%로 계산한 값입니다. 고지 인원은 합산배제 신청 등으로 결정 단계에서 줄 수 있습니다. 막대 길이는 최댓값 72만6천명을 기준으로 맞췄습니다.</p>
  </div>
  <p>주택분만 보면 72만6천명입니다. 작년 54만명에서 18만7천명(34.5%) 늘었습니다. 전체 고지 인원 증가 18만8천명이 거의 다 주택분에서 나왔고, 토지분은 11만3천명으로 4천명(3.4%) 늘어난 데 그쳤습니다. 올해 종부세 증가는 사실상 집에서 생긴 셈입니다.</p>
  <p>유형별로 나누면 1세대 1주택자가 23만1천명으로 53.0% 늘어 증가율이 가장 높았습니다. 다주택자는 43만8천명으로 10만8천명(32.8%) 늘었습니다. 1주택자 숫자로 따지면 작년에는 종부세를 내지 않던 1주택자 약 8만명이 올해 새로 고지서를 받은 셈입니다.</p>
  <p>누가 영향을 받았는지 보면 이렇습니다. 1세대 1주택자는 공시가격이 12억원을 넘으면 종부세 대상이 됩니다. 집을 늘리지 않았어도 공시가격이 12억원 선을 넘으면 처음 고지서를 받습니다. 작년 공시가격 11억원대였던 서울 아파트 한 채가 올해 13억원이 됐다면 이 경우에 들어갑니다.</p>
  <p>헷갈리기 쉬운 점이 하나 있습니다. 고지 인원은 최종 숫자가 아닙니다. 고지서를 받은 뒤 임대주택 합산배제 같은 특례를 신청하면 빠지는 사람이 생겨 결정 단계에서 줄어듭니다. 작년에도 고지세액 5조3천억원이 결정 단계에서 4조9천억원으로 4천억원 줄었습니다.</p>

  <h3>2026 종부세 세금은 얼마나 올랐나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 세금은 1주택자가 가장 많이 늘었다">
    <h3>작년 대비 종부세 고지세액 증가율 (%)</h3>
    <div class="bar"><label>1세대 1주택</label>
      <div class="rail"><div class="fill" style="width:100%">+118.0</div></div></div>
    <div class="bar"><label>서울 주택분</label>
      <div class="rail"><div class="fill gray" style="width:52.7%">+62.2</div></div></div>
    <div class="bar"><label>다주택자</label>
      <div class="rail"><div class="fill gray" style="width:50.9%">+60.1</div></div></div>
    <div class="bar"><label>주택분 전체</label>
      <div class="rail"><div class="fill gray" style="width:29.9%">+35.3</div></div></div>
    <div class="bar"><label>주택+토지</label>
      <div class="rail"><div class="fill gray" style="width:11.6%"></div><span class="railval">+13.7</span></div></div>
    <p class="cap">재정경제부 2026년도 종합부동산세 고지 현황(11월 26일) 보도 기준입니다. 집단 전체 세액을 합쳐 비교한 증가율이라 한 사람의 세금이 이만큼 올랐다는 뜻은 아닙니다. 막대 길이는 최댓값 118.0%를 기준으로 맞췄습니다.</p>
  </div>
  <p>주택분 세액은 2조3천억원으로 작년 1조7천억원보다 6천억원(35.3%) 늘었습니다. 가장 크게 늘어난 건 1세대 1주택자입니다. 3,660억원으로 118.0%, 두 배 넘게 늘었습니다. 다주택자 세액은 9,670억원으로 3,631억원(60.1%) 늘었습니다.</p>
  <p>한 사람 기준으로 보면 1세대 1주택자 평균 고지세액은 158만6천원으로 42.4% 늘었습니다. 종부세를 내는 개인 1인당 평균 주택분 세액은 199만4천원으로 작년 160만6천원보다 38만8천원(24.1%) 늘었고, 2022년 이후 가장 높습니다.</p>
  <p>여기서 많이 헷갈립니다. 118%는 1주택자 전체 세액을 합쳐서 비교한 숫자입니다. 대상자가 53% 늘어난 효과가 섞여 있어서 내 세금이 두 배가 됐다는 뜻은 아닙니다. 한 사람 평균으로는 42.4%이고, 이것도 평균이라 집값과 보유 기간, 나이에 따라 사람마다 다릅니다.</p>
  <p>생활 단위로 바꿔 보면 감이 옵니다. 1주택자 평균 158만6천원을 열두 달로 나누면 한 달에 약 13만2천원입니다. 작년 평균 약 111만원과 비교하면 한 해에 47만원쯤 더 내는 셈입니다. 고지서에는 종부세와 별도로 농어촌특별세가 함께 적혀 나오니, 실제로 내는 돈은 이보다 조금 더 많습니다.</p>

  <h3>종부세는 왜 이렇게 늘었나요?</h3>
  <div class="chart" data-img="카드뉴스 4번 · 늘어난 18만7천명 중 13만명이 서울">
    <h3>서울 주택분 종부세 (2026년 고지)</h3>
    <h4>서울 고지 인원</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">45.9만</span>
      <span class="desc">작년보다 40.1% 늘었다.</span></div>
    <h4>서울 고지 세액</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1.34조</span>
      <span class="desc">8,253억원에서 62.2% 늘었다.</span></div>
    <h4>과세표준 25억 초과</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">9천명</span>
      <span class="desc">121.7% 늘었고 세액은 96.3% 증가.</span></div>
    <p class="cap">재정경제부 2026년도 종합부동산세 고지 현황(11월 26일) 보도 기준입니다. 서울 고지 인원은 45만9,263명입니다.</p>
  </div>
  <p>정부는 공동주택 공시가격 상승을 주된 이유로 꼽았습니다. 올해 서울 공동주택 공시가격은 18.6% 올랐습니다. 공시가격을 시세의 몇 %로 매길지 정하는 현실화율은 69%로 4년째 그대로였으니, 시세가 오른 만큼 공시가격이 따라 올라간 셈입니다. 공제 12억원과 공정시장가액비율 60%는 작년과 같았습니다.</p>
  <p>증가분은 서울에 몰렸습니다. 서울 주택분 고지 인원은 45만9,263명으로 40.1% 늘었고, 세액은 8,253억원에서 1조3,390억원으로 62.2% 늘었습니다. 전국에서 늘어난 18만7천명 가운데 약 13만명이 서울입니다. 올해 주택분 고지서를 받은 사람 100명 중 63명이 서울에 집을 가진 사람입니다.</p>
  <p>비싼 집일수록 더 많이 늘었습니다. 과세표준 25억원 초과 구간은 9천명으로 121.7% 늘었고, 세액은 3,288억원으로 96.3% 늘었습니다. 종부세는 과세표준이 클수록 높은 세율이 붙는 구조라, 공시가격이 같은 비율로 올라도 고가 주택의 세금은 더 가파르게 오릅니다.</p>

  <h3>2027 종부세는 어떻게 바뀌나요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 2027년, 실거주 1주택은 공시가 26억이 갈림길">
    <h3>실거주 1주택 과세표준 예시 (공시가격 그대로 가정)</h3>
    <div class="bar"><label>공시 30억 · 내년</label>
      <div class="rail"><div class="fill" style="width:100%">11억2천만</div></div></div>
    <div class="bar"><label>공시 30억 · 올해</label>
      <div class="rail"><div class="fill gray" style="width:96.4%">10억8천만</div></div></div>
    <div class="bar"><label>공시 16억 · 올해</label>
      <div class="rail"><div class="fill gray" style="width:21.4%"></div><span class="railval">2억4천만</span></div></div>
    <div class="bar"><label>공시 16억 · 내년</label>
      <div class="rail"><div class="fill" style="width:12.5%"></div><span class="railval">1억4천만</span></div></div>
    <p class="cap">과세표준 = (공시가격 − 기본공제) × 공정시장가액비율. 올해는 공제 12억원·비율 60%, 내년은 11월 30일 상임위를 통과한 공제 14억원·비율 70%로 계산했습니다. 본회의 전이고, 세율과 세액공제는 계산에 넣지 않았습니다. 막대 길이는 최댓값 11억2천만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>내년 틀은 국회 상임위까지 왔습니다. 국회 재정경제기획위원회는 11월 30일 전체회의에서 종합부동산세법 개정안을 의결했습니다. 실제로 사는 1세대 1주택자의 기본공제는 12억원에서 14억원으로 오르고, 집을 두고 다른 곳에 사는 비거주 1주택자는 12억원을 유지합니다. 공정시장가액비율은 60%에서 70%로 오르고, 비거주 예외를 인정하는 기간은 최장 3년에서 4년으로 늘었습니다. 본회의 표결이 남아 있습니다.</p>
  <p>실거주 1주택자는 집값에 따라 결과가 갈립니다. 공시가격이 그대로라고 놓고 계산하면 공시가 16억원 집의 과세표준은 올해 2억4천만원에서 내년 1억4천만원으로 줄어듭니다. 반대로 공시가 30억원 집은 10억8천만원에서 11억2천만원으로 늘어납니다. 공제가 2억원 늘어난 효과와 비율이 10%포인트 오른 효과가 맞먹는 지점은 공시가격 26억원 언저리입니다. 그 아래는 줄고, 위는 늘어납니다.</p>
  <p>비거주 1주택자는 공제가 그대로이고 비율만 오르니 늘어납니다. 공시가 16억원이면 과세표준이 2억4천만원에서 2억8천만원이 됩니다. 조정대상지역 다주택자와 3주택 이상은 정부안 기준으로 2028년에 비율이 80%까지 오릅니다.</p>
  <p>가장 큰 변수는 공시가격입니다. 정부는 내년에도 현실화율을 지금 수준으로 두겠다는 방침이지만, 시세가 오르면 공시가격은 따라 오릅니다. 공시가 16억원 집이 내년에 10% 올라 17억6천만원이 되면, 공제가 14억원으로 늘어도 실거주 과세표준은 2억5,200만원으로 올해보다 조금 많아집니다.</p>
  <p>적용 시점은 아직 단정하기 어렵습니다. 2027년 과세분부터라는 보도와 2028년 시행이라는 보도가 엇갈립니다. 2027년분부터라면 첫 고지서는 2027년 6월 1일 보유 기준으로 내년 12월에 나옵니다. 본회의 통과 뒤 부칙을 확인해야 하고, 세율과 세액공제 개편 내용도 그때 함께 봐야 합니다.</p>

  <h3>2026 종부세 분납, 올해도 되나요?</h3>
  <p>됩니다. 종부세가 250만원을 넘으면 나눠 낼 수 있습니다. 다만 저절로 나뉘지 않으니 납부 기한인 12월 15일까지 직접 신청해야 합니다. 홈택스나 손택스, 관할 세무서에서 신청할 수 있습니다.</p>
  <p>나눌 수 있는 금액은 세액에 따라 다릅니다. 250만원 초과 500만원 이하라면 250만원을 넘는 부분을, 500만원을 넘으면 세액의 절반 이하를 나중에 낼 수 있습니다. 나머지는 납부 기한 다음 날부터 6개월 안, 올해분은 2027년 6월 15일까지 내면 됩니다.</p>
  <p>예를 들어 종부세가 400만원이면 12월에 250만원, 내년 6월에 150만원을 냅니다. 800만원이면 12월과 6월에 400만원씩입니다. 1주택자 평균 158만6천원이나 다주택자 평균(9,670억원을 43만8천명으로 나누면 약 220만원)은 250만원 아래라, 분납은 세금이 큰 일부에게 해당합니다.</p>
  <p>기준 금액이 헷갈린다는 질문도 많습니다. 법에 적힌 250만원은 종부세 기준인데, 농어촌특별세를 더해 300만원으로 소개한 기사도 있습니다. 내 고지서의 종부세 칸 금액을 먼저 보고, 애매하면 홈택스 분납 신청 화면에서 확인하는 게 정확합니다. 1세대 1주택 고령자나 장기 보유자 가운데 소득 요건을 갖춘 사람은 납부유예를 신청할 수 있는데, 기한이 12월 12일로 납부 기한보다 빠릅니다.</p>

  <h3>2026 종부세 고지서 받고 볼 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 종부세 고지서 받고 볼 3가지 (체크리스트)">
    <img class="card-art" data-file="jb26-06-check.png" src="../images/cards/report/jb26-06-check.png" alt="체크포인트 카드 · 1. 분납은 250만원 초과, 2. 주택 수와 공시가격, 3. 내년 공제는 본회의 뒤" loading="lazy" width="1080" height="1080">
    <figcaption>2026 종부세 고지서를 받았다면 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>분납은 250만원 초과</strong>. 12월 15일까지 신청해야 하고, 나머지는 2027년 6월 15일까지 냅니다.</li>
    <li><strong>주택 수와 공시가격</strong>. 1세대 1주택 여부와 공시가격이 맞게 들어갔는지, 합산배제 대상은 아닌지 봅니다.</li>
    <li><strong>내년 공제는 본회의 뒤</strong>. 실거주 14억원·비거주 12억원·비율 70%는 상임위 통과 단계입니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>2026 종부세</strong> 주택분은 72만6천명에게 2조3천억원이 고지돼 작년보다 인원 34.5%, 세액 35.3% 늘었습니다. 1세대 1주택자는 인원이 53.0%, 세액이 118.0% 늘었고 1인당 평균은 158만6천원입니다. <span class="mark">늘어난 18만7천명 가운데 약 13만명이 서울이고, 공시가격 상승이 주된 이유입니다.</span> 내년에는 실거주 1주택 공제 14억원·공정시장가액비율 70% 개정안이 본회의를 앞두고 있어 공시가 26억원 언저리를 기준으로 부담이 갈립니다. 올해 세금이 250만원을 넘는다면 12월 15일까지 분납 신청부터 챙기면 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 세무 자문이 아닙니다. 고지 인원과 세액은 재정경제부 발표 보도 기준이며 결정 단계에서 줄어들 수 있습니다. 2025년 일부 수치는 발표된 증가율로 거꾸로 계산한 값입니다. 내년 공제·비율은 국회 상임위 의결 기준이며 본회의에서 바뀔 수 있고, 과세표준 예시는 세율과 세액공제를 넣지 않은 단순 계산입니다. 개인별 세액과 분납 가능 금액은 홈택스나 관할 세무서에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 재정경제부 2026년도 종합부동산세 고지 현황(2026-11-26) · 파이낸셜뉴스·이투데이·아이뉴스24·국세신문·센머니 종부세 고지 보도(2026-11-26) · 서울경제·헤럴드경제·파이낸셜뉴스·머니투데이 재경위 종부세법 개정안 의결(2026-11-30) · 한국세정신문 12월 세무일지 · 종합부동산세법 제20조(분납)<br>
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
for v, h in ((160.6, 69.3), (158.6, 68.4), (111.4, 48.0)):
    assert round(v / 199.4 * 86, 1) == h
for v, h in ((54, 74.4), (23.1, 31.8), (15.1, 20.8)):
    assert round(v / 72.6 * 100, 1) == h
for v, h in ((62.2, 52.7), (60.1, 50.9), (35.3, 29.9), (13.7, 11.6)):
    assert round(v / 118 * 100, 1) == h
assert round((16 - 12) * 0.6, 2) == 2.4 and round((16 - 14) * 0.7, 2) == 1.4
assert round((30 - 12) * 0.6, 2) == 10.8 and round((30 - 14) * 0.7, 2) == 11.2
for v, h in ((10.8, 96.4), (2.4, 21.4), (1.4, 12.5)):
    assert round(v / 11.2 * 100, 1) == h
assert abs((26 - 12) * 0.6 - (26 - 14) * 0.7) < 1e-9
assert round((17.6 - 14) * 0.7, 2) == 2.52 and round((16 - 12) * 0.7, 2) == 2.8
assert round(158.6 / 1.424, 0) == 111 and round(23.1 / 1.53, 1) == 15.1
assert round(45.9263 - 45.9263 / 1.401, 1) == 13.1 and round(45.9263 / 72.6 * 100) == 63
assert round(9670 / 43.8) == 221 and round(158.6 / 12, 1) == 13.2
KW = "2026 종부세"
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
