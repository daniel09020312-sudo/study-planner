/* 한 입 단어(public/f451) 시험: node dev/tools/t_f451.js  (SHOTS=폴더 를 주면 화면을 찍음)
   여러 모드를 정답·오답으로 풀어 기록이 맞는지, 화면이 옆으로 넘치지 않는지, 오류가 없는지 본다. */
const { chromium, devices } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const PORT = 8141, ROOT = path.join(__dirname, '..', '..', 'public');
const shots = process.env.SHOTS;
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 800));
  let fail = 0; const ok = (c, m) => { if (!c) { fail++; console.log('실패:', m); } };
  const b = await chromium.launch();
  try {
    for (const [scheme, dev] of [['light', devices['iPhone 13']], ['dark', { viewport: { width: 1180, height: 820 } }]]) {
      const ctx = await b.newContext({ ...dev, deviceScaleFactor: 1, colorScheme: scheme });
      const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      await p.goto(`http://localhost:${PORT}/f451/`); await p.waitForTimeout(500);
      const over = async (w) => ok(!(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)), scheme + ' 옆으로 넘침: ' + w);
      await over('home'); if (shots) await p.screenshot({ path: shots + '/home-' + scheme + '.png' });
      // 단어 수와 보기 겹침
      const info = await p.evaluate(() => {
        let bad = 0;
        for (const e of __f451.W) {
          const d = __f451.distract(e, 3); if (d.length < 3) bad++;
          d.forEach(x => { if (__f451.clash(e, x)) bad++; });
          for (let i = 0; i < d.length; i++) for (let j = i + 1; j < d.length; j++) if (__f451.clash(d[i], d[j])) bad++;
        }
        return { n: __f451.W.length, bad };
      });
      ok(info.n > 450, '단어 수 ' + info.n); ok(info.bad === 0, '보기 겹침 ' + info.bad);
      const solve = async (right) => {
        for (let k = 0; k < 40; k++) {
          if (!(await p.$('#qa'))) break;
          const q = await p.evaluate(() => { const R = __f451.R(), q = R.list[R.i]; return { k: q.k, w: q.e.w, i: q.o ? q.o.indexOf(q.e) : -1, last: R.i + 1 >= R.list.length }; });
          if (q.k === 'spell') { await p.fill('#spin', right ? q.w.replace(/’/g, "'") : 'zzzz'); await p.click('[data-act=spok]'); }
          else await p.click('.ch[data-i="' + (right ? q.i : (q.i + 1) % 4) + '"]');
          await p.waitForTimeout(60);
          ok(await p.$('#sheet.show.' + (right ? 'ok' : 'no')), '채점 ' + q.k + ' ' + q.w);
          await over('quiz ' + q.k);
          await p.click('#nextb'); await p.waitForTimeout(40);
          if (q.last) break;
        }
      };
      for (const m of ['mix', 'mmean', 'mword', 'mspell']) {
        await p.click('[data-act=' + m + ']'); await p.waitForTimeout(200); await solve(true);
        ok(await p.$('.rscore'), m + ' 결과'); ok((await p.textContent('#rs')) === '10', m + ' 10개 정답');
        await p.click('[data-act=home]'); await p.waitForTimeout(150);
      }
      await p.click('[data-act=mix]'); await p.waitForTimeout(200); await solve(false);
      ok((await p.textContent('#rs')) === '0', '오답 0점');
      if (shots) await p.screenshot({ path: shots + '/result-' + scheme + '.png' });
      await p.click('[data-act=redowrong]'); await p.waitForTimeout(200); await solve(true);
      await p.click('[data-act=home]'); await p.waitForTimeout(150);
      const wr = await p.evaluate(() => Object.values(__f451.S().w).filter(s => s.x > 0 && s.b < 3).length);
      ok(wr === 10, '오답 노트 ' + wr);
      await p.click('[data-act=wrong]'); await p.waitForTimeout(150); ok((await p.$$('.wrow')).length === 10, '오답 줄'); await over('wrong');
      await p.click('[data-act=back]'); await p.waitForTimeout(150);
      await p.click('.sec >> nth=0'); await p.waitForTimeout(200); await solve(true); ok(await p.$('.rscore'), '묶음 결과');
      await p.click('[data-act=home]'); await p.waitForTimeout(150);
      // 철자 화면
      await p.click('[data-act=mspell]'); await p.waitForTimeout(200);
      if (shots) await p.screenshot({ path: shots + '/spell-' + scheme + '.png' });
      await p.click('[data-act=giveup]'); await p.waitForTimeout(100); ok(await p.$('#sheet.show.no'), '모르겠어요');
      await p.click('[data-act=quit]'); await p.waitForTimeout(150);
      // 카드
      await p.click('[data-act=cards]'); await p.waitForTimeout(200); await over('cards');
      if (shots) await p.screenshot({ path: shots + '/cards-' + scheme + '.png' });
      await p.click('.fcard'); await p.waitForTimeout(550); if (shots) await p.screenshot({ path: shots + '/cards2-' + scheme + '.png' });
      for (let i = 0; i < 20; i++) await p.click(i % 3 ? '[data-act=cyes]' : '[data-act=cno]');
      ok(await p.$('[data-act=cdont]'), '카드 끝');
      await p.click('[data-act=home]'); await p.waitForTimeout(150);
      // 짝
      await p.click('[data-act=match]'); await p.waitForTimeout(200);
      const ids = await p.$$eval('.mcol:first-child .mi', a => a.map(x => x.dataset.id));
      for (const id of ids) { await p.click('.mcol:first-child .mi[data-id="' + id + '"]'); await p.click('.mcol:last-child .mi[data-id="' + id + '"]'); }
      await p.waitForTimeout(100); ok(/초/.test(await p.textContent('#mtime')), '짝 끝'); await over('match');
      if (shots) await p.screenshot({ path: shots + '/match-' + scheme + '.png' });
      await p.click('[data-act=back]'); await p.waitForTimeout(150);
      // 번개
      await p.click('[data-act=bolt]'); await p.waitForTimeout(150); await p.click('[data-act=bgo]'); await p.waitForTimeout(100);
      for (let i = 0; i < 5; i++) { if (await p.$('.bcard')) await p.click('.oxb.o'); await p.waitForTimeout(700); }
      await over('bolt'); if (shots) await p.screenshot({ path: shots + '/bolt-' + scheme + '.png' });
      await p.click('[data-act=back]'); await p.waitForTimeout(150);
      // 단어장
      await p.click('[data-act=list]'); await p.waitForTimeout(200); await over('list');
      const rows = (await p.$$('.lrow')).length; ok(rows > 470, '단어장 줄 ' + rows);
      await p.fill('#lq', 'phoenix'); await p.waitForTimeout(100); const ph = (await p.$$('.lrow')).length; ok(ph === 4, 'phoenix 검색 ' + ph);
      await p.fill('#lq', ''); await p.click('[data-act=lhide][data-v=m]'); await p.waitForTimeout(100);
      ok((await p.$$('.lm.cover')).length === rows, '뜻 가리기');
      await p.click('.lm >> nth=0'); ok((await p.$$('.lm.cover')).length === rows - 1, '하나 열기');
      await p.click('.lmk >> nth=0');
      if (shots) await p.screenshot({ path: shots + '/list-' + scheme + '.png' });
      await p.click('[data-act=back]'); await p.waitForTimeout(150);
      await p.click('[data-act=marks]'); await p.waitForTimeout(150); ok((await p.$$('.wrow')).length === 1, '헷갈리는 단어');
      await p.click('[data-act=back]'); await p.waitForTimeout(150);
      for (const sc of ['p2s', 'p2v', 'p3s', 'p3v', 'hl', 'iq']) { await p.click('[data-act=scope][data-v=' + sc + ']'); await p.waitForTimeout(80); await over('scope ' + sc); }
      await p.click('[data-act=settings]'); await p.waitForTimeout(150); await over('settings');
      if (shots) await p.screenshot({ path: shots + '/set-' + scheme + '.png' });
      ok(!errs.length, scheme + ' 오류: ' + errs.join(' | '));
      await ctx.close();
    }
  } finally { await b.close(); srv.kill(); }
  console.log(fail ? '실패 ' + fail : '모두 통과');
  process.exit(fail ? 1 : 0);
})();
