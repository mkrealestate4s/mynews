# -*- coding: utf-8 -*-
"""리포트 #150 (2026-12-05 토 · 추가 발행 x1, 공장 블로그 요청 #9) GTX-D·E 노선, 지나는 동네. #149 포스트에 얹었다.

메인 검색어: GTX-D·E 노선
글 종류: 해설형(대표 키워드 지정). 대표 메모 "노선이 지나는 주요 지역".

수치와 검산
  사건일과 오늘의 간격: 당정협의 12/2 → 3일 · 공청회 12/4 → 1일 · 확정·고시 12월 중(예정).
  제5차 국가철도망 구축계획(2026~2035) 수립안 · 12/4 대전 국가철도공단 공청회(국토부·한국교통연구원)
  신규 사업비 103조6,000억 = 지방 53조7,000억 + 수도권 35조9,000억 + 전국·물류 14조 (53.7+35.9+14.0=103.6)
  전체 투자 약 236조 = 신규 103.6 + 계속 약 91 + 이월 약 41 (235.6 ≈ 236)
  GTX-D·E·F 세 노선 21조6,000억 (보도) · 신규 사업 75개 · 보류 35개(위례문산선 등)
  대시보드 세로 (53.7 → 86): 35.9 → 57.5 · 14.0 → 22.4
  시간(한국교통연구원 추산): 부천~강남 55→18분(37분 단축) · 김포~강동 78→35분(43분 단축)
  카드5 가로 (78 → 100): 55 → 70.5 · 35 → 44.9 · 18 → 23.1
  예시: 부천~강남 왕복 37×2=74분/일 · 21일 출근 74×21=1,554분 ≈ 25.9시간
  D: 인천공항·김포 → 부천 대장 → 강남권(강동 경유 보도) → 하남 교산 → 팔당·원주 방향 Y자
  E: 인천공항 → 부천 대장 → 연신내 → 남양주 덕소(왕숙2)
  F: 고양 대곡·의정부·남양주 왕숙·하남 교산·수원·부천 순환(안산 경유 보도)
  같이 들어간 신규: 서울2호선 신정지선 김포 연장 · 6호선 남양주 연장 · 위례신사선 하남 연장
  GTX-A·B·C 연장은 이번 계획에 없음(별도 정상 추진, 국토부)

단정하지 않은 것
  · 역 위치·정거장 목록: 공청회 보도에 확정 목록 없음 · 어느 구간이 1단계인지: 매체마다 표현이 다름
  · 개통 시기: 정해지지 않음(예타·기본계획 남음) · 인천시 Y자 건의 반영 형태 · 집값 영향: 자료 없음
"""
import pathlib
import re

ROOT = pathlib.Path("/home/user/mynews")
SRC = ROOT / "posts/2026-12-05-yeouido-samik.html"
SLUG, PRE = "2026-12-05-gtx-de-route", "gtx1205"
DST = ROOT / f"posts/{SLUG}.html"
NO, DATE = 150, "2026-12-05"
PREV_SLUG = "yeouido-samik"
BANNED = ["삼익", "1조653", "진주아파트"]
URL = f"https://mkrealestate4s.github.io/mynews/posts/{SLUG}.html"
OG = f"https://mkrealestate4s.github.io/mynews/images/cards/report/{PRE}-01-cover.png"

TITLE = "GTX-D·E 노선, 우리 동네 지나갈까"
DESC = ("GTX-D·E·F 노선이 12월 4일 공청회에서 공개된 제5차 국가철도망 구축계획 수립안에 들어갔습니다. "
        "D는 김포·부천 대장·강남·하남 교산, E는 인천공항·부천 대장·연신내·덕소를 잇습니다. 지나는 동네와 남은 절차를 정리했습니다.")

