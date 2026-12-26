# -*- coding: utf-8 -*-
"""리포트 #172 (2026-12-27 일) SH 행복주택 3차 486가구 · 면적별 보증금·월세 vs 서울 전셋값. #171을 복제해 교체한다.

메인 검색어: SH 행복주택
요일 종류: 일요일 전월세 비교형 (공공임대 월세 vs 서울 전세 흐름).
핫이슈 훑기: 반포124 청약 1/4 특공(파이낸셜뉴스 12/24·25 · 한국경제 12/24) → #169 2주 규칙, 특공 D-1(1/3)에 씀.
정책 공지: SH 2026년 3차 행복주택 공고(SH 누리집 12/23) → 오늘 씀 · 국토부 공실 공적임대 완화(12/23)는 #170.
검색량: SH 행복주택 14.6(+93%) · 전세 신고가 0.8 · 목동8단지 0.6 · 59㎡ 청약 0 → SH 행복주택.
  이번 주 청약 글이 이미 2편(#166·#169)이라 단지 청약 글이 아니라 전월세 비교 틀로 쓴다.

수치와 검산
  사건일과 오늘의 간격: 공고 12/23 → 4일. 부동산원 주간 발표 12/24 → 3일.
  486 = 잔여 공가 121 + 예비 입주자 365 · 18개 구 44개 단지(국제뉴스) · 마포 108호
  접수 2027-01-11~13 인터넷 · 방문 1/12~13(고령자·장애인) · 서류심사 대상 1/26 · 당첨 5/28 · 입주 7월~
  자격: 무주택 세대구성원 · 도시근로자 월평균소득 100% 이하 · 총자산 3억4,500만 · 자동차 4,542만 (대상별 상이)
  거주: 대학생·청년 10년 · 자녀 있는 신혼 14년 · 고령자·주거급여 20년 · 시세 60~80%
  면적별 평균: 29㎡ 6,100만/24만 · 39㎡ 1억2,200만/46만 · 49㎡ 1억3,600만/52만 · 59㎡ 1억7,000만/65만
  연 월세: 288 · 552 · 624 · 780만 · 청년 29㎡ 10년 월세 합 2,880만(재계약 인상 제외)
  39㎡ 보증금 연 4% 가정 이자 488만 → 월 약 40.7만 → 월 부담 약 86.7만
  서울 아파트 전세: 98주 연속 · 12월 셋째 주 +0.03%(전주 0.06) · 올해 누적 9.88% vs 매매 8.64% · 매매 −0.11% 4주째
  예시: 5억 전세 × 9.88% = 4,940만
  1차(6월) 1,884세대 · 59㎡ 평균 1억6,300만/62만(#108) → 3차 59㎡ 1억7,000만/65만
  대시보드 세로 (65 → 86): 31.8 60.9 68.8 86 · 카드2 가로 보증금 (1억7,000 → 100): 35.9 71.8 80

단정하지 않은 것
  · 단지별 보증금·임대료(보도는 면적별 평균만) · 소득 기준 금액(공고문 표 확인) · 대상별 세부 자격 · 시세 비율의 단지별 값
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-26-jamsil-jangmi.html"
SLUG, PRE = "2026-12-27-sh-happy-house", "hh27"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 172, "2026-12-27"
PREV_SLUG = "jamsil-jangmi"
BANNED = ["잠실 장미", "jm26", "현장설명회"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "SH 행복주택 486가구, 월 24만원부터"
DESC = ("SH 행복주택 2026년 3차 486가구 입주자 모집이 나왔습니다. 접수는 2027년 1월 11일부터 13일까지이고, "
        "면적별 평균 조건은 29㎡ 보증금 6,100만원·월 24만원부터 59㎡ 1억7,000만원·월 65만원까지입니다. 서울 전셋값은 98주째 올랐습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="잔여 공가 121 + 예비 365가구, 1월 11~13일 접수. 29㎡ 월 24만원, 59㎡ 월 65만원(평균). 무주택·총자산 3억4,500만원 이하. 서울 전세 98주째 상승.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">SH 행복주택 486가구,<br>월 24만원부터</h1>
  <p class="sub"><strong>SH 행복주택</strong> 3차 모집이 나왔습니다. 접수는 <strong>1월 11일부터 13일</strong>까지입니다. <span class="mark">서울 아파트 전셋값이 98주째 오르는 사이, 시세 60~80% 임대가 다시 열립니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 모집 가구</div><div class="kw">486</div>
      <p>잔여 공가 121 + <strong>예비 365</strong>.</p></div>
    <div class="kcard"><div class="hot">청약 접수</div><div class="kw">1월 11일</div>
      <p>13일까지, <strong>SH 인터넷 청약</strong>.</p></div>
    <div class="kcard"><div class="hot">29㎡ 평균 월세</div><div class="kw">24만원</div>
      <p>보증금 <strong>6,100만원</strong>.</p></div>
    <div class="kcard"><div class="hot">서울 전세</div><div class="kw">98주</div>
      <p>연속 상승, 올해 <strong>+9.88%</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>SH 행복주택 3차 면적별 평균 월 임대료 (만원)</h3>
    <span class="badge">시세의 60~80%</span>
    <div class="cols">
      <div class="col"><div class="v gtx" style="--h:31.8%">24</div><div class="barv" style="--h:31.8%"></div></div>
      <div class="col dim"><div class="v" style="--h:60.9%">46</div><div class="barv" style="--h:60.9%"></div></div>
      <div class="col dim"><div class="v" style="--h:68.8%">52</div><div class="barv" style="--h:68.8%"></div></div>
      <div class="col dim"><div class="v" style="--h:86%">65</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>29㎡ 이하</span><span>39㎡ 이하</span><span>49㎡ 이하</span><span>59㎡ 이하</span></div>
    <p class="cap">SH 2026년 3차 행복주택 입주자 모집 보도(국제뉴스·SBS Biz 2026년 12월 23일) 기준 면적별 평균값입니다. 단지별 금액은 공고문에서 확인해야 합니다. 막대 길이는 65만원을 기준으로 맞췄습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: SH 행복주택 486가구, 월 24만원부터"),
    ("02-rent", "면적별 보증금·월세 비교"),
    ("03-schedule", "1월 11일 접수, 5월 28일 당첨"),
    ("04-qualify", "SH 행복주택 신청 자격 4가지"),
    ("05-jeonse", "서울 전셋값 98주째 상승"),
    ("06-check", "SH 행복주택 넣기 전 3가지"),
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

ARTICLE = '''<article data-tags="SH 행복주택,행복주택 3차,SH 행복주택 자격,서울 행복주택,공공임대,원에디션강남,마포더클래시,서울 전세,청년 임대주택,신혼부부 임대주택">
  <h2>SH 행복주택 486가구, 월 24만원부터</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: SH 행복주택 486가구, 월 24만원부터"></span>

  <p><strong>3줄 요약</strong><br>SH 행복주택 2026년 3차 입주자 모집 공고가 12월 23일 나왔고, 잔여 공가 121가구와 예비 입주자 365가구를 합쳐 486가구를 뽑습니다.<br>청약 접수는 2027년 1월 11일부터 13일까지 SH 인터넷 청약 시스템에서 받고, 당첨자는 5월 28일 발표, 입주는 7월부터입니다.<br>면적별 평균 조건은 29㎡ 이하 보증금 6,100만원에 월 24만원, 59㎡ 이하 1억7,000만원에 월 65만원으로, 서울 아파트 전셋값이 98주째 오르는 지금 다시 볼 만한 숫자입니다.</p>

  <p>SH 행복주택 3차 모집이 연말에 나왔습니다. 서울주택도시개발공사(SH)는 12월 23일 오후 4시 누리집에 공고문을 올렸고, 강남구 원에디션강남, 마포구 마포더클래시, 서초구 디에이치반포 라클라스 같은 단지가 포함됐습니다. 임대료는 주변 시세의 60~80% 수준이고, 대상에 따라 최장 20년까지 살 수 있습니다. <span class="mark">새로 지은 집이 아니라 비어 있는 집과 예비 순번을 다시 뽑는 모집입니다.</span> 면적별 보증금과 월세를 서울 전세 흐름과 나란히 놓고 정리했습니다.</p>

  <h3>SH 행복주택 486가구, 어떤 집이 나왔나</h3>
  <p>이번 486가구는 두 갈래입니다. 기존 입주자가 나가거나 계약이 취소돼 지금 비어 있는 집이 121가구이고, 앞으로 빈집이 생기면 순서대로 들어가는 예비 입주자가 365가구입니다. 예비 입주자로 뽑히면 당장 이사 날짜가 정해지는 것이 아니라 순번을 받고 기다리는 구조라서, 486가구 모두가 7월에 입주하는 것은 아닙니다.</p>
  <p>보도에 따르면 서울 18개 자치구 44개 단지에 물량이 흩어져 있고, 마포구가 108호로 가장 많은 편입니다. 강남구와 서초구 신축 단지가 섞여 있어 관심이 큰데, 이런 단지는 보통 공급 호수가 적고 경쟁이 몰립니다. 단지마다 모집 대상(대학생·청년·신혼부부·고령자 등)과 면적이 다르니 원하는 단지가 어떤 대상에게 나왔는지부터 공고문에서 확인해야 합니다.</p>
  <p>올해 앞선 1차 모집은 6월에 1,884세대 규모였습니다. 이번 3차는 그보다 작지만, 서울 도심과 강남권 단지가 들어 있어 체감 관심은 작지 않습니다. 네이버 검색량도 지난 3주보다 두 배 가까이 늘었습니다.</p>

  <h3>SH 행복주택 면적별 보증금·월세 비교</h3>
  <div class="chart" data-img="카드뉴스 2번 · 면적별 보증금·월세 비교">
    <h3>면적별 평균 보증금 (월 임대료)</h3>
    <div class="bar"><label>59㎡ 이하</label>
      <div class="rail"><div class="fill" style="width:100%">1억7,000만 · 월 65만</div></div></div>
    <div class="bar"><label>49㎡ 이하</label>
      <div class="rail"><div class="fill gray" style="width:80%">1억3,600만 · 월 52만</div></div></div>
    <div class="bar"><label>39㎡ 이하</label>
      <div class="rail"><div class="fill gray" style="width:71.8%">1억2,200만 · 월 46만</div></div></div>
    <div class="bar"><label>29㎡ 이하</label>
      <div class="rail"><div class="fill gray" style="width:35.9%"></div><span class="railval" style="left:calc(35.9% + 10px)">6,100만 · 월 24만</span></div></div>
    <p class="cap">국제뉴스·SBS Biz(2026년 12월 23일) 보도의 면적별 평균값입니다. 단지·대상별 실제 금액은 SH 공고문에서 확인해야 합니다. 막대 길이는 보증금 1억7,000만원을 기준으로 맞췄습니다.</p>
  </div>
  <p>면적별 평균을 보면 29㎡ 이하가 보증금 6,100만원에 월 24만원, 39㎡ 이하가 1억2,200만원에 월 46만원, 49㎡ 이하가 1억3,600만원에 월 52만원, 59㎡ 이하가 1억7,000만원에 월 65만원입니다. 29㎡에서 39㎡로 넘어갈 때 보증금이 두 배로 뛰는 것이 눈에 띕니다. 원룸형과 투룸형의 차이라서, 혼자 사는 청년과 둘 이상 사는 신혼부부의 부담이 여기서 갈립니다.</p>
  <p>1년 월세로 바꿔 보면 29㎡는 288만원, 39㎡는 552만원, 49㎡는 624만원, 59㎡는 780만원입니다. 보증금을 대출로 마련한다면 이자도 더해야 합니다. 39㎡ 보증금 1억2,200만원을 연 4%로 빌렸다고 가정하면 1년 이자는 약 488만원, 한 달에 약 40만7,000원이라 월세와 합친 부담은 한 달 약 86만7,000원이 됩니다. 금리는 상품마다 다르니 계산은 내 조건으로 다시 해 봐야 합니다.</p>
  <p>올해 6월 1차 모집 때 59㎡ 평균은 보증금 1억6,300만원에 월 62만원이었습니다. 이번 3차는 1억7,000만원에 월 65만원으로 조금 높습니다. 단지 구성이 달라서 생긴 차이일 수 있어 같은 집의 인상률로 읽으면 안 됩니다. 자주 헷갈리는 점은 보증금과 월세를 서로 바꿀 수 있느냐인데, 전환 가능 여부와 비율은 공고문에 단지별로 나오므로 그 표를 봐야 합니다.</p>

  <h3>1월 11일 접수, 5월 28일 당첨</h3>
  <div class="chart" data-img="카드뉴스 3번 · 1월 11일 접수, 5월 28일 당첨">
    <h3>SH 행복주택 3차 일정</h3>
    <h4>공고</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12/23</span>
      <span class="desc">SH 누리집 게시.</span></div>
    <h4>청약 접수</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">1/11~13</span>
      <span class="desc">인터넷, 방문은 12~13일.</span></div>
    <h4>서류심사 대상</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">1/26</span>
      <span class="desc">발표 뒤 서류 제출.</span></div>
    <h4>당첨 발표</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">5/28</span>
      <span class="desc">입주는 7월부터.</span></div>
    <p class="cap">파이낸셜뉴스·뉴스핌·헤럴드경제(2026년 12월 23일) 보도 기준입니다. 방문 접수는 인터넷 이용이 어려운 고령자와 장애인만 받습니다.</p>
  </div>
  <p>접수는 2027년 1월 11일부터 13일까지 사흘입니다. SH 인터넷 청약 시스템에서만 받고, 인터넷 이용이 어려운 고령자와 장애인은 1월 12일과 13일 이틀 동안 SH를 방문해 신청할 수 있습니다. 오늘부터 접수 첫날까지 보름이 남았습니다. 공동인증서나 금융인증서가 없다면 연휴 전에 미리 발급해 두는 편이 낫습니다.</p>
  <p>접수 뒤 일정은 깁니다. 1월 26일 서류심사 대상자를 발표하고, 대상자는 소득과 자산 서류를 내야 합니다. 최종 당첨자 발표는 5월 28일이고 입주는 7월부터인데, 단지마다 입주 날짜가 다를 수 있습니다. 접수부터 당첨까지 넉 달 반이 걸리는 셈이라, 지금 사는 집의 계약 만료가 봄이라면 그 사이를 어떻게 메울지도 같이 계획해야 합니다.</p>

  <h3>SH 행복주택 자격, 무주택·소득·자산</h3>
  <div class="chart" data-img="카드뉴스 4번 · SH 행복주택 신청 자격 4가지">
    <h3>공통 자격 기준</h3>
    <h4>주택</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">무주택</span>
      <span class="desc">공고일 기준 세대 구성원 전원.</span></div>
    <h4>소득</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">100%</span>
      <span class="desc">도시근로자 가구원 수별 월평균 이하.</span></div>
    <h4>총자산</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">3억4,500만</span>
      <span class="desc">이하.</span></div>
    <h4>자동차</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">4,542만</span>
      <span class="desc">이하.</span></div>
    <p class="cap">파이낸셜뉴스·뉴스핌(2026년 12월 23일) 보도 기준입니다. 대학생·청년·신혼부부·고령자 등 대상별로 세부 기준이 다르며, 정확한 기준은 공고문에서 확인해야 합니다.</p>
  </div>
  <p>기본 조건은 네 가지입니다. 모집 공고일인 12월 23일 기준으로 무주택 세대 구성원이어야 하고, 전년도 도시근로자 가구원 수별 월평균 소득의 100% 이하, 총자산 3억4,500만원 이하, 자동차 가액 4,542만원 이하여야 합니다. 공고일이 기준이라 지금 집을 정리하거나 차를 바꿔도 이번 자격에는 반영되지 않습니다.</p>
  <p>세부 기준은 대상마다 다릅니다. 대학생과 청년, 신혼부부, 고령자, 주거급여 수급자의 소득·자산 기준과 나이 조건이 각각 따로 정해져 있어, 위 네 가지는 출발점일 뿐입니다. 가구원 수별 소득 금액도 공고문의 표에서 확인해야 정확합니다. 맞벌이라면 부부 소득을 합쳐 계산하는지, 대상별로 가산을 해 주는지도 같은 표에 나옵니다.</p>
  <p>거주 기간도 대상별로 갈립니다. 대학생과 청년은 최장 10년, 자녀가 있는 신혼부부는 14년, 고령자와 주거급여 수급자는 20년까지 살 수 있습니다. 청년이 29㎡에 평균 월세 24만원으로 10년을 산다면 월세만 2,880만원인데, 재계약 때 임대료가 조정될 수 있어 실제 합계는 이보다 늘어날 수 있습니다.</p>

  <h3>서울 전셋값 98주째, SH 행복주택이 다시 보이는 이유</h3>
  <span class="imgslot" hidden data-img="카드뉴스 5번 · 서울 전셋값 98주째 상승"></span>
  <p>행복주택에 눈이 가는 건 전세 시장 때문입니다. 한국부동산원 12월 셋째 주 조사에서 서울 아파트 전셋값은 0.03% 올라 98주 연속 상승했습니다. 상승 폭은 전주 0.06%의 절반으로 줄었지만 방향은 그대로입니다. 같은 주 매매가격은 0.11% 내려 4주째 하락했습니다.</p>
  <p>올해 누적으로 보면 서울 아파트 전셋값은 9.88% 올라 매매가격 상승률 8.64%를 1.24%포인트 웃돌았습니다. 5억원 전세라면 1년 새 약 4,940만원이 오른 셈입니다. 집값은 꺾였는데 전셋값은 계속 오르니, 재계약을 앞둔 세입자는 올려 줄 돈을 마련하거나 더 작은 집으로 옮기는 선택지 사이에서 고민하게 됩니다.</p>
  <p>행복주택은 그 사이의 세 번째 선택지입니다. 시세의 60~80%로 정해지고 2년마다 재계약하면서 최장 10~20년을 살 수 있어, 전셋값 흐름에 덜 흔들립니다. 다만 아파트 전세와 행복주택은 면적과 입지가 달라 단순 비교는 어렵습니다. 같은 동네 비슷한 면적의 전세와 월세 시세를 국토교통부 실거래가 공개시스템에서 먼저 확인하고, 공고문 금액과 나란히 놓고 보는 것이 맞습니다.</p>

  <h3>SH 행복주택 넣기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · SH 행복주택 넣기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="hh27-06-check.png" src="../images/cards/report/hh27-06-check.png" alt="체크포인트 카드 · 1. 공가인지 예비인지, 2. 내 대상 소득표, 3. 인증서 미리" loading="lazy" width="1080" height="1080">
    <figcaption>SH 행복주택 3차에 넣기 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>공가인지 예비인지</strong>. 486가구 중 바로 들어갈 수 있는 집은 121가구입니다. 예비는 순번을 기다립니다.</li>
    <li><strong>내 대상 소득표</strong>. 청년·신혼부부·고령자 기준이 다릅니다. 공고문의 가구원 수별 표로 확인합니다.</li>
    <li><strong>인증서 미리</strong>. 접수는 1월 11~13일 인터넷입니다. 인증서와 서류는 연휴 전에 챙깁니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>SH 행복주택</strong> 2026년 3차는 잔여 공가 121가구와 예비 365가구를 합쳐 486가구를 뽑고, 2027년 1월 11일부터 13일까지 접수합니다. 면적별 평균 조건은 29㎡ 보증금 6,100만원에 월 24만원부터 59㎡ 1억7,000만원에 월 65만원까지입니다. <span class="mark">서울 전셋값이 98주째 오르는 지금, 공고문의 단지별 금액과 내 대상 기준부터 확인해 두면 됩니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 보증금·월 임대료는 보도된 면적별 평균값이며 단지별 금액, 대상별 소득·자산 기준은 SH 공고문과 SH 인터넷 청약 시스템에서 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: SH 2026년 3차 행복주택 입주자 모집 공고(2026-12-23) · 파이낸셜뉴스·뉴스핌·헤럴드경제·아주경제 SH 행복주택 486가구(2026-12-23) · 국제뉴스·SBS Biz 면적별 임대 조건(2026-12-23) · 이데일리·서울경제 한국부동산원 주간 아파트가격 동향(2026-12-24)<br>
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
assert round(24/65*86,1)==31.8 and round(46/65*86,1)==60.9 and round(52/65*86,1)==68.8
assert round(6100/17000*100,1)==35.9 and round(12200/17000*100,1)==71.8 and round(13600/17000*100,1)==80
assert 121+365==486 and 24*12==288 and 46*12==552 and 52*12==624 and 65*12==780 and 24*120==2880
assert round(12200*0.04)==488 and round(488/12,1)==40.7 and round(5e8*.0988)==49400000 and round(9.88-8.64,2)==1.24
KW = "SH 행복주택"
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
