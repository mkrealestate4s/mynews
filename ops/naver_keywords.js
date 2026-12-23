// 블로그 주제 후보의 네이버 검색량 비교 (데이터랩 검색어 트렌드 + 블로그 검색 글 수)
//
//   node ops/naver_keywords.js "잠실 장미" "목동=목동 재건축,목동 신시가지" "SH 장기전세"
//   옵션: --json (기계용 출력) · --anchor "은마아파트" (기준 검색어)
//
// 데이터랩은 검색 횟수가 아니라 요청 안에서의 상대값만 준다. 그래서 요청마다 기준 검색어를 함께 넣고
// 기준 검색어의 최근 7일 평균을 100 으로 환산한다 → 후보가 5개를 넘거나 날짜가 달라도 견줄 수 있다.
//
// 네이버 클라우드의 NAVER API HUB 를 쓴다 (문서 https://api.ncloud-docs.com/docs/naver-api-hub-overview).
// 옛 개발자 센터(openapi.naver.com) 키와는 주소·헤더가 달라 서로 통하지 않는다.
// 키: 환경변수 NAVER_CLIENT_ID · NAVER_CLIENT_SECRET, 없으면 홈 폴더의 .naver-openapi.env.
// 저장소에는 절대 넣지 않는다 (mynews 는 공개 저장소).
const fs = require('fs');
const os = require('os');
const path = require('path');

const KEY_FILE = path.join(os.homedir(), '.naver-openapi.env');
const HUB = 'https://naverapihub.apigw.ntruss.com';
const DAY = 86400000;
const RECENT = 7, BEFORE = 21; // 최근 7일 vs 그 앞 21일
const PER_CALL = 4;            // 데이터랩은 한 번에 5묶음까지 = 기준 1 + 후보 4

const ymd = ms => new Date(ms).toISOString().slice(0, 10);

function loadKeys(env = process.env, file = KEY_FILE) {
  const v = { NAVER_CLIENT_ID: env.NAVER_CLIENT_ID, NAVER_CLIENT_SECRET: env.NAVER_CLIENT_SECRET };
  if ((!v.NAVER_CLIENT_ID || !v.NAVER_CLIENT_SECRET) && fs.existsSync(file)) {
    for (const line of fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/)) {
      const m = line.match(/^\s*(NAVER_CLIENT_ID|NAVER_CLIENT_SECRET)\s*=\s*["']?([^"'\s]*)["']?\s*$/);
      if (m && m[2]) v[m[1]] = m[2];
    }
  }
  if (!v.NAVER_CLIENT_ID || !v.NAVER_CLIENT_SECRET) throw new Error(`네이버 키가 없습니다. ${file} 에 NAVER_CLIENT_ID 와 NAVER_CLIENT_SECRET 을 넣어 주세요.`);
  return { 'X-NCP-APIGW-API-KEY-ID': v.NAVER_CLIENT_ID, 'X-NCP-APIGW-API-KEY': v.NAVER_CLIENT_SECRET };
}

// "이름=검색어1,검색어2" 또는 "검색어"
function parseTopic(arg) {
  const i = arg.indexOf('=');
  const name = (i < 0 ? arg : arg.slice(0, i)).trim();
  const keywords = (i < 0 ? arg : arg.slice(i + 1)).split(',').map(s => s.trim()).filter(Boolean);
  if (!name || !keywords.length) throw new Error(`후보를 읽지 못했습니다: "${arg}"`);
  if (keywords.length > 20) throw new Error(`검색어는 후보마다 20개까지입니다: ${name}`);
  return { name, keywords };
}

async function call(url, opts) {
  const r = await fetch(url, { ...opts, signal: AbortSignal.timeout(15000) });
  if (r.ok) return r.json();
  const body = await r.json().catch(() => ({}));
  const e = new Error(`네이버 응답 ${r.status}: ${body.error?.details || body.error?.message || body.errorMessage || body.errMsg || r.statusText}`);
  e.status = r.status;
  throw e;
}

// 검색이 없던 날은 응답에서 빠지므로 나온 날 수가 아니라 기간 전체로 나눈다
function average(data, from, to, days) {
  return data.filter(d => d.period >= from && d.period <= to).reduce((s, d) => s + d.ratio, 0) / days;
}