HEAD = f'''<title>{TITLE} | 부동산 키워드 리포트</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="5차 국가철도망 수립안에 GTX-D·E·F 신설. 세 노선 21조6,000억원, 부천~강남 55분→18분 추산. 확정·고시는 12월 중, 역 위치와 개통 시기는 미정.">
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
  <div class="eyebrow">2026 · 12월 부동산 키워드 리포트 #{NO} · 특집</div>
  <h1 class="serif gtx" style="font-size:clamp(1.9rem,6.8vw,3.8rem);line-height:1.22">GTX-D·E,<br>어디를 지나나</h1>
  <p class="sub"><strong>GTX-D·E 노선</strong>이 제5차 국가철도망 구축계획 수립안에 들어갔습니다. 김포·부천 대장·하남 교산·남양주 덕소가 이름을 올렸습니다. <span class="mark">아직 확정 고시 전이고, 역 위치와 개통 시기는 정해지지 않았습니다.</span></p>
</header>'''

DASH = '''<section id="dashboard">
  <h2>오늘의 상위 키워드 대시보드</h2>
  <div class="grid">
    <div class="kcard"><div class="hot">HOT · 12/4</div><div class="kw">공청회</div>
      <p>5차 철도망 <strong>수립안 공개</strong>.</p></div>
    <div class="kcard"><div class="hot">신규 사업비</div><div class="kw">103.6조</div>
      <p>신규 사업 <strong>75개</strong>.</p></div>
    <div class="kcard"><div class="hot">GTX-D·E·F</div><div class="kw">21.6조</div>
      <p>세 노선 <strong>신설</strong>.</p></div>
    <div class="kcard"><div class="hot">부천~강남</div><div class="kw">18분</div>
      <p>지금 55분, <strong>추산치</strong>.</p></div>
  </div>

  <div class="colchart">
    <h3>5차 국가철도망 신규 사업비 배분 (조원)</h3>
    <span class="badge">지방이 수도권보다 17.8조 많다</span>
    <div class="cols">
      <div class="col dim"><div class="v" style="--h:86%">53.7</div><div class="barv" style="--h:86%"></div></div>
      <div class="col"><div class="v gtx" style="--h:57.5%">35.9</div><div class="barv" style="--h:57.5%"></div></div>
      <div class="col dim"><div class="v" style="--h:22.4%">14.0</div><div class="barv" style="--h:22.4%"></div></div>
    </div>
    <div class="collbl"><span>지방</span><span>수도권</span><span>전국·물류</span></div>
    <p class="cap">2026년 12월 4일 공청회 수립안 보도 기준입니다. 세 항목을 더하면 신규 사업비 103조6,000억원입니다. 막대 길이는 최댓값 53조7,000억원을 기준으로 맞췄습니다. 확정·고시 때 바뀔 수 있습니다.</p>
  </div>
</section>'''

