# -*- coding: utf-8 -*-
"""리포트 #160 (2026-12-15 화 · 재건축 해설형) 목동8단지 재건축 대우건설 확정 · 신월시영·천호8 같은 날 선정. #159 포스트에 얹었다.

메인 검색어: 목동8단지 재건축
글 종류: 화요일 재건축·재개발 대표 단지(해설형).
핫이슈 훑기: 12/12 정비사업 큰장(대우 목동8단지·신월시영, 두산 천호8) · 파이낸셜뉴스·아시아경제·헤럴드경제·한국경제 4곳(12/14) → 오늘 씀.
#153(12/8) 총회 D-4 의 후속. 2주 규칙 예외 조건(새 숫자 = 총회 결과·투표·확정 가구)에 해당.

수치와 검산
  사건일과 오늘의 간격: 총회 12/12 → 3일 · 보도 12/14 → 1일.
  목동8단지 총회: 재적 1,337명, 참석 1,126명(84.22%), 찬성 1,054표 · 반대 47표 (머니투데이방송 12/12)
    1,054 ÷ 1,126 = 93.6% · 참석자 기준 90% 넘음 (집계 방식은 보도 기준)
  목동8단지: 지금 1,352가구 최고 15층 → 계획 1,881가구(임대 289 포함) 최고 49층 · 공사비 약 1조1,119억
    #153 의 1,847가구는 이전 보도. 1,881 − 1,352 = 529가구 늘어남
    1조1,119억 ÷ 1,881 = 5억9,100만 → 약 5억9,000만원
  신월시영: 지금 2,256가구 → 계획 3,155가구 최고 21층 · 예정 공사비 1조2,551억~1조2,566억(보도마다), 3.3㎡당 850만
    3,155 − 2,256 = 899 · 1조2,551억 ÷ 3,155 = 3억9,800만 → 약 4억원
  천호8구역(두산): 520가구(임대 157) 지상 43층 · 예정 공사비 2,306억 · 3.3㎡당 960만 선
    2,306 ÷ 520 = 4억4,300만
  대시보드 세로 (3,155 → 86%): 1,881 → 51.3 · 520 → 14.2
  카드3 가로 (3,155 → 100): 1,352 → 42.9 · 1,881 → 59.6 · 2,256 → 71.5
  카드4 가로 (960 → 100): 954 → 99.4 · 850 → 88.5
  목동10단지 찬성 95.9% · 13단지 95.7% (#153)

단정하지 않은 것
  · 공사비·금융조건은 제안이며 도급 본계약 전
  · 가구·층수는 계획 단계
  · 신월시영 공사비는 보도마다 다름 → '1조2,500억원대'
  · 투표 집계는 보도 기준
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-14-cheongyak-dec-wk3.html"
SLUG, PRE = "2026-12-15-mokdong8-sinwol-daewoo", "mk81215"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 160, "2026-12-15"
PREV_SLUG = "cheongyak-dec-wk3"
BANNED = ["아트팰리스", "1,821", "셋째 주"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "목동8단지 재건축 대우건설 확정, 신월시영까지 하루 두 곳"
DESC = ("목동8단지 재건축 시공사로 대우건설이 12월 12일 총회에서 확정됐습니다. 같은 날 신월시영도 대우건설, 천호8구역은 두산건설을 골랐습니다. "
        "투표 결과, 1,881가구 계획, 3.3㎡당 공사비와 남은 단계를 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="12일 목동8단지 총회 찬성 1,054표로 대우건설 확정. 신월시영 3,155가구도 대우, 천호8구역은 두산. 3.3㎡당 공사비 비교와 다음 단계.">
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
  <h1 class="serif" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">목동8단지 재건축,<br>대우건설 확정</h1>
  <p class="sub"><strong>목동8단지 재건축</strong> 시공사가 12월 12일 총회에서 대우건설로 정해졌습니다. 같은 날 양천구 신월시영도 대우건설을, 강동구 천호8구역은 두산건설을 골랐습니다. <span class="mark">공사비와 조건은 본계약에서 확정됩니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/12</div><div class="kw">찬성 1,054표</div>
      <p>목동8단지 <strong>대우건설</strong> 확정.</p></div>
    <div class="kcard"><div class="hot">목동8단지 계획</div><div class="kw">1,881가구</div>
      <p>최고 <strong>49층</strong>, 지금 1,352가구.</p></div>
    <div class="kcard"><div class="hot">신월시영</div><div class="kw">3,155가구</div>
      <p>같은 날 <strong>대우건설</strong> 선정.</p></div>
    <div class="kcard"><div class="hot">천호8구역</div><div class="kw">520가구</div>
      <p>같은 날 <strong>두산건설</strong> 선정.</p></div>
  </div>

  <div class="colchart">
    <h3>12월 12일 시공사를 정한 세 곳 (계획 가구)</h3>
    <span class="badge">하루에 5,556가구</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:14.2%">520</div><div class="barv" style="--h:14.2%"></div></div>
      <div class="col"><div class="v" style="--h:51.3%">1,881</div><div class="barv" style="--h:51.3%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">3,155</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>천호8구역</span><span>목동8단지</span><span>신월시영</span></div>
    <p class="cap">각 조합 입찰공고와 총회 보도(2026년 12월 12~14일)의 계획 가구 기준입니다. 막대 길이는 3,155가구를 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 목동8단지 재건축 대우건설 확정"),
    ("02-vote", "목동8단지 총회, 찬성 1,054표"),
    ("03-homes", "목동8단지 1,352 → 1,881가구, 신월시영 2,256 → 3,155가구"),
    ("04-cost", "3.3㎡당 공사비, 세 곳 비교"),
    ("05-next", "시공사 선정 다음은 본계약"),
    ("06-check", "목동8단지 재건축, 지금 확인할 3가지"),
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

ARTICLE = '''<article data-tags="목동8단지 재건축,목동8단지,대우건설,써밋 디아보,신월시영 재건축,천호8구역,두산건설,목동 재건축,양천구 재건축,시공사 선정 총회">
  <h2>목동8단지 재건축 대우건설 확정, 신월시영까지 하루 두 곳</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 목동8단지 재건축 대우건설 확정"></span>

  <p><strong>3줄 요약</strong><br>목동8단지 재건축 조합이 12월 12일 총회에서 대우건설을 시공사로 최종 선정했습니다.<br>같은 날 양천구 신월시영(3,155가구)도 대우건설을, 강동구 천호8구역(520가구)은 두산건설을 시공사로 정했습니다.<br>목동8단지는 1,881가구·최고 49층 계획이고, 공사비와 분담금 유예 같은 조건은 이제 도급 본계약에서 확정됩니다.</p>

  <p>목동8단지 재건축 시공사가 대우건설로 정해졌습니다. 서울 양천구 목동신시가지 8단지 재건축정비사업조합은 12일 양정고등학교 강당에서 시공사 선정 총회를 열고 대우건설 선정 안건을 가결했습니다. 대우건설이 내건 단지명은 '써밋 디아보 목동'입니다.</p>
  <p>같은 날 서울 정비사업에서는 시공사 세 곳이 한꺼번에 정해졌습니다. 대우건설은 목동8단지와 함께 신월시영 재건축 시공권도 따냈고, 두산건설은 천호8구역 재개발을 가져갔습니다. 파이낸셜뉴스·아시아경제·헤럴드경제·한국경제가 14일 이 결과를 일제히 다뤘습니다. 지난주 이 블로그에서 다룬 총회 D-4 글의 결과편입니다.</p>

  <h3>목동8단지 재건축 총회 결과, 찬성 1,054표</h3>
  <div class="chart" data-img="카드뉴스 2번 · 목동8단지 총회, 찬성 1,054표">
    <h3>목동8단지 시공사 선정 총회 (12월 12일)</h3>
    <h4>조합원</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1,337명</span>
      <span class="desc">재적 조합원.</span></div>
    <h4>참석</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">84%</span>
      <span class="desc">1,126명 참석.</span></div>
    <h4>찬성</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1,054표</span>
      <span class="desc">반대 47표.</span></div>
    <p class="cap">머니투데이방송(2026년 12월 12일) 보도 기준입니다. 서면결의 포함 여부 등 정확한 집계는 조합 공지로 확인할 수 있습니다.</p>
  </div>
  <p>결론은 큰 표 차이의 가결입니다. 보도에 따르면 재적 조합원 1,337명 가운데 1,126명(84%)이 참석했고, 찬성 1,054표, 반대 47표가 나왔습니다. 참석자 기준으로 찬성이 90%를 넘습니다. 대우건설이 총회 전 밝힌 '90% 이상 지지' 목표를 참석자 기준으로는 채운 셈입니다.</p>
  <p>목동 다른 단지와 비교해도 비슷한 흐름입니다. 앞서 시공사를 정한 10단지는 투표자의 95.9%, 13단지는 95.7%가 찬성했습니다. 세 곳 모두 입찰에 한 회사만 들어와 수의계약 절차로 넘어간 단지라, 총회는 사실상 확인 절차에 가까웠습니다. 8단지도 9월 입찰이 대우건설 단독 응찰로 유찰된 뒤 10월 우선협상대상자 선정을 거쳤습니다.</p>
  <p>왜 이 숫자가 중요한가 하면, 찬성 비율이 높을수록 다음 단계에서 조합 집행부가 시공사와 협상할 때 내부 이견이 적습니다. 반대로 단독 응찰은 조합이 공사비를 놓고 다른 회사를 견줄 수 없다는 약점이 있어서, 본계약 협상에서 제안 조건이 얼마나 지켜지는지가 남은 관심사입니다.</p>

  <h3>목동8단지 재건축 계획, 1,352가구에서 1,881가구로</h3>
  <div class="chart" data-img="카드뉴스 3번 · 목동8단지 1,352 → 1,881가구, 신월시영 2,256 → 3,155가구">
    <h3>지금 가구 → 계획 가구</h3>
    <div class="bar"><label>목동8단지 지금</label>
      <div class="rail"><div class="fill gray" style="width:42.9%">1,352</div></div></div>
    <div class="bar"><label>목동8단지 계획</label>
      <div class="rail"><div class="fill" style="width:59.6%">1,881</div></div></div>
    <div class="bar"><label>신월시영 지금</label>
      <div class="rail"><div class="fill gray" style="width:71.5%">2,256</div></div></div>
    <div class="bar"><label>신월시영 계획</label>
      <div class="rail"><div class="fill" style="width:100%">3,155</div></div></div>
    <p class="cap">총회·입찰 보도의 계획 기준이며 심의 단계에서 바뀔 수 있습니다. 막대 길이는 3,155가구를 기준으로 맞췄습니다.</p>
  </div>
  <p>목동8단지는 지금 최고 15층, 1,352가구입니다. 계획은 최고 49층, 1,881가구(임대 289가구 포함)로 529가구가 늘어납니다. 공사비는 약 1조1,119억원으로 보도됐습니다. 가구 수로 단순히 나누면 가구당 약 5억9,000만원입니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 지난주 총회 전 보도에서는 계획 가구가 1,847가구로 나왔는데, 총회 결과 보도에서는 1,881가구로 나옵니다. 정비계획 변경을 반영한 숫자인지, 집계 기준이 다른 것인지는 보도만으로 확인되지 않았습니다. 가구 수와 층수는 건축심의와 사업시행인가를 거치며 또 바뀔 수 있으므로 조합 공지를 기준으로 봐야 합니다.</p>
  <p>신월시영은 규모가 더 큽니다. 지금 2,256가구를 최고 21층, 3,155가구로 다시 짓는 계획이고 899가구가 늘어납니다. 한국토지신탁이 사업시행자를 맡은 신탁방식 단지라 조합 대신 신탁사가 절차를 이끕니다. 여기도 경쟁입찰이 두 번 유찰된 뒤 대우건설과 수의계약 절차를 밟았습니다.</p>

  <h3>3.3㎡당 공사비, 세 곳을 나란히 보면</h3>
  <div class="chart" data-img="카드뉴스 4번 · 3.3㎡당 공사비, 세 곳 비교">
    <h3>3.3㎡당 공사비 (만원)</h3>
    <div class="bar"><label>천호8구역 (두산)</label>
      <div class="rail"><div class="fill gray" style="width:100%">960</div></div></div>
    <div class="bar"><label>목동8단지 (대우)</label>
      <div class="rail"><div class="fill" style="width:99.4%">954</div></div></div>
    <div class="bar"><label>신월시영 (대우)</label>
      <div class="rail"><div class="fill gray" style="width:88.5%">850</div></div></div>
    <p class="cap">천호8구역·신월시영은 예정가 보도, 목동8단지는 대우건설 제안 보도 기준입니다. 막대 길이는 960만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>3.3㎡당 공사비로 보면 목동8단지 954만원, 천호8구역 960만원 선, 신월시영 850만원입니다. 목동8단지 숫자는 조합 예정가 965만원보다 11만원 낮춘 대우건설 제안이고, 목동에서 지금까지 나온 공사비 가운데 가장 낮습니다. 12·13·9단지는 980만원, 4단지는 1,010만원이었습니다.</p>
  <p>신월시영이 100만원 넘게 낮은 이유는 층수에 있습니다. 최고 21층은 49층보다 구조·설비 비용이 덜 듭니다. 초고층일수록 3.3㎡당 단가가 오르는 것이 보통이라, 단가만 놓고 어느 쪽이 싸다고 말하기는 어렵습니다. 총공사비는 신월시영이 1조2,500억원대로 보도마다 조금씩 다르고, 가구당으로 나누면 약 4억원입니다.</p>
  <p>천호8구역은 지상 43층, 520가구(임대 157가구 포함)로 규모가 작습니다. 예정 공사비 2,306억원을 가구 수로 나누면 약 4억4,300만원입니다. 두산건설은 이 구역까지 더해 올해 서울에서만 8곳의 시공권을 확보했고 도시정비 수주가 6조원을 넘었다고 보도됐습니다.</p>
  <p>세 곳을 가구당 공사비로 다시 놓으면 순서가 바뀝니다. 목동8단지 약 5억9,000만원, 천호8구역 약 4억4,300만원, 신월시영 약 4억원입니다. 3.3㎡당 단가는 비슷해도 층이 높고 집이 클수록 가구당 금액이 커집니다. 조합원 분담금은 대략 공사비 같은 사업비에서 일반분양 수입을 뺀 나머지를 나눠 내는 구조라, 같은 공사비라도 일반분양 가격과 물량에 따라 개인 부담이 크게 달라집니다.</p>
  <p>건설사 쪽에서 보면 대우건설은 목동8단지와 신월시영 두 곳으로 하루에 2조원이 넘는 공사를 따냈습니다. 11월 말 기준 도시정비 누적 수주가 5조3,423억원으로 이미 회사 최고 기록을 넘었다는 보도가 있었으니, 이번 두 곳을 더하면 7조원대 후반이 됩니다. 연말까지 시공사 선정이 몰리면서 대형 건설사들의 수주 경쟁도 이어지는 흐름입니다.</p>

  <h3>목동8단지 재건축, 다음은 도급 본계약</h3>
  <div class="chart" data-img="카드뉴스 5번 · 시공사 선정 다음은 본계약">
    <h3>목동8단지 남은 단계</h3>
    <h4>다음</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">본계약</span>
      <span class="desc">공사비·금융조건 확정.</span></div>
    <h4>그다음</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">인가</span>
      <span class="desc">건축심의·사업시행인가.</span></div>
    <h4>분담금이 나오는 때</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">분양신청</span>
      <span class="desc">조합원 분양신청 단계.</span></div>
    <p class="cap">일반적인 재건축 절차 기준입니다. 단계별 날짜는 아직 나오지 않았습니다.</p>
  </div>
  <p>시공사가 정해졌다고 공사비가 확정된 것은 아닙니다. 총회 의결 뒤 조합과 대우건설이 도급 본계약을 맺어야 954만원 단가, 물가 상승분 최대 500억원 부담, 분담금 입주 후 최대 6년 유예 같은 제안이 계약서에 들어갑니다. 제안이 본계약에서 줄어드는 사례도 있어 조합원이 가장 눈여겨볼 단계입니다.</p>
  <p>분담금 유예는 조합원 개인에게 가장 직접적인 조건입니다. 예를 들어 분담금이 3억원으로 나온다면, 입주 때 한꺼번에 내는 대신 몇 년에 걸쳐 자금을 맞출 수 있습니다. 앞서 선정된 6·12단지는 최대 4년, 10·13단지는 유예 조건이 없다고 보도됐습니다. 다만 유예 기간의 이자를 누가 내는지는 아직 알려지지 않았습니다.</p>
  <p>세입자라면 이주 시점이 궁금할 텐데, 이주는 보통 관리처분계획인가 뒤에 시작됩니다. 시공사 선정에서 이주까지는 여러 해가 걸리는 것이 일반적이라 당장 전세 계약에 영향을 주는 단계는 아닙니다.</p>

  <h3>목동 재건축, 남은 단지와 다음 총회</h3>
  <p>목동신시가지 14개 단지 가운데 4·6·8·9·10·12·13단지가 시공사를 정했거나 선정 절차에 들어갔습니다. 8단지의 6년 유예가 총회를 통과하면서 다음 입찰에 나서는 단지 조합원들도 비슷한 금융조건을 기대할 가능성이 큽니다. 공사비 단가 경쟁이 분담금 유예·이주비 같은 돈 조건 경쟁으로 옮겨 가는 흐름입니다.</p>
  <p>대우건설은 다음 주 경기 군포 금정역 역세권1구역 시공사 선정 총회도 앞두고 있다고 보도됐습니다. 연말까지 정비사업 시공사 선정이 이어지므로, 관심 단지가 있다면 조합 공지와 정비사업 정보몽땅에서 총회 일정을 확인해 두는 것이 좋습니다.</p>

  <h3>목동8단지 재건축, 지금 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 목동8단지 재건축, 지금 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="mk81215-06-check.png" src="../images/cards/report/mk81215-06-check.png" alt="체크포인트 카드 · 1. 본계약 조건, 2. 계획 가구, 3. 유예 이자" loading="lazy" width="1080" height="1080">
    <figcaption>지금 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>본계약 조건</strong>. 954만원과 6년 유예가 도급 본계약에 그대로 들어가는지 봅니다.</li>
    <li><strong>계획 가구</strong>. 1,847가구와 1,881가구 가운데 어느 쪽이 최신 정비계획인지 조합 공지로 확인합니다.</li>
    <li><strong>유예 이자</strong>. 미룬 분담금의 이자를 누가 내는지, 유예 중 팔면 어떻게 되는지 확인합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>목동8단지 재건축</strong>은 12일 총회에서 찬성 1,054표로 대우건설을 시공사로 확정했습니다. 같은 날 신월시영은 대우건설, 천호8구역은 두산건설을 골라 서울에서 하루에 5,556가구 규모의 시공사가 정해졌습니다. <span class="mark">공사비와 분담금 유예 조건은 아직 제안이고, 본계약에서 확정됩니다.</span> 목동 남은 단지들이 같은 금융조건을 요구할지가 다음 관전 포인트입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 투표 결과와 공사비는 보도 기준이며 금융조건은 도급 본계약에서 바뀔 수 있습니다. 계획 가구·층수는 심의 전 계획입니다. 정확한 내용은 조합 공지와 정비사업 정보몽땅(cleanup.seoul.go.kr)에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 머니투데이방송 목동8단지 총회 결과(2026-12-12) · 파이낸셜뉴스·아시아경제·헤럴드경제 대우건설 목동8단지·신월시영 수주(2026-12-14) · 한국경제 두산건설 천호8 수주(2026-12-14) · 비즈워치 대우건설 제안 보도(2026-11-23) · 머니투데이방송·더구루 신월시영 입찰 보도 · 서울시 정비사업 정보몽땅 천호8구역 입찰공고<br>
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
