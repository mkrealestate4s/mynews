# -*- coding: utf-8 -*-
"""리포트 #142 (2026-11-29 일) 래미안대치팰리스 전세 1년 새 4억. #141을 복제해 교체한다.

메인 검색어: 래미안대치팰리스 전세
요일 종류: 일요일 전월세·실거래 사례(비교형). 래대팰·도곡렉슬 전세 vs 잠실 엘스 매매, 강남 전세가율.
핫이슈 훑기: 잠실 래미안아이파크 줍줍(파이낸셜뉴스 11/28 등) → #133·#139 로 2편, 2주 규칙 제외. 그 밖에 48시간 안 3곳 이상 없음.

수치와 검산
  사건일과 오늘의 간격: 서울경제 래대팰 기사 11/24 · 아시아경제 도곡렉슬 11/24 → 5일. 도곡렉슬 전세 계약 11/14.
  래대팰 84㎡ 전세: 올해 초 18억5,000만원(2건) → 10월 22억5,000만원, +4억(21.6%) (서울경제)
  도곡렉슬 84㎡ 전세 11/14 17억5,000만원, 2022년 10월 최고 18억원 · 매매는 1년 새 3억5,000만원 하락 (아시아경제·서울경제)
  잠실 엘스 84㎡ 매매: 2월 37억원 최고 → 11월 31억원, −6억(16.2%) (서울경제)
  강남구 전세가율(KB) 11월 39.22%, 2025년 6월 39.44% 이후 최고 (아시아경제)
  강남 −0.30 · 서초 −0.31 15주 연속, 송파 −0.42 (부동산원 11/16 기준) · 서울 전세 +0.14%(11/23 기준)
  경기 아파트 전세 매물 1만3,558건, 1년 전보다 28.8% 감소 (아실 11/24, 파이낸셜뉴스 11/25)
  대시보드 세로 (22.5 → 86): 18.5 → 70.7 · 17.5 → 66.9
  카드2 가로 (22.5 → 100): 18.5 → 82.2 · 카드4 가로 (37 → 100): 31 → 83.8
  예시 계산: 18.5억 × 5% = 9,250만원 → 갱신 상한 19억4,250만원, 신규 22.5억과 3억750만원 차이
            30억 × 39.22% = 11억7,660만원

단정하지 않은 것
  · 은마 이주 시점: '내년 상반기 목표'로만 쓴다 · 래대팰 계약이 신규인지 갱신인지: 기사 표현(신규) 그대로
  · 12/3 주간 발표: 관행 기준 예정 · 개별 거래는 실거래가 공개시스템 확인
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-11-28-songpa-seongbuk.html"
SLUG, PRE = "2026-11-29-raedaepal-jeonse", "rdp"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 142, "2026-11-29"
PREV_SLUG = "songpa-seongbuk"
BANNED = ["성북은 올랐다", "spsb"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "래미안대치팰리스 전세, 1년 새 4억 올랐다"
DESC = ("래미안대치팰리스 84㎡ 전세가 올해 초 18억5,000만원에서 10월 22억5,000만원으로 올랐습니다. "
        "같은 기간 잠실 엘스 매매는 6억원 내렸고 강남구 전세가율은 17개월 만에 가장 높아졌습니다. 강남 매매와 전세가 엇갈리는 숫자를 비교했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="래대팰 84㎡ 전세 18억5천 → 22억5천. 잠실 엘스 매매는 37억 → 31억. 강남구 전세가율 39.22%.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">매매는 6억 빠지고,<br>전세는 4억 올랐다</h1>
  <p class="sub"><strong>래미안대치팰리스 전세</strong>(84㎡)가 올해 초 18억5,000만원에서 10월 <strong>22억5,000만원</strong>으로 올랐습니다. 같은 기간 잠실 엘스 84㎡ 매매는 37억원에서 31억원으로 내렸습니다. <span class="mark">강남구 전세가율은 39.22%로 17개월 만에 가장 높아졌습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 래대팰 84㎡</div><div class="kw">전세 +4억</div>
      <p>18억5,000만 → 22억5,000만원, <strong>21.6%</strong>.</p></div>
    <div class="kcard"><div class="hot">도곡렉슬 84㎡</div><div class="kw">17억5천</div>
      <p>전세 <strong>4년 만에 최고</strong> 수준.</p></div>
    <div class="kcard"><div class="hot">잠실 엘스 84㎡</div><div class="kw">매매 −6억</div>
      <p>37억 → 31억원, <strong>9개월</strong> 만.</p></div>
    <div class="kcard"><div class="hot">강남구 전세가율</div><div class="kw">39.22%</div>
      <p><strong>17개월 만에</strong> 가장 높다.</p></div>
  </div>

  <div class="colchart">
    <h3>강남 84㎡ 전세 계약 금액 (억원)</h3>
    <span class="badge">래대팰은 1년 새 4억 올랐다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:70.7%">18.5</div><div class="barv" style="--h:70.7%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">22.5</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:66.9%">17.5</div><div class="barv" style="--h:66.9%"></div></div>
    </div>
    <div class="collbl"><span>래대팰 올해 초</span><span>래대팰 10월</span><span>도곡렉슬 11월</span></div>
    <p class="cap">서울경제·아시아경제(2026년 11월 24일) 보도 기준 신규 전세 계약 금액입니다. 막대 길이는 최댓값 22억5,000만원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: 래미안대치팰리스 전세 1년 새 4억"),
    ("02-raedaepal", "래대팰 84㎡ 전세, 18억5천 → 22억5천"),
    ("03-dogok", "도곡렉슬 전세, 4년 만에 최고"),
    ("04-els", "잠실 엘스 매매는 6억 내렸다"),
    ("05-ratio", "강남구 전세가율 17개월 만에 최고"),
    ("06-check", "강남 전세 구하기 전 3가지"),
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

ARTICLE = '''<article data-tags="래미안대치팰리스 전세,래대팰,대치동전세,도곡렉슬,잠실엘스,강남전세,전세가율,은마이주,강남아파트,서울전세">
  <h2>래미안대치팰리스 전세, 1년 새 4억 올랐다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: 래미안대치팰리스 전세 1년 새 4억"></span>

  <p><strong>3줄 요약</strong><br>래미안대치팰리스 84㎡ 전세가 올해 초 18억5,000만원에서 10월 22억5,000만원으로 4억원 올랐습니다.<br>같은 기간 잠실 엘스 84㎡ 매매는 37억원에서 31억원으로 6억원 내렸고, 도곡렉슬은 매매가 내리는 동안 전세가 4년 만에 최고 수준까지 왔습니다.<br>강남구 전세가율은 39.22%로 17개월 만에 가장 높아졌고, 내년 상반기 은마 이주가 다음 변수로 꼽힙니다.</p>

  <p>래미안대치팰리스 전세가 1년도 안 돼 4억원 올랐습니다. 서울경제 보도에 따르면 강남구 대치동 래미안대치팰리스 84㎡는 10월 22억5,000만원에 신규 전세 계약이 맺어졌습니다. 올해 초 같은 면적 신규 계약 두 건이 18억5,000만원이었으니 21.6% 오른 셈입니다. <span class="mark">같은 강남권에서 매매 가격은 몇 달째 내리고 있다는 점이 이번 숫자를 눈에 띄게 만듭니다.</span></p>

  <h3>래미안대치팰리스 전세 18억5천 → 22억5천, 무엇이 올렸나</h3>
  <div class="chart" data-img="카드뉴스 2번 · 래대팰 84㎡ 전세, 18억5천 → 22억5천">
    <h3>래미안대치팰리스 84㎡ 신규 전세 계약 (억원)</h3>
    <div class="bar"><label>올해 초</label>
      <div class="rail"><div class="fill gray" style="width:82.2%">18.5</div></div></div>
    <div class="bar"><label>10월</label>
      <div class="rail"><div class="fill" style="width:100%">22.5</div></div></div>
    <p class="cap">서울경제(2026년 11월 24일) 보도 기준입니다. 막대 길이는 22억5,000만원을 기준으로 맞췄습니다. 개별 계약은 국토부 실거래가 공개시스템에서 확인할 수 있습니다.</p>
  </div>
  <p>결론부터 말하면 물건이 없어서 오른 전세입니다. 전문가들은 매매 시장에는 매물이 쌓이는데 전세 시장은 매물이 조금 늘어도 절대 물량이 모자란다고 설명했습니다. 대치동은 학군 때문에 아이 학년에 맞춰 들어오려는 수요가 꾸준한 곳이라, 나온 물건이 적으면 가격이 바로 움직입니다.</p>
  <p>여기에 은마아파트 이주가 겹칩니다. 은마(4,424가구)는 내년 상반기 이주를 목표로 사업을 진행하고 있습니다. 4,000가구가 넘는 세입자와 집주인이 한꺼번에 살 곳을 찾으면 걸어서 갈 수 있는 대치동 안쪽 단지부터 전세 문의가 몰립니다. 이주 시점은 아직 목표일 뿐이지만, 시장은 이미 그 수요를 미리 가격에 반영하고 있는 모양새입니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 22억5,000만원은 새로 들어가는 세입자가 맺은 신규 계약 금액입니다. 지금 살고 있는 세입자가 계약갱신청구권을 쓰면 인상률이 5% 이내로 묶입니다. 18억5,000만원 전세라면 최대 9,250만원 올라 19억4,250만원이 상한입니다. 같은 단지, 같은 면적이라도 갱신 계약과 신규 계약이 3억원 넘게 벌어질 수 있다는 뜻입니다. 실거래가 공개시스템에서 전세 기록을 볼 때 계약 구분(신규·갱신)을 함께 봐야 하는 이유입니다.</p>

  <h3>도곡렉슬 전세 17억5천, 매매는 3억5천 내렸다</h3>
  <div class="chart" data-img="카드뉴스 3번 · 도곡렉슬 전세, 4년 만에 최고">
    <h3>도곡렉슬 84㎡ (보도 기준)</h3>
    <h4>11월 14일 신규 전세</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">17억5천</span>
      <span class="desc">약 4년 만에 가장 높은 수준.</span></div>
    <h4>2022년 10월 전세 최고가</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">18억</span>
      <span class="desc">이번 계약과 5,000만원 차이.</span></div>
    <h4>매매 1년 변화</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">−3억5천</span>
      <span class="desc">같은 기간 매매는 내렸다.</span></div>
    <p class="cap">아시아경제·서울경제(2026년 11월 24일) 보도 기준입니다.</p>
  </div>
  <p>옆 동네 도곡동도 같은 그림입니다. 도곡렉슬 84㎡는 11월 14일 17억5,000만원에 신규 전세 계약이 맺어졌습니다. 2022년 10월 최고가 18억원과 5,000만원 차이로, 약 4년 만에 가장 높은 수준입니다. 반면 같은 단지 매매 가격은 1년 사이 3억5,000만원 내렸다고 아시아경제는 전했습니다.</p>
  <p>2022년과 비교하면 의미가 더 분명해집니다. 그때는 금리가 빠르게 오르면서 전세가 최고점을 찍은 뒤 크게 떨어졌습니다. 이번에는 매매가 내리는 와중에 전세만 그 높이로 돌아왔습니다. 집을 사려는 사람은 기다리고, 기다리는 동안 살 집은 전세로 구하면서 전세 수요가 더 늘어나는 흐름입니다.</p>
  <p>두 단지를 나란히 놓으면 같은 84㎡인데 래대팰 10월 전세는 22억5,000만원, 도곡렉슬 11월 전세는 17억5,000만원으로 5억원 차이가 납니다. 같은 강남구 안에서도 학원가와의 거리와 단지 연식에 따라 전세가 이만큼 갈립니다. 대치동 전세를 찾다 예산이 모자란 세입자가 도곡동으로 옮겨 오면 이쪽 전세도 따라 오를 수 있습니다.</p>
  <p>자주 헷갈리는 점이 또 있습니다. 매매 신고가와 달리 전세 최고가는 기사마다 신규 계약만 보기도 하고 갱신 계약을 섞기도 합니다. 그래서 같은 단지라도 보도마다 숫자가 조금씩 다를 수 있고, 이 글의 금액은 모두 신규 계약 기준입니다.</p>

  <h3>잠실 엘스 매매는 9개월 새 6억 내렸다</h3>
  <div class="chart" data-img="카드뉴스 4번 · 잠실 엘스 매매는 6억 내렸다">
    <h3>잠실 엘스 84㎡ 매매 실거래 (억원)</h3>
    <div class="bar"><label>2월 최고가</label>
      <div class="rail"><div class="fill gray" style="width:100%">37</div></div></div>
    <div class="bar"><label>11월</label>
      <div class="rail"><div class="fill" style="width:83.8%">31</div></div></div>
    <p class="cap">서울경제(2026년 11월 24일) 보도 기준입니다. 막대 길이는 37억원을 기준으로 맞췄습니다.</p>
  </div>
  <p>매매 쪽 대표 사례는 송파구 잠실 엘스입니다. 84㎡가 올해 2월 37억원에 거래되며 최고가를 찍었는데, 11월에는 31억원에 손바뀜했습니다. 9개월 만에 6억원, 16.2%가 빠졌습니다. 한국부동산원 11월 셋째 주(16일 기준) 조사에서도 강남 0.30%, 서초 0.31%가 내려 15주 연속 하락했고 송파는 0.42% 내렸습니다.</p>
  <p>매매가 내리는 이유로는 세제 개편 뒤 팔려는 물건이 늘고, 대출 한도와 금리 부담으로 사려는 사람이 줄었다는 분석이 많습니다. 수도권 규제지역에서 시가 25억원을 넘는 아파트는 주택담보대출이 2억원까지만 나옵니다. 31억원짜리 엘스를 사려면 29억원 가까이를 대출 밖에서 마련해야 한다는 얘기입니다. 반면 전세는 집값 전체가 아니라 보증금만 있으면 들어갈 수 있어, 같은 강남이라도 매매와 전세의 문턱이 크게 다릅니다.</p>
  <p>예시로 계산해 보겠습니다. 엘스를 31억원에 사면서 대출 2억원을 받는다면 현금 29억원이 필요합니다. 2월 최고가 37억원 때였다면 35억원이었습니다. 값이 6억원 내려도 29억원을 현금으로 쥔 사람은 많지 않아서, 가격이 내려도 거래가 쉽게 늘지 않는 구조입니다. 같은 돈으로 래대팰 전세 22억5,000만원에 들어가는 쪽을 고르는 사람도 생깁니다.</p>

  <h3>강남구 전세가율 39.22%, 17개월 만에 최고</h3>
  <div class="chart" data-img="카드뉴스 5번 · 강남구 전세가율 17개월 만에 최고">
    <h3>강남구 아파트 전세가율 (KB 기준)</h3>
    <h4>2026년 11월</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">39.22%</span>
      <span class="desc">17개월 만에 가장 높다.</span></div>
    <h4>2025년 6월</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">39.44%</span>
      <span class="desc">이번보다 높았던 마지막 달.</span></div>
    <p class="cap">KB부동산 주택가격동향을 인용한 아시아경제(2026년 11월 24일) 보도 기준입니다.</p>
  </div>
  <p>매매는 내리고 전세는 오르니 매매가 대비 전셋값 비율, 즉 전세가율이 올라갑니다. 강남구 아파트 전세가율은 11월 39.22%로 지난해 6월(39.44%) 이후 가장 높았습니다. 올해 상반기 역대 최저 수준까지 내려갔다가 반등한 것입니다.</p>
  <p>숫자로 감을 잡아 보겠습니다. 30억원 아파트에 전세가율 39.22%를 대면 전세는 약 11억7,660만원입니다. 서울 다른 지역과 비교하면 여전히 낮은 비율이라, 강남 아파트를 전세 끼고 사려면 집값의 60% 넘는 돈이 필요하다는 뜻이기도 합니다. 그래서 전세가율이 올랐다고 바로 매수세가 붙는다고 보기는 어렵습니다.</p>
  <p>전세 부족은 강남만의 일이 아닙니다. 서울 아파트 전셋값은 11월 넷째 주에도 0.14% 올랐고, 부동산 플랫폼 아실 집계로 11월 24일 기준 경기도 아파트 전세 매물은 1만3,558건으로 1년 전보다 28.8% 줄었습니다. 서울에서 밀려나 경기로 가려는 세입자도 물건 찾기가 쉽지 않은 상황입니다.</p>

  <h3>래미안대치팰리스 전세, 다음에 볼 날짜</h3>
  <p>가장 먼저 열릴 숫자는 12월 3일 목요일로 예정된 한국부동산원 주간 동향입니다. 강남3구 매매 하락이 16주째로 이어지는지, 서울 전세 상승폭이 0.14%보다 커지는지를 함께 보면 됩니다. 그다음은 내년 봄입니다. 봄 이사철 수요에 은마 이주 목표 시점이 겹치면 대치·도곡 일대 전세 매물이 더 귀해질 수 있다는 전망이 나옵니다. 다만 이주 시점은 관리처분과 인가 절차에 따라 밀릴 수 있어, 확정된 날짜로 보면 안 됩니다.</p>
  <p>누가 영향을 받는지 보면, 내년 상반기에 대치·도곡에서 전세 만기를 맞는 세입자가 가장 먼저입니다. 갱신청구권을 아직 쓰지 않았다면 5% 상한으로 한 번 더 살 수 있는지부터 따져 보는 편이 낫습니다. 반대로 갱신청구권을 이미 썼다면 신규 시세를 그대로 맞닥뜨리게 되므로, 만기 6개월 전부터 주변 단지 신규 계약 금액을 살펴 두는 것이 좋습니다.</p>

  <h3>강남 전세 구하기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · 강남 전세 구하기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="rdp-06-check.png" src="../images/cards/report/rdp-06-check.png" alt="체크포인트 카드 · 1. 신규와 갱신은 다르다, 2. 갱신청구권 남았나, 3. 은마 이주 일정" loading="lazy" width="1080" height="1080">
    <figcaption>강남 전세를 구하기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>신규와 갱신은 다르다</strong>. 실거래가 공개시스템 전세 기록은 계약 구분을 같이 봐야 실제 시세가 보입니다.</li>
    <li><strong>갱신청구권 남았나</strong>. 한 번 쓸 수 있고 인상률은 5% 이내입니다. 18억5,000만원이면 상한 19억4,250만원입니다.</li>
    <li><strong>은마 이주 일정</strong>. 내년 상반기는 목표 시점입니다. 조합과 강남구청 공지로 실제 날짜를 확인하십시오.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>래미안대치팰리스 전세</strong>는 84㎡ 기준 올해 초 18억5,000만원에서 10월 22억5,000만원으로 4억원 올랐고, 도곡렉슬 전세도 4년 만에 최고 수준에 닿았습니다. 같은 기간 잠실 엘스 매매는 6억원 내렸습니다. <span class="mark">강남은 사려는 사람은 기다리고 살 집은 전세로 구하는 흐름이 이어지면서, 전세가율이 17개월 만에 가장 높아졌습니다.</span> 은마 이주와 봄 이사철이 겹치는 내년 상반기가 다음 고비입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 계약 금액은 언론 보도 기준이며 개별 거래는 국토부 실거래가 공개시스템에서 확인할 수 있습니다. 은마 이주 시점은 목표이며 확정되지 않았습니다. 12월 3일 발표일은 관행 기준 예정일입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 서울경제 래미안대치팰리스 전세·강남 매매 전세 엇박자(2026-11-24) · 아시아경제 도곡렉슬·강남 전세가율(2026-11-24, KB부동산 인용) · 한국부동산원 주간 아파트가격 동향(2026-11-16·23 기준) · 파이낸셜뉴스 경기 전세 매물(2026-11-25, 아실 인용)<br>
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
for v, h in ((18.5, 70.7), (17.5, 66.9)):
    assert round(v / 22.5 * 86, 1) == h
assert round(18.5 / 22.5 * 100, 1) == 82.2 and round(31 / 37 * 100, 1) == 83.8
assert round(4 / 18.5 * 100, 1) == 21.6 and round(6 / 37 * 100, 1) == 16.2
assert 18.5e8 * 0.05 == 9250e4 and round(30e8 * 0.3922) == 1176600000
KW = "래미안대치팰리스 전세"
art0 = out[out.index("<article "):out.index("</article>")]
assert TITLE.startswith(KW)
assert sum(1 for h in re.findall(r"<h3>(.*?)</h3>", art0) if KW in h) >= 2
assert KW in re.sub(r"<[^>]+>", "", art0.split("<p>", 2)[2].split("</p>", 1)[0])[:40]
assert art0.split('data-tags="', 1)[1].startswith(KW)
slots = (art0.count('class="chart"') + art0.count('class="colchart"') + art0.count("<figure") + art0.count('class="imgslot"'))
assert slots == 6, slots
nums = sorted(int(m) for m in re.findall(r'data-img="카드뉴스 (\d+)번', art0))
assert nums == [1, 2, 3, 4, 5, 6], nums
DST.write_text(out, encoding="utf-8")
print(f"{DST.name} · img {out.count('<img')} · 줄표 0")