CARDNAMES = [
    ("01-cover", "표지: GTX-D·E 노선, 우리 동네 지나갈까"),
    ("02-dates", "GTX-D·E 노선 발표, 지금 어디까지 왔나"),
    ("03-route-d", "GTX-D 노선이 지나는 곳"),
    ("04-route-ef", "GTX-E·F 노선이 지나는 곳"),
    ("05-time", "출퇴근 시간, 얼마나 줄어드나"),
    ("06-check", "GTX 호재 보고 집 보러 가기 전 3가지"),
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

ARTICLE = '''<article data-tags="GTX-D·E 노선,GTX-D,GTX-E,GTX-F,국가철도망구축계획,김포GTX,부천대장,하남교산,남양주덕소,연신내GTX">
  <h2>GTX-D·E 노선, 우리 동네 지나갈까</h2>
  <div class="copybar">
    <button class="cbtn" id="copyBody">📋 블로그용 본문 복사</button>
    <button class="cbtn" id="copyLink">🔗 링크 복사</button>
  </div>
  <span class="imgslot" hidden data-img="카드뉴스 1번 · 표지: GTX-D·E 노선, 우리 동네 지나갈까"></span>

  <p><strong>3줄 요약</strong><br>GTX-D·E·F 노선이 12월 4일 공청회에서 공개된 제5차 국가철도망 구축계획(2026~2035년) 수립안에 들어갔습니다.<br>D는 인천공항·김포에서 부천 대장, 강남권을 지나 하남 교산과 팔당·원주 방향으로, E는 인천공항에서 부천 대장, 연신내를 거쳐 남양주 덕소로 갑니다.<br>아직 확정 고시 전이고 역 위치와 개통 시기는 정해지지 않았으니, 우리 동네 이름이 나왔다고 바로 집값 이야기로 넘어가기는 이릅니다.</p>

  <p>GTX-D·E 노선이 처음으로 국가 철도 계획 문서에 이름을 올렸습니다. 국토교통부는 12월 4일 대전 국가철도공단에서 한국교통연구원과 공청회를 열고 제5차 국가철도망 구축계획 수립안을 공개했습니다. 앞으로 10년 동안 새로 시작할 철도 사업의 목록인데, 신규 사업비만 103조6,000억원입니다. <span class="mark">이 가운데 GTX-D·E·F 세 노선에 21조6,000억원이 잡혔습니다.</span></p>
  <p>국가철도망 구축계획은 10년마다 세우고 5년마다 손보는 국가 철도의 밑그림입니다. 여기에 들어가야 예비타당성조사를 받을 자격이 생기고, 빠지면 아무리 지역에서 요구해도 다음 계획까지 기다려야 합니다. 그래서 김포, 인천, 부천, 하남, 남양주 같은 지자체가 이번 계획안 공개에 일제히 보도자료를 냈습니다. 다만 계획에 들어갔다는 것은 출발선에 섰다는 뜻이지, 착공이나 개통이 정해졌다는 뜻은 아닙니다.</p>
  <p>돈이 어디로 가는지도 볼 만합니다. 신규 사업비 103조6,000억원은 지방 53조7,000억원, 수도권 35조9,000억원, 전국 단위 사업과 물류 14조원으로 나뉘었습니다. 지방 몫이 수도권보다 17조8,000억원 많습니다. 4차 계획에서 넘어온 계속 사업비 약 91조원과 이월 사업비 약 41조원을 더하면 전체 투자 규모는 약 236조원입니다. 새로 이름을 올린 사업은 75개입니다. 기사들은 이만한 돈을 어디서 마련할지가 계획의 성패를 가른다고 짚었습니다.</p>

  <h3>GTX-D·E 노선 발표, 지금은 확정 전 계획안입니다</h3>
  <div class="chart" data-img="카드뉴스 2번 · GTX-D·E 노선 발표, 지금 어디까지 왔나">
    <h3>GTX-D·E 노선, 지금 어디까지 왔나</h3>
    <h4>당정협의, 계획 반영 공개</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 2일</span>
      <span class="desc">노선도는 비공개.</span></div>
    <h4>공청회, 수립안 공개</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">12월 4일</span>
      <span class="desc">대전 국가철도공단.</span></div>
    <h4>철도산업위원회 심의 후 확정·고시</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">12월 중</span>
      <span class="desc">예정, 날짜 미정.</span></div>
    <p class="cap">국토교통부 공청회와 관련 보도(2026년 12월 2~5일) 기준입니다. 고시 날짜는 국토교통부 발표로 확인하십시오.</p>
  </div>
  <p>결론부터 말하면 지금 나온 노선은 공청회용 수립안입니다. 12월 2일 국회 당정협의에서 GTX-D·E가 계획에 반영됐다는 사실이 먼저 알려졌고, 이틀 뒤 공청회에서 노선 윤곽이 공개됐습니다. 국토교통부는 공청회 의견과 관계기관 협의를 거쳐 철도산업위원회 심의를 받은 뒤 이달 중 계획을 확정·고시할 예정입니다.</p>
  <p>고시 다음에도 갈 길은 깁니다. 사업마다 예비타당성조사를 통과해야 하고, 통과하면 기본계획과 설계, 착공 순서로 갑니다. 보도에 따르면 국토교통부는 GTX-D·E·F를 구간별로 나눠 먼저 될 구간부터 추진하는 방식을 쓰겠다는 입장입니다. 노선 전체가 한 번에 개통되는 그림은 아니라는 뜻입니다.</p>
  <p>자주 헷갈리는 점이 하나 있습니다. 기존 GTX-A·B·C 노선의 연장 사업은 이번 계획에 들어가지 않았습니다. 국토교통부는 이 연장 사업들이 별도로 정상 추진된다고 설명했습니다. 반대로 위례문산선 등 35개 사업은 예산 문제로 이번 계획에 반영되지 못했고, 추후 반영을 검토하는 사업으로 남았습니다.</p>

  <h3>GTX-D 노선이 지나는 주요 지역: 김포·부천 대장·강남·하남 교산</h3>
  <div class="chart" data-img="카드뉴스 3번 · GTX-D 노선이 지나는 곳">
    <h3>GTX-D 노선이 지나는 곳 (서→동)</h3>
    <h4>서쪽 출발</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">김포</span>
      <span class="desc">인천공항 쪽 출발도 함께.</span></div>
    <h4>3기 신도시</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">부천 대장</span>
      <span class="desc">서쪽 노선이 모이는 곳.</span></div>
    <h4>서울 구간</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">강남권</span>
      <span class="desc">강동 경유 보도.</span></div>
    <h4>동쪽 구간</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">하남 교산</span>
      <span class="desc">팔당·원주 방향으로.</span></div>
    <p class="cap">공청회 수립안 보도 기준 경유 지역입니다. 정거장 위치와 역 이름은 확정되지 않았습니다.</p>
  </div>
  <p>GTX-D 노선은 서쪽에서 인천국제공항과 김포 두 갈래로 출발해 부천 대장에서 만나고, 서울 강남권을 지나 경기 동부로 빠지는 모양입니다. 동쪽 끝은 하남 교산을 지나 팔당과 강원 원주 방향으로 이어집니다. 강동구는 구청 쪽에서 GTX-D 강동 경유가 계획안에 반영됐다고 알렸습니다.</p>
  <p>이 노선에서 가장 오래 기다린 곳은 김포입니다. 2021년 4차 계획 때 GTX-D는 김포 장기에서 부천종합운동장까지만 가는 짧은 노선으로 들어가 "김부선"이라는 말을 들었고, 강남 직결이 빠졌다며 김포 주민 반발이 컸습니다. 이번 수립안은 그 노선을 강남권과 경기 동부까지 늘린 것입니다. 김포에서 강남까지 환승 없이 30~40분대에 갈 수 있다는 전망 보도도 나왔습니다.</p>
  <p>누가 영향을 받는지 보면 3기 신도시 입주 예정자가 먼저입니다. 정부는 이번 노선이 인천계양, 부천대장, 하남교산 같은 3기 신도시의 출퇴근 문제를 풀기 위한 것이라고 설명했습니다. 인천시가 건의해 온 Y자 구상, 즉 김포 장기에서 인천 검단을 거치는 축과 인천공항에서 청라를 거치는 축을 부천에서 합치는 안이 최종적으로 어떤 모양으로 들어갔는지는 확정 고시에서 다시 확인해야 합니다.</p>

  <h3>GTX-E 노선은 연신내, GTX-F는 수도권을 한 바퀴</h3>
  <div class="chart" data-img="카드뉴스 4번 · GTX-E·F 노선이 지나는 곳">
    <h3>GTX-E·F 노선이 지나는 곳</h3>
    <h4>GTX-E 서쪽</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">인천공항</span>
      <span class="desc">부천 대장을 거쳐.</span></div>
    <h4>GTX-E 서울 북서부</h4>
    <div class="statrow"><span class="big gtx" style="white-space:nowrap">연신내</span>
      <span class="desc">강남은 지나지 않는다.</span></div>
    <h4>GTX-E 동쪽 끝</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">덕소</span>
      <span class="desc">남양주 왕숙2와 함께.</span></div>
    <h4>GTX-F 순환</h4>
    <div class="statrow"><span class="big" style="white-space:nowrap">6개 도시</span>
      <span class="desc">대곡·의정부·왕숙·교산·수원·부천.</span></div>
    <p class="cap">공청회 수립안 보도 기준입니다. 역 위치는 확정되지 않았고, 구간별 1·2단계 구분은 매체마다 표현이 달라 확정 고시로 확인하십시오.</p>
  </div>
  <p>GTX-E 노선은 인천국제공항에서 출발해 부천 대장, 서울 은평구 연신내를 지나 남양주 덕소까지 갑니다. D 노선과 서쪽 일부를 함께 쓰고 서울에서는 북쪽으로 돌아가는 셈입니다. 그래서 수요가 가장 많은 강남권을 지나지 않아 사업성이 약할 수 있다는 지적도 함께 나왔습니다. 예비타당성조사에서 가장 먼저 시험대에 오를 대목입니다.</p>
  <p>GTX-F는 서울을 가운데 두고 수도권 외곽을 한 바퀴 도는 순환 노선입니다. 보도된 경유지는 고양 대곡, 의정부, 남양주 왕숙, 하남 교산, 수원, 부천이고, 안산을 지난다는 지역 보도도 있습니다. 서울로 들어가는 노선이 아니라 경기도 도시끼리 잇는 노선이라, 서울 출퇴근보다는 경기 안 이동이 많은 사람에게 의미가 큽니다.</p>
  <p>남양주와 하남은 이번 계획안에서 이름이 가장 많이 나온 곳입니다. 남양주는 GTX-D·E·F 세 노선에 모두 왕숙이나 덕소가 들어갔고, 서울 지하철 6호선 남양주 연장도 신규 사업에 담겼습니다. 하남 교산과 남양주 덕소·왕숙2를 잇는 구간을 먼저 추진한다는 보도가 나왔는데, 이 구간을 어느 노선의 1단계로 묶는지는 매체마다 설명이 달라 확정 고시를 봐야 합니다. 같은 계획안에는 서울 2호선 신정지선 김포 연장과 위례신사선 하남 연장도 신규로 들어갔습니다.</p>

  <h3>GTX-D·E 노선이 생기면 출퇴근은 얼마나 줄어드나</h3>
  <div class="chart" data-img="카드뉴스 5번 · 출퇴근 시간, 얼마나 줄어드나">
    <h3>이동 시간 추산 (분)</h3>
    <div class="bar"><label>김포~강동 지금</label>
      <div class="rail"><div class="fill gray" style="width:100%">78분</div></div></div>
    <div class="bar"><label>김포~강동 이후</label>
      <div class="rail"><div class="fill" style="width:44.9%">35분</div></div></div>
    <div class="bar"><label>부천~강남 지금</label>
      <div class="rail"><div class="fill gray" style="width:70.5%">55분</div></div></div>
    <div class="bar"><label>부천~강남 이후</label>
      <div class="rail"><div class="fill" style="width:23.1%"></div><span class="railval">18분</span></div></div>
    <p class="cap">한국교통연구원 추산(5차 계획 사업이 모두 시행됐을 때)입니다. 막대 길이는 최댓값 78분을 기준으로 맞췄습니다. 실제 효과는 사업계획과 추진 여건에 따라 달라질 수 있습니다.</p>
  </div>
  <p>한국교통연구원은 5차 계획 사업이 시행되면 부천에서 강남까지 이동 시간이 55분에서 18분으로, 김포에서 강동까지는 78분에서 35분으로 줄어든다고 추산했습니다. 부천~강남 18분은 2024년 부천시 발표에서도 나온 숫자로, 노선이 지나는 동네에서 가장 많이 인용되는 수치입니다.</p>
  <p>내 출근길로 바꿔 보면 감이 옵니다. 부천에서 강남으로 매일 출퇴근하는 사람이 한 번에 37분을 아끼면 왕복으로 하루 74분입니다. 한 달에 21일 출근한다면 1,554분, 약 26시간입니다. 김포~강동이라면 한 번에 43분, 왕복 86분이 줄어듭니다. 노선이 지나는 동네에서 GTX 이야기가 집값 이야기로 이어지는 이유가 이 숫자에 있습니다.</p>
  <p>다만 이 시간은 역에서 역까지 기준입니다. 집에서 역까지 걷거나 버스를 타는 시간, 깊은 지하 승강장까지 내려가는 시간은 따로 붙습니다. 그리고 역 위치가 아직 정해지지 않았으니, 같은 동네라도 어느 단지가 역 앞이 될지는 모릅니다. 먼저 개통한 GTX-A도 계획 발표부터 첫 개통까지 10년 넘게 걸렸습니다.</p>

  <h3>GTX 호재 보고 집 보러 가기 전 3가지</h3>
  <figure class="cardimg" data-img="카드뉴스 6번 · GTX 호재 보고 집 보러 가기 전 3가지 (체크리스트)">
    <img class="card-art" data-file="gtx1205-06-check.png" src="../images/cards/report/gtx1205-06-check.png" alt="체크포인트 카드 · 1. 확정 고시, 2. 역 위치, 3. 예타·개통 시기" loading="lazy" width="1080" height="1080">
    <figcaption>GTX 노선 소식을 보고 집을 보러 가기 전에 확인할 3가지. 저장해 두고 보세요.</figcaption>
  </figure>
  <ol class="check">
    <li><strong>확정 고시</strong>. 지금 노선은 공청회 수립안입니다. 12월 중 국토교통부 고시에서 노선이 그대로인지 확인하십시오.</li>
    <li><strong>역 위치</strong>. 정거장 위치와 역 이름은 아직 없습니다. "역 예정지"라는 광고 문구는 근거를 물어보십시오.</li>
    <li><strong>예타·개통 시기</strong>. 계획 반영은 예비타당성조사를 받을 자격이 생겼다는 뜻입니다. 개통 날짜는 정해지지 않았습니다.</li>
  </ol>

  <h3>정리</h3>
  <p><strong>GTX-D·E 노선</strong>이 12월 4일 공청회에서 공개된 제5차 국가철도망 구축계획 수립안에 들어갔습니다. D는 김포·인천공항에서 부천 대장, 강남권, 하남 교산을 지나 팔당·원주 방향으로, E는 인천공항에서 부천 대장, 연신내를 거쳐 남양주 덕소로 갑니다. <span class="mark">F까지 세 노선 사업비는 21조6,000억원이고, 확정·고시는 12월 중 예정입니다.</span> 역 위치와 개통 시기는 아직 정해지지 않았으니 고시와 예비타당성조사 결과가 다음 일정입니다.</p>

  <div class="note">※ 본 페이지는 정보 제공 목적이며, 투자 권유가 아닙니다. 노선과 사업비는 공청회 수립안 보도 기준으로 확정·고시 때 바뀔 수 있습니다. 정거장 위치, 구간별 추진 순서, 개통 시기는 정해지지 않았습니다. 이동 시간은 한국교통연구원 추산치입니다.</div>
</article>'''

FOOTER = f'''<footer>
  참고 자료: 국토교통부·한국교통연구원 제5차 국가철도망 구축계획 공청회(2026-12-04) · 세계일보·시사저널·파이낸셜뉴스·경향신문·서울경제 5차 국가철도망 보도(2026-12-04~05) · 경향신문·인천투데이 당정협의 보도(2026-12-02) · 엔지니어링데일리 신규·이월 사업 목록 · 남양주·강동·안산 지역 보도<br>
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
KW = "GTX-D·E 노선"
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
