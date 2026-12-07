# -*- coding: utf-8 -*-
"""리포트 #153 (2026-12-08 화 · 재건축 해설형) 목동8단지 시공사 선정 총회 D-4. #152 포스트에 얹었다.

메인 검색어: 목동8단지 재건축
글 종류: 화요일 재건축·재개발 대표 단지(해설형).
핫이슈 훑기: 디에이치 반포124(이데일리·서울경제·한경) → #147·#152 에서 이미 씀, 2주 규칙으로 제외. 청량리 하이루체 줍줍 4만4,669명(12/2, #152 한 섹션) → 제외.

수치와 검산
  사건일과 오늘의 간격: 목동8단지 총회 12/12 → D-4 · 목동 금융조건 경쟁 보도(파이낸셜뉴스) 12/7 → 1일.
  목동8단지: 지하 4층~지상 49층 10개 동 1,847가구, 예정 공사비 약 1조1,119억, 예정가 3.3㎡당 965만
  대우건설 제안 954만 → 965 − 954 = 11만 · 11/965 = 1.14%
  같은 비율 단순 환산: 1조1,119억 × 11/965 = 126.7억 → 약 127억 · ÷1,847 = 686만 → 약 690만원
  물가 상승분 최대 500억 부담 → ÷1,847 = 2,707만 → 약 2,700만원
  1조1,119억 ÷ 1,847 = 6억200만 → 약 6억원 (12단지 1조7,887억 ÷ 2,810 = 6억3,700만, #136)
  분담금 유예: 8단지 제안 최대 6년 · 6·12단지 최대 4년 · 10·13단지 없음
  공사비 비교(#136): 4단지 1,010 · 12·13·9단지 980 · 8단지 예정 965 · 대우 954
  대시보드 세로 (1,010 → 86%): 980 → 83.4 · 965 → 82.2 · 954 → 81.2
  카드3 가로 (1,010 → 100): 97.0 · 95.5 · 94.5
  카드4 가로 (6 → 100): 4 → 66.7 · 0
  분담금 3억 예시: 입주 때 0원 · 유예 이자 조건은 제안서 확인

단정하지 않은 것
  · 공사비·금융조건은 대우건설 제안이며 도급 본계약 전
  · 가구·층수는 계획 단계(심의에서 바뀔 수 있음)
  · 1차 입찰 유찰 뒤 수의계약 경로·우선협상대상자 선정(10월)은 보도 기준
  · 신월시영 12일 선정은 보도 기준
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-07-cheongyak-dec-wk2.html"
SLUG, PRE = "2026-12-08-mokdong8-daewoo", "mk81208"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 153, "2026-12-08"
PREV_SLUG = "cheongyak-dec-wk2"
BANNED = ["세종스마트시티", "9,666", "브릭스"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "목동8단지 재건축 총회 D-4, 대우건설 단독"
DESC = ("목동8단지 재건축 시공사 선정 총회가 12월 12일 열립니다. 대우건설이 단독으로 들어와 3.3㎡당 954만원, 분담금 최대 6년 유예를 제안했습니다. "
        "1,847가구·49층 계획과 목동 다른 단지 공사비·유예 조건을 비교했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="12일 목동8단지 시공사 선정 총회. 대우건설 3.3㎡당 954만원(예정가 965만원), 분담금 최대 6년 유예, 1,847가구 49층 계획.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">목동8단지 재건축,<br>12일 시공사 총회</h1>
  <p class="sub"><strong>목동8단지 재건축</strong> 시공사 선정 총회가 12월 12일 열립니다. 대우건설 한 곳이 들어와 공사비를 예정가보다 낮추고 분담금 유예를 최대 6년으로 내걸었습니다. <span class="mark">제안은 아직 계약이 아닙니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/12</div><div class="kw">총회 D-4</div>
      <p>시공사 <strong>최종 선정</strong> 투표.</p></div>
    <div class="kcard"><div class="hot">대우건설 제안</div><div class="kw">954만</div>
      <p>3.3㎡당, 예정가 <strong>965만</strong>.</p></div>
    <div class="kcard"><div class="hot">분담금 유예</div><div class="kw">최대 6년</div>
      <p>6·12단지는 <strong>4년</strong>.</p></div>
    <div class="kcard"><div class="hot">계획</div><div class="kw">1,847가구</div>
      <p>최고 <strong>49층</strong>, 10개 동.</p></div>
  </div>

  <div class="colchart">
    <h3>목동 재건축 3.3㎡당 공사비 (만원)</h3>
    <span class="badge">8단지 제안이 가장 낮다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">1,010</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:83.4%">980</div><div class="barv" style="--h:83.4%"></div></div>
      <div class="col dim"><div class="v" style="--h:82.2%">965</div><div class="barv" style="--h:82.2%"></div></div>
      <div class="col"><div class="v" style="--h:81.2%">954</div><div class="barv" style="--h:81.2%"></div></div>
    </div>
    <div class="collbl"><span>4단지</span><span>12·13·9단지</span><span>8단지 예정가</span><span>8단지 제안</span></div>
    <p class="cap">각 단지 입찰공고·총회 보도의 공사비 기준이고, 8단지 제안은 대우건설 제안서 보도(2026년 11월 23일) 기준입니다. 막대 길이는 1,010만원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 목동8단지 재건축 총회 D-4, 대우건설 단독"),
    ("02-flow", "목동8단지 시공사 선정, 12일이 마지막 단계"),
    ("03-cost", "3.3㎡당 954만원, 목동에서 가장 낮은 제안"),
    ("04-defer", "분담금 유예, 8단지 6년 vs 다른 단지 4년"),
    ("05-plan", "1,847가구 49층, 공사비 약 1.1조"),
    ("06-check", "목동8단지 총회 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="목동8단지 재건축,목동8단지,목동 재건축,대우건설,써밋 디아보,시공사 선정 총회,분담금 유예,재건축 공사비,양천구 재건축,신월시영">
  <h2>목동8단지 재건축 총회 D-4, 대우건설 단독</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 목동8단지 재건축 총회 D-4, 대우건설 단독"></span>

  <p><strong>3줄 요약</strong><br>목동8단지 재건축 조합이 12월 12일 총회를 열어 시공사를 최종 선정합니다.<br>입찰에는 대우건설 한 곳만 들어왔고, 3.3㎡당 공사비 954만원(조합 예정가 965만원)과 분담금 최대 6년 유예를 제안했습니다.<br>계획은 최고 49층, 10개 동, 1,847가구이고 공사비와 금융조건은 총회 뒤 본계약에서 확정됩니다.</p>

  <p>목동8단지 재건축이 이번 주 금요일 시공사를 정합니다. 서울 양천구 목동신시가지 8단지 재건축정비사업조합은 12일 시공사 선정 총회를 열고, 우선협상대상자인 대우건설을 시공사로 올릴지 조합원 투표로 결정합니다. 대우건설은 단지명으로 '써밋 디아보 목동'을 내걸었습니다.</p>
  <p>목동 14개 단지는 지금 시공사 선정이 한창입니다. 10단지는 현대건설, 13단지는 삼성물산, 12단지는 GS건설로 정해졌고 8단지가 그다음 순서입니다. 파이낸셜뉴스는 7일 목동 재건축이 공사비만이 아니라 분담금 유예 같은 금융조건으로 경쟁하는 2라운드에 들어섰다고 전했습니다. 8단지 제안이 그 흐름의 가운데 있습니다.</p>

  <h3>목동8단지 재건축, 12일 총회가 마지막 단계</h3>
  <div class="chart" data-img="카드뉴스 2번 · 목동8단지 시공사 선정, 12일이 마지막 단계">
    <h3>목동8단지 시공사 선정 흐름</h3>
    <h4>입찰 마감</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">9월</span>
      <span class="desc">대우건설 단독 응찰, 유찰.</span></div>
    <h4>우선협상대상자 선정</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">10월</span>
      <span class="desc">대우건설과 협상 시작.</span></div>
    <h4>시공사 선정 총회</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 12일</span>
      <span class="desc">조합원 투표로 최종 결정.</span></div>
    <p class="cap">머니투데이방송(2026년 9월 22일·11월 23일)과 업계 보도 기준입니다. 총회 결과와 찬성 비율은 총회 뒤 조합 공지로 확인할 수 있습니다.</p>
  </div>
  <p>결론부터 말하면 12일 총회는 형식상 마지막 관문입니다. 9월 입찰에 대우건설 한 곳만 들어와 경쟁이 성립하지 않았고, 조합은 10월 대우건설을 우선협상대상자로 정했습니다. 정비사업 시공사 선정은 경쟁입찰이 원칙이지만 두 번 이상 유찰되면 수의계약으로 갈 수 있습니다. 목동10·12·13단지도 모두 같은 길을 밟았습니다.</p>
  <p>앞선 단지의 총회 결과를 보면 분위기가 짐작됩니다. 10단지는 투표자의 95.9%, 13단지는 95.7%가 찬성했습니다. 대우건설은 8단지 총회에서 90% 이상의 지지를 받겠다는 목표를 밝혔습니다. 다만 단독 응찰은 조합이 공사비를 놓고 협상할 지렛대가 약하다는 지적도 함께 따라붙습니다.</p>
  <p>자주 헷갈리는 점이 있습니다. 총회에서 시공사로 뽑혀도 공사비와 조건이 그 자리에서 확정되는 것은 아닙니다. 총회 의결 뒤 조합과 시공사가 도급 본계약을 따로 맺고, 그때 세부 금액과 금융조건이 계약서에 들어갑니다.</p>

  <h3>목동8단지 재건축 공사비, 3.3㎡당 954만원</h3>
  <div class="chart" data-img="카드뉴스 3번 · 3.3㎡당 954만원, 목동에서 가장 낮은 제안">
    <h3>목동 재건축 3.3㎡당 공사비 (만원)</h3>
    <div class="bar"><label>4단지</label>
      <div class="rail"><div class="fill gray" style="width:100%">1,010</div></div></div>
    <div class="bar"><label>12·13·9단지</label>
      <div class="rail"><div class="fill gray" style="width:97%">980</div></div></div>
    <div class="bar"><label>8단지 예정가</label>
      <div class="rail"><div class="fill gray" style="width:95.5%">965</div></div></div>
    <div class="bar"><label>8단지 대우 제안</label>
      <div class="rail"><div class="fill" style="width:94.5%">954</div></div></div>
    <p class="cap">각 단지 입찰공고·총회 보도 기준이며 8단지 제안은 대우건설 제안 보도 기준입니다. 막대 길이는 1,010만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>대우건설이 낸 3.3㎡당 954만원은 조합 예정가 965만원보다 11만원(약 1.1%) 낮습니다. 목동에서 지금까지 나온 공사비 가운데 가장 낮은 숫자입니다. 12·13·9단지가 980만원, 4단지가 1,010만원이었으니 4단지와 비교하면 56만원 차이입니다.</p>
  <p>11만원이 얼마나 되는지 예시로 계산해 보면 이렇습니다. 예정 공사비 약 1조1,119억원에 같은 비율을 적용하면 약 127억원이 줄어듭니다. 1,847가구로 나누면 가구당 약 690만원입니다. 대우건설은 여기에 더해 착공 전까지 물가 상승으로 늘어나는 공사비를 최대 500억원까지 떠안겠다고 했습니다. 가구당으로 나누면 약 2,700만원입니다.</p>
  <p>12단지와 비교하면 단가 차이는 3.3㎡당 26만원입니다. 12단지는 GS건설이, 8단지는 대우건설이 단독으로 들어왔으니 두 곳 다 경쟁 없이 나온 숫자입니다. 그런데도 8단지 단가가 더 낮다는 점은, 단독 응찰이라고 반드시 공사비가 높게 나오지는 않는다는 사례가 됩니다.</p>
  <p>공사비를 받는 방식도 봐야 합니다. 대우건설은 '분양수입금 내 기성불'을 제안했습니다. 일반분양으로 들어온 돈의 범위 안에서만 공사비를 받겠다는 뜻이라, 분양이 늦어져도 조합이 공사비를 먼저 빌려 메울 부담이 줄어듭니다. 다만 이 모두는 제안이고, 물가 상승분 부담의 조건과 한도는 본계약에서 확인해야 합니다.</p>

  <h3>분담금 최대 6년 유예, 목동 다른 단지와 무엇이 다른가</h3>
  <div class="chart" data-img="카드뉴스 4번 · 분담금 유예, 8단지 6년 vs 다른 단지 4년">
    <h3>목동 재건축 분담금 유예 기간 (년)</h3>
    <div class="bar"><label>8단지 대우 제안</label>
      <div class="rail"><div class="fill" style="width:100%">최대 6년</div></div></div>
    <div class="bar"><label>6·12단지</label>
      <div class="rail"><div class="fill gray" style="width:66.7%">최대 4년</div></div></div>
    <div class="bar"><label>10·13단지</label>
      <div class="rail"><div class="fill gray" style="width:3%"></div><span class="railval">조건 없음</span></div></div>
    <p class="cap">업계 보도(2026년 11월 23~25일) 기준입니다. 막대 길이는 6년을 기준으로 맞췄습니다.</p>
  </div>
  <p>분담금 유예는 8단지 제안에서 가장 눈에 띄는 대목입니다. 조합원이 내야 할 분담금을 입주 때 한꺼번에 내지 않고 입주 뒤 최대 6년까지 미룰 수 있게 하겠다는 조건입니다. 앞서 시공사를 정한 6·12단지는 최대 4년, 10·13단지는 유예 조건이 없다고 보도됐습니다.</p>
  <p>누가 이 조건의 영향을 받는지 생각해 보면 무게가 다릅니다. 예를 들어 분담금이 3억원으로 나온 조합원이라면, 입주 시점에 3억원을 한 번에 마련하는 대신 지금 집을 팔거나 전세를 놓아 자금을 맞출 시간이 생깁니다. 은퇴했거나 대출 한도가 막힌 조합원에게는 공사비 몇십만원보다 이 조건이 더 클 수 있습니다.</p>
  <p>헷갈리기 쉬운 점은 유예가 면제가 아니라는 것입니다. 미룬 기간의 이자를 누가 얼마나 부담하는지, 유예 중 집을 팔면 어떻게 되는지는 보도에 나오지 않았습니다. 이런 세부는 제안서와 본계약에서 확인해야 합니다.</p>
  <p>금융조건이 왜 이렇게 중요해졌는지도 짚어 볼 만합니다. 지금은 대출 규제로 주택담보대출 한도가 집값에 따라 묶여 있어서, 조합원이 입주 때 분담금을 대출로 한 번에 메우기가 예전보다 어렵습니다. 공사비 단가가 비슷해진 목동에서 건설사들이 유예 기간과 이주비 같은 돈 문제로 차이를 내려는 이유가 여기에 있습니다.</p>

  <h3>목동8단지 재건축 계획, 1,847가구 49층</h3>
  <div class="chart" data-img="카드뉴스 5번 · 1,847가구 49층, 공사비 약 1.1조">
    <h3>목동8단지 재건축 계획</h3>
    <h4>가구 수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1,847가구</span>
      <span class="desc">10개 동.</span></div>
    <h4>최고 층수</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">49층</span>
      <span class="desc">지하 4층.</span></div>
    <h4>예정 공사비</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1.1조</span>
      <span class="desc">약 1조1,119억원.</span></div>
    <p class="cap">입찰·홍보 보도의 계획 기준입니다. 가구 수와 층수는 건축심의와 사업시행인가 단계에서 바뀔 수 있습니다.</p>
  </div>
  <p>계획은 지하 4층에서 지상 최고 49층, 10개 동, 1,847가구입니다. 예정 공사비 약 1조1,119억원을 가구 수로 단순히 나누면 가구당 약 6억원입니다. 같은 방식으로 12단지(1조7,887억원, 2,810가구)는 약 6억3,700만원이니 8단지가 조금 낮습니다. 평형 구성이 달라 정확한 비교는 아니지만 분담금을 가늠할 때 기준선은 됩니다.</p>
  <p>이 숫자는 확정이 아닙니다. 정비계획 기준이라 심의를 거치며 가구 수와 층수가 달라질 수 있습니다. 잠실 장미1·2·3차도 심의 과정에서 계획 가구가 5,105가구에서 5,129가구로 바뀐 적이 있습니다. 세입자라면 이주 시점이 궁금할 텐데, 이주는 보통 관리처분계획인가 뒤에 시작되므로 시공사 선정 단계에서는 아직 멉니다.</p>
  <p>총회를 통과하면 다음 순서는 도급 본계약, 건축심의, 사업시행인가, 조합원 분양신청, 관리처분계획인가입니다. 분담금이 숫자로 처음 나오는 때는 분양신청 단계라, 지금 조합원이 할 수 있는 일은 제안서의 조건이 본계약에 그대로 옮겨지는지 지켜보는 것입니다.</p>

  <h3>12일 양천구, 신월시영도 시공사를 정한다</h3>
  <p>같은 12일 양천구에서는 신월시영 재건축도 시공사 선정이 예정돼 있다고 보도됐습니다. 3,155가구 규모로 한국토지신탁이 사업시행자를 맡은 신탁방식 단지이고, 여기도 대우건설이 단독으로 참여했습니다. 하루에 같은 구에서 두 곳의 시공사가 정해지는 셈입니다.</p>
  <p>목동에서 시공사가 정해지지 않은 단지들도 이 결과를 지켜봅니다. 8단지의 6년 유예가 총회를 통과하면 다음 입찰에 나서는 단지 조합원들이 같은 수준의 금융조건을 기대할 가능성이 큽니다. 공사비 단가 경쟁이 금융조건 경쟁으로 옮겨 가는지는 12일 결과로 가늠할 수 있습니다.</p>

  <h3>목동8단지 재건축 총회 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 목동8단지 총회 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="mk81208-06-check.png" src="../images/cards/report/mk81208-06-check.png" alt="체크포인트 카드 · 1. 제안과 계약, 2. 유예 이자, 3. 계획 변경" loading="lazy" width="1080" height="1080">
    <figcaption>총회 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>제안과 계약</strong>. 954만원과 6년 유예는 제안입니다. 본계약에 그대로 들어가는지 봅니다.</li>
    <li><strong>유예 이자</strong>. 미룬 분담금의 이자를 누가 내는지, 매도하면 어떻게 되는지 확인합니다.</li>
    <li><strong>계획 변경</strong>. 1,847가구·49층은 심의에서 바뀔 수 있습니다. 조합 공지와 정비사업 정보몽땅을 함께 봅니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>목동8단지 재건축</strong>은 12일 총회에서 대우건설을 시공사로 최종 선정할지 정합니다. 대우건설은 3.3㎡당 954만원으로 목동에서 가장 낮은 공사비를 냈고, 분담금 유예는 다른 단지의 4년보다 긴 최대 6년을 걸었습니다. <span class="mark">다만 모두 제안 단계이고 금액과 조건은 본계약에서 확정됩니다.</span> 같은 날 신월시영도 시공사를 정하는 만큼, 목동 재건축의 다음 경쟁이 금융조건으로 옮겨 갈지 이번 주 결과가 기준이 됩니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 공사비·분담금 유예 등 조건은 대우건설 제안 보도 기준이며 도급 본계약에서 바뀔 수 있습니다. 계획 가구·층수는 심의 전 계획입니다. 정확한 내용은 조합 공지와 정비사업 정보몽땅(cleanup.seoul.go.kr)에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 머니투데이방송 목동8단지 단독 응찰·홍보관 보도(2026-09-22·11-23) · 비즈워치·이코노미스트 대우건설 제안 보도(2026-11-23) · 업계 보도 분담금 유예 비교(2026-11-25) · 파이낸셜뉴스 목동 재건축 금융조건 경쟁(2026-12-07) · 한국경제 목동 재건축 보도 · 머니투데이방송 신월시영 보도<br>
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
KW = "목동8단지 재건축"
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