async function trends(topics, anchor, headers, now) {
  const end = now + 9 * 3600000 - DAY; // 한국 시간 어제까지 (오늘은 집계 중)
  const recentFrom = ymd(end - (RECENT - 1) * DAY), endDate = ymd(end);
  const start = ymd(end - (RECENT + BEFORE - 1) * DAY), beforeTo = ymd(end - RECENT * DAY);
  const out = [];
  for (let i = 0; i < topics.length; i += PER_CALL) {
    const part = topics.slice(i, i + PER_CALL);
    // 이름이 겹쳐도 섞이지 않게 번호로 보내고 순서대로 받는다
    const groups = [[anchor], ...part.map(t => t.keywords)].map((keywords, n) => ({ groupName: `g${n}`, keywords }));
    const res = await call(`${HUB}/search-trend/v1/search`, {
      method: 'POST', headers: { ...headers, 'Content-Type': 'application/json' },
      body: JSON.stringify({ startDate: start, endDate, timeUnit: 'date', keywordGroups: groups }),
    });
    const data = n => (res.results.find(g => g.title === `g${n}`) || {}).data || [];
    const base = average(data(0), recentFrom, endDate, RECENT);
    if (!base) throw new Error(`기준 검색어 "${anchor}" 의 검색량이 없어 비교할 수 없습니다. --anchor 로 바꿔 주세요.`);
    part.forEach((t, n) => {
      const recent = average(data(n + 1), recentFrom, endDate, RECENT);
      const before = average(data(n + 1), start, beforeTo, BEFORE);
      out.push({ ...t, score: Math.round(recent / base * 1000) / 10, change: before ? Math.round((recent / before - 1) * 100) : null });
    });
  }
  return { rows: out, from: recentFrom, to: endDate };
}

// 경쟁: 첫 검색어로 올라온 전체 글 수와 최근 7일 글 수(최신 100개 안에서 셈, 100 이면 '100+')
async function posts(keyword, headers, now) {
  const r = await call(`${HUB}/search/v1/blog?${new URLSearchParams({ query: keyword, display: 100, sort: 'date' })}`, { headers });
  const from = ymd(now + 9 * 3600000 - (RECENT - 1) * DAY).replace(/-/g, '');
  return { total: r.total, week: r.items.filter(x => x.postdate >= from).length };
}

async function compare(topics, { anchor = '은마아파트', headers, now = Date.now() }) {
  const t = await trends(topics, anchor, headers, now);
  let postNote = '';
  for (const row of t.rows) {
    try { row.posts = await posts(row.keywords[0], headers, now); }
    catch (e) {
      row.posts = null;
      postNote = [401, 403].includes(e.status)
        ? '글 수를 못 읽었습니다: 네이버 클라우드 콘솔 > NAVER API HUB > Application 에서 이 앱에 "검색" API 가 선택돼 있는지 확인해 주세요.'
        : `글 수를 일부 못 읽었습니다: ${e.message}`;
      if ([401, 403].includes(e.status)) break;
    }
  }
  t.rows.sort((a, b) => b.score - a.score);
  return { anchor, ...t, postNote };
}

function report(r) {
  const lines = [`검색량 비교 (${r.from}~${r.to}, "${r.anchor}" = 100)`];
  for (const x of r.rows) {
    const change = x.change === null ? '이전 3주 검색 없음' : `이전 3주보다 ${x.change > 0 ? '+' : ''}${x.change}%`;
    const p = x.posts ? ` · 글 ${x.posts.total.toLocaleString('ko-KR')}개(최근 7일 ${x.posts.week >= 100 ? '100+' : x.posts.week}개)` : '';
    lines.push(`- ${x.name}: ${x.score} · ${change}${p}`);
  }
  if (r.postNote) lines.push(`※ ${r.postNote}`);
  return lines.join('\n');
}

async function main(argv) {
  const args = [...argv];
  const json = args.includes('--json');
  if (json) args.splice(args.indexOf('--json'), 1);
  let anchor;
  const a = args.indexOf('--anchor');
  if (a >= 0) [, anchor] = args.splice(a, 2);
  if (a >= 0 && !anchor) throw new Error('--anchor 뒤에 기준 검색어를 넣어 주세요.');
  if (!args.length) throw new Error('사용법: node ops/naver_keywords.js "후보1" "후보2=검색어1,검색어2" [--anchor 기준검색어] [--json]');
  const r = await compare(args.map(parseTopic), { anchor, headers: loadKeys() });
  console.log(json ? JSON.stringify(r, null, 2) : report(r));
}

if (require.main === module) main(process.argv.slice(2)).catch(e => { console.error(e.message); process.exitCode = 1; });
module.exports = { parseTopic, loadKeys, compare, report };
