# -*- coding: utf-8 -*-
"""리포트 #174 (2026-12-29 화) GTX-A 삼성역 철근 누락 보강 결정 · 무정차 전 구간 연결. #173을 복제해 교체한다.

메인 검색어: GTX
요일 종류: 화요일 재건축 해설형 대신 교통 노선 해설형 (검색량 규칙이 요일 표보다 먼저).
핫이슈 훑기: 새 줍줍·로또 없음 · 용산 강변강서 재건축 HDC 선정(12/27 총회, 아시아경제·한국경제·헤럴드경제·뉴스1 12/28) → 211가구 소규모, 검색량 밖이라 제외.
정책 공지: LH 영구임대 예비입주자·통합공공임대 공고(LH청약플러스 12/28) → 다음 월요일 묶음 섹션 후보.
검색량: 디에이치 반포124 186 · 신생아 특례대출 107.8 · 디딤돌대출 79.1 · GTX 69.5 · 미리내집 58.3 · 전세대출 51.5
  → 반포124·미리내집은 1/3 D-1, 신생아 특례대출은 #173(어제), 디딤돌대출은 1주일 안 새 사실 확인 못 함.
  GTX(디딤돌의 0.88배, 1.5배 안) 선택. 새 사실: 12/21 정부합동점검 결과·기둥 80개 보강 결정, 2027년 5~6월 무정차 전 구간 연결.
  표현별: GTX-A 6.8 · GTX 삼성역 3.7 · GTX-D 3.6 · GTX-C 3.5 → 묶음 대표 'GTX' 가 메인.

수치와 검산
  사건일과 오늘의 간격: 정부합동점검 결과 발표 12/21 → 8일. 보강·무정차 연결 2027년 5~6월(보도).
  기둥 80개 · 필요한 철근의 절반만 시공 · 도면 축척 80분의 1(철근 2개가 점 하나)
  보강: 기존 철근 대비 200% 이상 강화한 강판(서울시 5월 방안 보도)
  지금 운행: 운정중앙~서울역 · 수서~동탄 두 구간
  손실보전금 약 1,500억원 구상권(전기신문 보도) · 보강 공사비 현대건설 부담(보도)
  현대건설 2025년 11월 자체 점검 중 발견·자진 보고(서울시 5월 설명자료)
  정차 포함 완전 개통 당초 2028년 10월 목표 → 늦어질 전망(경향신문: 2028년 말)
  대시보드 세로 (200 → 86): 43 21.5 86 · 카드3 가로 (200 → 100): 50 25 100

단정하지 않은 것
  · 무정차 연결 정확한 날짜(보도마다 4월 공사 완료·5~6월 연결) · 정차 개통 새 날짜 · 구상권 금액 확정 여부 · 행정처분 결과 · GTX-C 착공일
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-28-newborn-loan.html"
SLUG, PRE = "2026-12-29-gtx-a-samsung", "gx29"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 174, "2026-12-29"
PREV_SLUG = "newborn-loan"
BANNED = ["신생아", "nb28", "디딤돌", "순자산"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "GTX 삼성역, 내년 5월엔 서지 않고 지나갑니다"
DESC = ("GTX-A 삼성역 기둥 80개에서 철근이 절반만 들어간 사실이 확인돼 정부가 12월 21일 전부 보강하기로 했습니다. "
        "운정~동탄 전 구간은 내년 5~6월 삼성역을 무정차로 지나는 방식으로 먼저 잇고, 삼성역 정차 개통은 당초 2028년 10월보다 늦어질 전망입니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="GTX-A 삼성역 기둥 80개 전부 보강. 내년 5~6월 무정차로 운정~동탄 연결, 삼성역 정차는 2028년 10월보다 늦어질 전망. 손실보전금 약 1,500억원은 서울시에 구상권.">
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
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">GTX 삼성역,<br>내년 5월엔 서지 않고 지나갑니다</h1>
  <p class="sub"><strong>GTX-A</strong> 삼성역 기둥 80개를 <strong>전부 보강</strong>합니다. <span class="mark">전 구간은 내년 5~6월 먼저 잇고, 삼성역 정차는 그 뒤입니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 보강 기둥</div><div class="kw">80개</div>
      <p>삼성역 구간 <strong>전부</strong> 보강.</p></div>
    <div class="kcard"><div class="hot">실제 들어간 철근</div><div class="kw">절반</div>
      <p>도면 축척 <strong>80분의 1</strong> 오독.</p></div>
    <div class="kcard"><div class="hot">전 구간 연결</div><div class="kw">내년 5~6월</div>
      <p>삼성역은 <strong>무정차</strong> 통과.</p></div>
    <div class="kcard"><div class="hot">손실보전금</div><div class="kw">약 1,500억</div>
      <p>서울시에 <strong>구상권</strong> 청구 방침.</p></div>
  </div>

  <div class="colchart">
    <h3>GTX-A 삼성역 기둥 철근 (설계 = 100)</h3>
    <span class="badge">2026년 12월 21일 정부합동점검</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:43%">100</div><div class="barv" style="--h:43%"></div></div>
      <div class="col dim"><div class="v" style="--h:21.5%">50</div><div class="barv" style="--h:21.5%"></div></div>
      <div class="col"><div class="v gtx" style="--h:86%">200+</div><div class="barv" style="--h:86%"></div></div>
    </div>
    <div class="collbl"><span>설계</span><span>실제 시공</span><span>보강 강판</span></div>
    <p class="cap">정부합동점검 결과(2026년 12월 21일, 뉴시스 보도)에서 필요한 철근의 절반만 시공된 것으로 확인됐습니다. 보강 강판은 서울시가 5월 밝힌 방안(기존 철근 대비 200% 이상) 기준입니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: GTX 삼성역, 내년 5월엔 서지 않고 지나갑니다"),
    ("02-when", "GTX-A 전 구간, 이렇게 이어진다"),
    ("03-rebar", "철근이 절반만 들어갔다"),
    ("04-now", "지금은 두 구간, 내년엔 한 줄"),
    ("05-money", "늦어진 값은 누가 내나"),
    ("06-check", "GTX-A 이용 전 확인할 3가지"),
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

ARTICLE = '''<article data-tags="GTX,GTX-A,GTX 삼성역,삼성역 무정차,GTX-A 전 구간 개통,철근 누락,영동대로 복합환승센터,운정중앙역,동탄역,수서역">
  <h2>GTX 삼성역, 내년 5월엔 서지 않고 지나갑니다</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: GTX 삼성역, 내년 5월엔 서지 않고 지나갑니다"></span>

  <p><strong>3줄 요약</strong><br>GTX-A 삼성역 구간 기둥 80개에 철근이 필요한 양의 절반만 들어간 것으로 확인돼, 정부가 12월 21일 기둥 전부를 보강하기로 했습니다.<br>파주 운정에서 화성 동탄까지 전 구간은 내년 5~6월쯤 삼성역을 서지 않고 지나가는 방식으로 먼저 잇는다는 계획입니다.<br>삼성역에 실제로 서는 개통은 당초 목표였던 2028년 10월보다 늦어질 전망이라, 삼성역 이용을 기대한 사람은 일정을 다시 잡아야 합니다.</p>

  <p>GTX 삼성역 문제의 결론이 나왔습니다. 국토교통부와 행정안전부, 국가철도공단은 12월 21일 GTX-A 삼성역 시공 오류에 대한 정부합동점검 결과를 내놓고, 문제가 된 기둥 80개를 철거하지 않고 전부 보강하기로 했습니다. 설계와 시공, 감리 모든 단계에서 잘못이 있었다는 판단도 함께 나왔습니다. <span class="mark">개통이 아예 멈추는 건 아니지만, 삼성역에 서는 날은 더 뒤로 갑니다.</span> 무엇이 확정이고 무엇이 아직인지 나눠 정리했습니다.</p>

  <h3>GTX-A 전 구간, 언제 이어지나요?</h3>
  <div class="chart" data-img="카드뉴스 2번 · GTX-A 전 구간, 이렇게 이어진다">
    <h3>GTX-A 삼성역 일정</h3>
    <h4>2025년 11월</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">발견</span>
      <span class="desc">시공사 자체 점검 중 철근 누락 확인, 자진 보고.</span></div>
    <h4>2026년 12월 21일</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">보강 결정</span>
      <span class="desc">정부합동점검 결과, 기둥 80개 전부 보강.</span></div>
    <h4>2027년 5~6월</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">연결</span>
      <span class="desc">삼성역 무정차로 운정~동탄 전 구간.</span></div>
    <h4>2028년 10월 이후</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">정차</span>
      <span class="desc">삼성역 정차 개통, 당초 목표보다 늦어질 전망.</span></div>
    <p class="cap">서울시 설명자료(2026년 5월), 정부합동점검 결과 보도(뉴시스·경향신문·서울신문 2026년 12월 21~22일) 기준입니다. 연결 시기는 보도마다 4월 공사 완료, 5~6월 연결로 조금씩 다릅니다.</p>
  </div>
  <p>전 구간 연결은 내년 상반기, 삼성역 정차는 그보다 한참 뒤입니다. 정부는 보강 공사를 하면서 열차가 삼성역을 서지 않고 지나가게 해 파주 운정역부터 화성 동탄역까지 한 줄로 잇겠다는 방향을 밝혔습니다. 보강 공사는 내년 4월까지 마치고, 무정차 연결은 5~6월쯤이 될 거라는 보도가 이어졌습니다.</p>
  <p>삼성역에 실제로 서는 완전 개통은 원래 2028년 10월이 목표였습니다. 이번 보강으로 이 일정은 늦어질 수밖에 없다는 게 대체적인 전망이고, 2028년 말로 밀릴 거라는 보도도 있습니다. 다만 새 개통 날짜를 정부가 공식으로 밝힌 것은 아직 없습니다. 삼성역은 위로 영동대로 복합환승센터가 함께 지어지는 구간이라, 역사만 따로 먼저 끝내기 어려운 사정도 있습니다.</p>
  <p>자주 헷갈리는 점 하나. 무정차 연결이 되면 운정에서 동탄까지 갈아타지 않고 갈 수는 있지만, 삼성역에서 타고 내릴 수는 없습니다. 강남 삼성동이 목적지인 사람에게는 그때까지 달라지는 게 크지 않고, 수서역이나 서울역에서 다른 노선으로 갈아타야 하는 지금 동선이 이어집니다.</p>

  <h3>GTX 삼성역 철근, 무엇이 잘못됐나요?</h3>
  <div class="chart" data-img="카드뉴스 3번 · 철근이 절반만 들어갔다">
    <h3>기둥 철근, 설계를 100으로 보면</h3>
    <div class="bar"><label>보강 강판 (서울시 방안)</label>
      <div class="rail"><div class="fill" style="width:100%">200 이상</div></div></div>
    <div class="bar"><label>설계</label>
      <div class="rail"><div class="fill gray" style="width:50%">100</div></div></div>
    <div class="bar"><label>실제 시공</label>
      <div class="rail"><div class="fill gray" style="width:25%"></div><span class="railval" style="left:calc(25% + 10px)">50</span></div></div>
    <p class="cap">정부합동점검 결과(뉴시스 2026년 12월 21일)와 서울시 5월 설명자료 기준입니다. 막대 길이는 200을 기준으로 맞췄습니다.</p>
  </div>
  <p>도면을 잘못 읽어 철근을 절반만 넣었습니다. 합동점검단에 따르면 설계도면 축척이 80분의 1로 작아 철근 두 개가 점 하나로 그려졌고, 시공사는 철근 작업 상세도를 따로 만들지 않은 채 이 도면을 해석하다 필요한 철근의 절반만 시공했습니다. 감리는 이 과정을 걸러내지 못했습니다. 정부는 법령을 어긴 업체에 영업정지와 벌점 같은 행정처분을 요청하기로 했습니다.</p>
  <p>보강은 기둥 바깥에 강판을 덧대는 방식입니다. 서울시는 5월에 기존 철근보다 200% 이상 강한 강판을 붙여 원래 설계보다 안전하게 만들겠다고 밝힌 바 있습니다. 기둥을 헐고 다시 짓는 방법도 검토됐지만, 그러면 공사 기간이 훨씬 길어지기 때문에 보강 쪽으로 정리됐습니다. 누락은 2025년 11월 시공사인 현대건설이 자체 점검을 하다 발견해 알린 것으로, 서울시가 올해 5월 설명자료로 처음 공개했습니다.</p>
  <p>이 일이 왜 이렇게 길어졌는지도 볼 만합니다. 5월 공개 당시에는 올해 안에 삼성역을 지나 전 구간을 잇는다는 계획이 흔들린다는 정도였는데, 원인 조사와 보강 방식 검증에 반년 넘게 걸렸습니다. 그 사이 열차는 두 구간으로 나뉜 채 다녔습니다. 이번 발표로 원인과 보강 방식, 비용 주체가 한꺼번에 정리된 만큼, 이제 남은 변수는 공사 기간과 안전 검증 결과입니다. 보강이 끝난 뒤에도 시험 운행과 안전 점검을 거쳐야 실제 열차가 지나갈 수 있습니다.</p>

  <h3>GTX-A 지금은 어떻게 타요?</h3>
  <span class="imgslot" hidden data-img="카드뉴스 4번 · 지금은 두 구간, 내년엔 한 줄"></span>
  <p>지금은 두 구간으로 나뉘어 따로 다닙니다. 파주 운정중앙역에서 서울역까지 한 구간, 수서역에서 동탄역까지 또 한 구간입니다. 서울역과 수서역 사이 도심 구간이 삼성역 공사 때문에 이어지지 않았기 때문입니다. 일산이나 파주에서 동탄 쪽으로 가려면 중간에 다른 지하철로 갈아타야 합니다.</p>
  <p>무정차 연결이 되면 이 동선이 바뀝니다. 운정에서 동탄까지 한 열차로 가게 되고, 서울역과 수서역 사이를 GTX로 바로 오갈 수 있습니다. 경기 북부와 남부를 오가는 출퇴근 수요, 서울역에서 수서역 SRT로 갈아타려는 수요가 가장 먼저 덕을 봅니다. 반대로 삼성역과 이어지는 2호선·9호선 환승을 기대했던 사람에게는 이번 연결이 큰 변화가 아닙니다.</p>
  <p>집을 보는 사람 입장에서 정리하면 이렇습니다. 운정, 킨텍스, 대곡, 연신내 쪽과 동탄, 용인, 성남 쪽은 내년 연결로 서울 도심과 남부 축이 한 노선으로 묶이는 효과를 봅니다. 삼성역 정차가 핵심이던 기대는 2028년 이후로 미뤄 두는 게 맞습니다. 다만 역별 실제 효과는 개통 뒤 운행 간격과 요금이 정해져야 판단할 수 있습니다.</p>
  <p>다른 GTX 노선 소식과 섞어 읽지 않는 것도 중요합니다. 이번 보강은 GTX-A 삼성역 한 곳의 이야기이고, GTX-B와 GTX-C 일정과는 따로 움직입니다. 정부가 12월 초 내놓은 광역교통 5년 계획에는 180개 사업, 149조원 규모로 GTX-D·E·F가 함께 담겼고, 이 세 노선의 1단계 개통 목표는 2035년으로 보도됐습니다. 최종 확정과 고시는 내년 일입니다. 우리 동네에 어떤 노선이 지나가는지 볼 때는 노선 이름과 단계를 먼저 확인하는 게 순서입니다.</p>
  <p>삼성역이 왜 이렇게 중요한지도 짚어 둘 만합니다. 삼성역은 GTX-A와 GTX-C가 함께 서고 2호선, 9호선, 위례신사선까지 이어지는 환승 거점으로 계획된 곳입니다. 강남 업무지구로 바로 들어가는 역이라 GTX-A 수요 예측에서도 비중이 큰 정거장입니다. 그래서 삼성역 정차가 늦어지면 운정이나 동탄에서 강남으로 출근하는 사람의 시간 절약 효과도 그만큼 늦게 옵니다.</p>

  <h3>늦어진 비용은 누가 내나요?</h3>
  <div class="chart" data-img="카드뉴스 5번 · 늦어진 값은 누가 내나">
    <h3>GTX-A 삼성역 비용</h3>
    <h4>보강 공사비</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">시공사</span>
      <span class="desc">현대건설 부담으로 보도.</span></div>
    <h4>운영 손실보전금</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">약 1,500억</span>
      <span class="desc">국토부, 서울시에 구상권 방침.</span></div>
    <p class="cap">전기신문 보도(2026년 12월) 기준입니다. 금액과 청구 방식은 확정 전이며 서울시와의 협의 결과에 따라 달라질 수 있습니다.</p>
  </div>
  <p>보강비는 시공사, 운행 손실은 서울시 몫이라는 게 정부 입장입니다. 삼성역 구간은 서울시가 사업 시행을 맡고 현대건설이 시공한 곳입니다. 보도에 따르면 보강 공사비는 현대건설이 부담하고, 개통이 늦어져 민간 운영사에 지급한 손실보전금 약 1,500억원은 국토부가 서울시에 구상권으로 돌려받겠다는 방침입니다.</p>
  <p>이 숫자가 이용객과 무관해 보여도, 책임 공방이 길어지면 정차 개통 일정이 다시 밀릴 수 있다는 점에서 지켜볼 만합니다. 서울시는 5월부터 설계 기준보다 강화된 보강으로 안전을 높이고 무정차 통과 일정에는 지장이 없게 하겠다고 밝혀 왔습니다. 구상권 금액이 그대로 확정된 것은 아니라는 점도 함께 봐야 합니다.</p>
  <p>예를 들어 계산해 보면 손실보전금 1,500억원은 기둥 80개로 나누면 기둥 하나당 약 19억원꼴입니다. 보강 공사비와는 별개로, 열차가 계획대로 다니지 못해 생긴 운영 손실만 따진 숫자입니다. 구상권은 국토부와 서울시 사이의 정산 문제라 이용객 요금에 바로 붙는 돈은 아니지만, 협의가 길어지면 후속 공사 발주와 정차 개통 일정에도 영향을 줄 수 있습니다.</p>

  <h3>GTX-A 이용 전 확인할 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · GTX-A 이용 전 확인할 3가지 (체크리스트)">
    <img class="card-art" data-file="gx29-06-check.png" src="../images/cards/report/gx29-06-check.png" alt="체크포인트 카드 · 1. 무정차 연결 날짜, 2. 삼성역 정차는 2028년 이후, 3. 내 역 운행 간격" loading="lazy" width="1080" height="1080">
    <figcaption>GTX-A 이용 전 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>무정차 연결 날짜</strong>. 내년 5~6월 예정으로 보도됐습니다. 국토부·서울시 공식 개통 공지로 확인합니다.</li>
    <li><strong>삼성역 정차는 2028년 이후</strong>. 당초 10월 목표보다 늦어질 전망입니다. 새 날짜는 아직 없습니다.</li>
    <li><strong>내 역 운행 간격</strong>. 연결 뒤 배차와 요금이 정해져야 실제 출퇴근 시간을 따질 수 있습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>GTX</strong>-A 삼성역 기둥 80개는 철근이 절반만 들어가 전부 보강합니다. 운정~동탄 전 구간은 내년 5~6월 삼성역을 무정차로 지나며 먼저 이어지고, 삼성역 정차 개통은 2028년 10월보다 늦어질 전망입니다. <span class="mark">내년 연결은 서울역~수서역이 이어지는 변화이고, 삼성역에서 타고 내리는 건 그 뒤의 일입니다.</span></p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 연결·개통 일정과 구상권 금액은 보도 기준이며 국토교통부·서울시 공식 발표로 확인하십시오.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 국토교통부·행정안전부·국가철도공단 GTX 삼성역 정부합동점검 결과(2026-12-21, 뉴시스·경향신문·세계일보 보도) · 서울신문(2026-12-22) · 전기신문 GTX 삼성역 구상권 보도(2026-12) · 서울시 GTX-A 삼성역 설명자료(2026-05)<br>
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
assert round(1500 / 80) == 19 and round(100 / 200 * 86, 1) == 43 and round(50 / 200 * 86, 1) == 21.5
KW = "GTX"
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
