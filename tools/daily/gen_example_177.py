# -*- coding: utf-8 -*-
"""리포트 #177 (2027-01-01 금) 종부세 실거주 1주택 14억 공제 시행. #176을 복제해 교체한다.

메인 검색어: 종부세
요일 종류: 금요일 주의형(해설형 틀). '14억 공제'가 모든 1주택자 얘기가 아니라는 반전.
핫이슈 훑기: 새 줍줍·로또 청약 없음. 새해 달라지는 제도(파이낸셜뉴스·헤럴드경제·아시아경제·한국경제 12/29~31) → 오늘 씀.
정책 공지: 새 보도자료·공고 없음(국토부 12/23 공실 공적임대는 #170).
검색량: 반포124 183 · 신생아 특례대출 118 · 디딤돌대출 88 · GTX 64 · 전세대출 58 · 청약 49 · SH 행복주택 42 · 미리내집 36 · 종부세 29
  반포124: #175(12/30), 다음 새 사실 1/3 특공 D-1.  신생아·디딤돌: #173(12/28)에서 1/1 순자산 기준을 씀, 다른 새 사실 없음.
  GTX: 새 사실 없음(#174).  전세대출: #176(어제).  청약·행복주택·미리내집: D-1 이 1/3·1/10.  → 종부세 (새 사실: 1/1 시행)

수치와 검산
  사건일과 오늘의 간격: 시행 2027-01-01 → 오늘(D-day). 국회 본회의 통과 12/2.
  기본공제 실거주 12→14억, 비거주 12억 유지(정부 원안 9억 철회). 비거주 예외 3년(정부안)→4년.
  공정시장가액비율 법정 하한 60→70%.
  공시가 16억 과세표준: 2026 (16-12)x60%=2.4억 / 실거주 (16-14)x70%=1.4억 / 비거주 (16-12)x70%=2.8억
  대시보드 세로 (14 → 86): 12 → 73.7
단정하지 않은 것: 2027년 실제 적용 공정시장가액비율(시행령) · 세액 · 거주공제 상한 · 14억 이하 비거주 과세 여부
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-31-jeonse-loan-d1.html"
SLUG, PRE = "2027-01-01-jongbu-14", "jb01"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 177, "2027-01-01"
PREV_SLUG = "jeonse-loan-d1"
BANNED = ["jd31", "보증비율", "갱신계약서"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "종부세 14억 공제, 안 사는 집은 12억 그대로"
DESC = ("실거주 1주택자 종부세 기본공제가 2027년 1월 1일부터 12억원에서 14억원으로 오릅니다. "
        "세 주고 다른 곳에 사는 1주택자는 12억원 그대로이고, 공정시장가액비율 하한은 60%에서 70%로 올라갑니다. 공시가 16억원 예시로 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="1월 1일 시행. 실거주 1주택 공제 12억→14억, 비거주 12억 유지, 비거주 예외 최대 4년, 공정시장가액비율 하한 60%→70%. 과세기준일은 6월 1일.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">종부세 14억 공제,<br>안 사는 집은 12억 그대로</h1>
  <p class="sub"><strong>2027년 1월 1일 시행</strong>입니다. <span class="mark">직접 사는 1주택자만 공제가 2억원 늘고, 세 준 집은 그대로입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 시행일</div><div class="kw">1월 1일</div>
      <p><strong>오늘부터</strong> 시행.</p></div>
    <div class="kcard"><div class="hot">실거주 1주택</div><div class="kw">14억</div>
      <p>기본공제 <strong>12억에서 상향</strong>.</p></div>
    <div class="kcard"><div class="hot">비거주 1주택</div><div class="kw">12억</div>
      <p>공제 <strong>그대로</strong>.</p></div>
    <div class="kcard"><div class="hot">공정시장가액비율</div><div class="kw">하한 70%</div>
      <p>법정 하한 <strong>60%에서 상향</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>1주택자 종부세 기본공제 (공시가격 기준)</h3>
    <span class="badge">2027년 1월 1일 시행</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:73.7%">12억</div><div class="barv" style="--h:73.7%"></div></div>
      <div class="col"><div class="v" style="--h:86%">14억</div><div class="barv" style="--h:86%"></div></div>
      <div class="col dim"><div class="v" style="--h:73.7%">12억</div><div class="barv" style="--h:73.7%"></div></div>
    </div>
    <div class="collbl"><span>2026년</span><span>실거주</span><span>비거주</span></div>
    <p class="cap">종합부동산세법 개정안 국회 본회의 통과(2026년 12월 2일) 보도 기준입니다. 정부 원안의 비거주 9억원은 국회 논의 과정에서 철회됐습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 종부세 14억 공제, 안 사는 집은 12억 그대로"),
    ("02-who", "14억은 직접 사는 1주택자만"),
    ("03-calc", "공시가 16억이면 과세표준이 이렇게 갈린다"),
    ("04-ratio", "공정시장가액비율 하한, 60%에서 70%로"),
    ("05-when", "고지서는 6월 1일 기준으로 나온다"),
    ("06-check", "종부세 6월 1일 전에 확인할 3가지"),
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

ARTICLE = '''<article data-tags="종부세,종합부동산세,종부세 14억,1주택자 종부세,비거주 1주택자 종부세,종부세 기본공제,공정시장가액비율,종부세 실거주,2027 달라지는 제도,새해 부동산 제도">
  <h2>종부세 14억 공제, 안 사는 집은 12억 그대로</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 종부세 14억 공제, 안 사는 집은 12억 그대로"></span>

  <p><strong>3줄 요약</strong><br>실거주 1주택자 종부세 기본공제가 오늘, 2027년 1월 1일부터 12억원에서 14억원으로 오릅니다.<br>집을 세 주고 다른 곳에 사는 1주택자는 12억원 그대로라, 같은 한 채라도 사느냐 안 사느냐로 세금이 갈립니다.<br>공정시장가액비율 하한도 60%에서 70%로 오르니, 실제 고지서는 6월 1일 기준 공시가격과 시행령 비율을 보고 계산해야 합니다.</p>

  <p>종부세 기본공제가 새해 첫날부터 바뀝니다. 국회는 12월 2일 본회의에서 1세대 1주택자의 종합부동산세 기본공제를 실거주 여부에 따라 다르게 적용하는 종부세법 개정안을 통과시켰습니다. 그 법이 오늘 시행됩니다. 뉴스 제목만 보면 1주택자는 모두 14억원까지 공제받는 것처럼 읽히지만 그렇지 않습니다. <span class="mark">14억원은 그 집에 직접 사는 1주택자의 숫자입니다.</span> 세를 주고 다른 곳에 사는 사람은 지금과 같은 12억원입니다.</p>

  <h3>종부세 14억 공제는 직접 사는 1주택자만 받습니다</h3>
  <div class="chart" data-img="카드뉴스 2번 · 14억은 직접 사는 1주택자만">
    <h3>1주택자 종부세 기본공제, 이렇게 갈린다</h3>
    <h4>직접 산다</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">14억</span>
      <span class="desc">실거주 1주택자 기본공제.</span></div>
    <h4>세 주고 다른 곳에 산다</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12억</span>
      <span class="desc">비거주 1주택자, 지금과 같다.</span></div>
    <h4>불가피한 사유</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">4년</span>
      <span class="desc">취학·근무·질병으로 떠난 기간 인정 한도.</span></div>
    <p class="cap">종부세법 개정안 국회 통과(2026년 12월 2일) 보도 기준입니다. 실거주 인정 요건 세부는 시행령으로 정해집니다.</p>
  </div>
  <p>결론부터 말하면 2억원 늘어난 공제는 실거주 1주택자 몫입니다. 공제는 공시가격에서 빼 주는 금액이라, 공제가 2억원 늘면 세금을 매기는 출발점이 그만큼 위로 올라갑니다. 공시가격 14억원 안쪽의 집에 직접 사는 사람이라면 작년까지 냈던 종부세가 올해부터는 나오지 않을 수 있습니다.</p>
  <p>비거주 1주택자는 사정이 다릅니다. 정부는 처음에 비거주 1주택자 공제를 9억원으로 낮추겠다고 했다가 반발이 커지자 이를 거둬들였고, 국회를 통과한 법은 현행 12억원 유지로 정리됐습니다. 세금이 늘지는 않았지만, 옆집 실거주자와 비교하면 공제 차이가 2억원 생긴 셈입니다. 직장 때문에 집을 세 주고 다른 도시에서 전세로 사는 1주택자가 대표적인 경우입니다.</p>
  <p>가장 크게 달라지는 사람은 공시가격 12억원에서 14억원 사이 집에 직접 사는 1주택자입니다. 공시가격 13억원이라면 작년에는 12억원을 넘는 1억원에 60%를 곱해 과세표준이 6,000만원이었습니다. 올해는 공제 14억원보다 공시가격이 낮아 과세표준이 0원이 됩니다. 같은 집이 세 준 집이라면 1억원에 70%를 곱한 7,000만원이 남습니다.</p>
  <p>떠날 수밖에 없었던 사람을 위한 장치도 들어갔습니다. 취학, 근무, 질병처럼 불가피한 사유로 집을 비운 기간은 거주한 것으로 봐 주는데, 그 한도가 정부안의 3년에서 국회 논의를 거쳐 4년으로 늘었습니다. 어떤 서류로 사유를 인정받는지는 시행령에서 정해지므로 아직 단정하기 어렵습니다.</p>

  <h3>공시가 16억이면 과세표준이 두 배로 갈립니다</h3>
  <div class="chart" data-img="카드뉴스 3번 · 공시가 16억이면 과세표준이 이렇게 갈린다">
    <h3>공시가격 16억원 1주택, 종부세 과세표준</h3>
    <div class="bar"><label>2026년</label>
      <div class="rail"><div class="fill gray" style="width:85.7%">2억4,000만</div></div></div>
    <div class="bar"><label>2027 실거주</label>
      <div class="rail"><div class="fill" style="width:50%">1억4,000만</div></div></div>
    <div class="bar"><label>2027 비거주</label>
      <div class="rail"><div class="fill" style="width:100%">2억8,000만</div></div></div>
    <p class="cap">(공시가격 − 기본공제) × 공정시장가액비율의 단순 계산입니다. 2026년은 60%, 2027년은 법정 하한 70%를 넣었습니다. 막대는 2억8,000만원을 100으로 맞췄습니다.</p>
  </div>
  <p>숫자로 보면 차이가 분명합니다. 공시가격 16억원 집 한 채를 예로 들겠습니다. 작년 방식이라면 16억원에서 12억원을 빼고 공정시장가액비율 60%를 곱해 과세표준이 2억4,000만원입니다. 올해 직접 사는 사람은 14억원을 빼고 70%를 곱해 1억4,000만원이 됩니다. 1억원 줄어듭니다.</p>
  <p>같은 집을 세 주고 있다면 12억원을 빼고 70%를 곱해 2억8,000만원입니다. 공제는 그대로인데 비율이 오르면서 작년보다 4,000만원 늘고, 실거주자와 비교하면 딱 두 배입니다. 세율은 과세표준 구간에 따라 붙으므로 과세표준이 두 배라고 세금이 정확히 두 배가 되는 것은 아니지만, 방향은 분명합니다.</p>
  <p>다만 이 계산은 공정시장가액비율을 법정 하한인 70%로 놓은 가정입니다. 실제로 올해 몇 퍼센트를 적용할지는 시행령으로 정해지고, 공시가격도 3월 열람안과 4월 결정 공시를 거쳐 바뀝니다. 그래서 위 숫자는 내 세금이 아니라 바뀐 구조를 보여 주는 예시로 보면 됩니다.</p>
  <p>공시가격 20억원 집으로 바꿔 보면 차이가 더 벌어집니다. 작년 방식은 8억원에 60%를 곱해 4억8,000만원입니다. 올해 실거주자는 6억원에 70%를 곱해 4억2,000만원, 비거주자는 8억원에 70%를 곱해 5억6,000만원입니다. 실거주자는 작년보다 6,000만원 줄고 비거주자는 8,000만원 늘어, 둘 사이가 1억4,000만원 벌어집니다.</p>

  <h3>종부세 공정시장가액비율 하한, 60%에서 70%로</h3>
  <div class="chart" data-img="카드뉴스 4번 · 공정시장가액비율 하한, 60%에서 70%로">
    <h3>공정시장가액비율 법정 하한</h3>
    <div class="statrow"><span class="big" style="white-space:nowrap">60%</span>
      <span class="desc">지금까지의 하한.</span></div>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">70%</span>
      <span class="desc">개정 뒤 하한, 공제가 늘어도 상쇄될 수 있다.</span></div>
    <p class="cap">종부세법 개정안 보도 기준입니다. 연도별 실제 적용 비율은 시행령으로 정합니다.</p>
  </div>
  <p>공제만 보고 안심하면 안 되는 이유가 이것입니다. 공정시장가액비율은 공시가격에서 공제를 뺀 금액 가운데 실제로 세금을 매기는 비율입니다. 이 비율의 법정 하한이 60%에서 70%로 올라가, 정부가 정할 수 있는 가장 낮은 값이 10%포인트 높아졌습니다. 하한이라는 말은 70% 아래로는 내릴 수 없다는 뜻이지, 올해 꼭 70%를 쓴다는 뜻은 아닙니다. 시행령에서 그보다 높게 정하면 같은 공시가격이라도 과세표준이 더 커집니다.</p>
  <p>그래서 공제가 늘어도 전체 세금이 생각만큼 줄지 않을 수 있다는 분석이 나옵니다. 공시가격이 높을수록 이 효과가 커집니다. 공시가격 30억원 실거주 1주택이라면 공제를 뺀 16억원에 비율이 곱해지는데, 60%면 9억6,000만원이고 70%면 11억2,000만원입니다. 공제 2억원 상향으로 줄어드는 몫을 비율 인상분이 넘어서는 구간입니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 여기서 말하는 14억원은 시세가 아니라 공시가격입니다. 공동주택 공시가격은 보통 실제 거래 가격보다 낮게 매겨지기 때문에, 시세 14억원짜리 집이라고 공제선에 걸리는 것은 아닙니다. 내 집이 기준 근처인지 알려면 부동산공시가격알리미에서 작년 공시가격부터 찾아보는 게 빠릅니다.</p>

  <h3>고지서는 6월 1일 기준으로 나옵니다</h3>
  <div class="chart" data-img="카드뉴스 5번 · 고지서는 6월 1일 기준으로 나온다">
    <h3>올해 종부세 일정</h3>
    <h4>오늘</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1월 1일</span>
      <span class="desc">개정 종부세법 시행.</span></div>
    <h4>과세기준일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">6월 1일</span>
      <span class="desc">이날 누가 어떤 집을 가졌는지로 정한다.</span></div>
    <h4>납부</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월</span>
      <span class="desc">고지서 받고 15일까지 납부.</span></div>
    <p class="cap">종부세 과세기준일(6월 1일)과 납부 기한(12월 1~15일)은 현행 종합부동산세법 기준입니다.</p>
  </div>
  <p>오늘 법이 바뀌었다고 오늘 세금이 바뀌는 것은 아닙니다. 종부세는 매년 6월 1일 기준으로 집을 가진 사람에게 매기고, 고지서는 12월에 나옵니다. 그래서 새 공제가 실제로 반영되는 건 올해 6월 1일 기준으로 계산해 12월에 받는 고지서부터입니다. 작년 12월에 낸 종부세는 옛 기준 그대로입니다.</p>
  <p>이 일정 때문에 6월 1일 전에 무엇을 하느냐가 중요합니다. 세 주던 집에 들어가 살 계획이라면 언제부터 실거주로 인정되는지가 관건인데, 그 기준은 시행령에서 정해집니다. 집을 팔거나 사는 일정도 6월 1일을 넘기느냐에 따라 그해 종부세를 누가 내는지가 갈립니다.</p>
  <p>그 전에 한 번 더 볼 날이 있습니다. 공동주택 공시가격은 매년 3월쯤 열람안이 나오고 소유자 의견을 받은 뒤 4월 말에 결정 공시됩니다. 올해 종부세의 출발점이 되는 숫자라, 열람안이 작년보다 크게 올랐거나 옆 동과 차이가 이상하면 이때 의견을 내야 합니다. 결정 공시 뒤에도 이의신청 기간이 따로 있습니다.</p>
  <p>양도세 쪽은 아직 그대로입니다. 1주택자 장기보유특별공제는 올해 말까지 지금 방식이 유지되고, 2028년부터 거주기간 중심으로 바뀐다고 보도됐습니다. 종부세는 올해부터, 양도세는 내년부터라 순서가 다르니 헷갈리지 않는 게 좋습니다. 올해 안에 집을 팔 계획이라면 장기보유특별공제는 지금 규정대로 계산하면 됩니다.</p>

  <h3>종부세 6월 1일 전에 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 종부세 6월 1일 전에 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="jb01-06-check.png" src="../images/cards/report/jb01-06-check.png" alt="체크포인트 카드 · 1. 실거주 여부, 2. 공시가격 열람, 3. 시행령 비율" loading="lazy" width="1080" height="1080">
    <figcaption>종부세 6월 1일 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>실거주 여부</strong>. 그 집에 직접 사는지, 떠났다면 취학·근무·질병 같은 사유와 기간이 4년 안인지 봅니다.</li>
    <li><strong>공시가격 열람</strong>. 3월 공동주택 공시가격 열람안에서 내 집 가격을 확인하고, 이견이 있으면 의견을 냅니다.</li>
    <li><strong>시행령 비율</strong>. 올해 공정시장가액비율과 실거주 인정 요건이 시행령으로 확정되면 다시 계산합니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>종부세</strong> 실거주 1주택자 기본공제가 오늘부터 14억원으로 오릅니다. 세 주고 다른 곳에 사는 1주택자는 12억원 그대로이고, 공정시장가액비율 하한이 70%로 올라 공시가격이 높을수록 공제 효과가 줄어듭니다. <span class="mark">새 기준은 6월 1일 기준 12월 고지서부터 적용되니, 그 전에 실거주 여부와 공시가격을 확인해 두면 됩니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 세무 자문이 아닙니다. 공제액과 비율은 국회를 통과한 개정안 보도 기준이며, 실거주 인정 요건과 연도별 공정시장가액비율은 시행령으로 정해집니다. 과세표준 예시는 공시가격에서 공제를 빼고 비율을 곱한 단순 계산이며 세액이 아닙니다. 개인별 세액은 국세청 홈택스 종부세 모의계산이나 세무 전문가에게 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 파이낸셜뉴스 종부세법 개정안 본회의 통과(2026-12-02) · 뉴스1 실거주 1주택 종부세 공제 14억 · 헤럴드경제 2027 새해 달라지는 것들 · 아시아경제 새해 바뀌는 것(2026-12-30) · 파이낸셜뉴스 2027 1주택자 세금·대출(2026-12-31)<br>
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
assert abs(12/14*86-73.7)<0.1 and (16-12)*60==240 and (16-14)*70==140 and (16-12)*70==280 and round(240/280*100,1)==85.7 and (30-14)*60==960 and (30-14)*70==1120 and (13-12)*60==60 and (13-12)*70==70 and (20-12)*60==480 and (20-14)*70==420 and (20-12)*70==560 and 560-420==140
KW = "종부세"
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
