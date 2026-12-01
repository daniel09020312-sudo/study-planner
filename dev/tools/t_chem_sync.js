/* 한 입 화학 기기 연동 시험: public 폴더를 8143에서 띄운 뒤 node dev/tools/t_chem_sync.js (가짜 Firebase) */
const { chromium, devices } = require('playwright');
const DB = 'https://fakeroom-default-rtdb.asia-southeast1.firebasedatabase.app';
const store = {}; let ver = 0;
async function rig(ctx) {
  await ctx.route(DB + '/**', async r => {
    const u = new URL(r.request().url()), k = u.pathname, m = r.request().method(), h = r.request().headers();
    const cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*', 'access-control-expose-headers': 'ETag' };
    if (m === 'OPTIONS') return r.fulfill({ status: 200, headers: cors });
    if (m === 'GET') return r.fulfill({ status: 200, headers: { ...cors, etag: 'e' + (store[k] ? store[k].v : 0), 'content-type': 'application/json' }, body: JSON.stringify(store[k] ? store[k].d : null) });
    if (m === 'PUT') {
      if (h['if-match'] && h['if-match'] !== 'e' + (store[k] ? store[k].v : 0)) return r.fulfill({ status: 412, headers: cors, body: '{}' });
      store[k] = { v: ++ver, d: JSON.parse(r.request().postData()) };
      return r.fulfill({ status: 200, headers: cors, body: '{}' });
    }
  });
}
(async () => {
  const b = await chromium.launch(); const errs = [];
  const A = await b.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1 }); await rig(A);
  const pa = await A.newPage(); pa.on('pageerror', e => errs.push('A ' + e.message));
  await pa.goto('http://localhost:8143/chem/'); await pa.waitForTimeout(400);
  // A: 문제 하나 맞히고 헷갈려요
  const qa = await pa.evaluate(async () => { const C = __chem, q = C.Q.find(x => x.k === 'ox'); C.play([q]); await new Promise(r => setTimeout(r, 50)); document.querySelector('.qhead .mkb').click(); document.querySelector('.oxb.' + (q.a ? 'o' : 'x')).click(); return q.id; });
  // A: 플래너 기록이 없는 홈 화면 앱처럼, 플래너 링크를 붙여 넣어 시작
  await pa.evaluate(() => __chem.go('settings', {}));
  await pa.fill('[data-synccode]', 'https://study-planner-2tk.pages.dev/#j=fakeroom.asia-southeast1'); await pa.click('[data-act="sync-join"]'); await pa.waitForTimeout(800);
  const code = (await pa.textContent('.sycodebig')).trim();
  
  await pa.click('[data-act="sync-link"]').catch(() => {});
  const link = await pa.evaluate(() => location.href.split('#')[0]);
  // B: 플래너 없음 -> 코드만으로는 안 되고 링크로
  const B = await b.newContext({ ...devices['iPad Pro 11'], deviceScaleFactor: 1 }); await rig(B);
  const pb = await B.newPage(); pb.on('pageerror', e => errs.push('B ' + e.message));
  const tok = 'fakeroom.asia-southeast1';
  await pb.goto('http://localhost:8143/chem/'); await pb.waitForTimeout(300);
  await pb.evaluate(() => __chem.go('settings', {}));
  await pb.fill('[data-synccode]', 'http://localhost:8143/chem/#sync=' + tok + '.' + code.replace('-', '')); await pb.click('[data-act="sync-join"]');
  await pb.waitForTimeout(1500); await pb.evaluate(() => __chem.go('home', {}));
  const b1 = await pb.evaluate(id => ({ q: !!__chem.S.q[id], mark: __chem.S.mark[id] > 0, code: __chem.S.sync && __chem.S.sync.c, today: document.body.innerText.includes('오늘 푼') }), qa);
  // B: 다른 문제 풀기 + 헷갈려요 풀기 -> 맞추기
  const qb2 = await pb.evaluate(async id => { const C = __chem, q = C.Q.filter(x => x.k === 'ox')[1]; C.play([q]); await new Promise(r => setTimeout(r, 50)); document.querySelector('.oxb.' + (q.a ? 'o' : 'x')).click(); C.S.mark[id] = -Date.now(); await C.syncNow(false); return q.id; }, qa);
  await pa.evaluate(() => __chem.syncNow(false)); await pa.waitForTimeout(300);
  const a2 = await pa.evaluate(([q1, q2]) => ({ got: !!__chem.S.q[q2], unmarked: !(__chem.S.mark[q1] > 0), od: Object.keys(__chem.S.od || {}).length }), [qa, qb2]);
  // 초기화가 전해지는지
  await pa.evaluate(() => { const C = __chem; C.S.rst = Date.now(); for (const k in C.S.q) delete C.S.q[k]; return C.syncNow(false); });
  await pb.evaluate(() => __chem.syncNow(false));
  const b3 = await pb.evaluate(() => Object.keys(__chem.S.q).length);
  console.log({ code, b1, a2, b3, errs });
  await b.close();
})();
