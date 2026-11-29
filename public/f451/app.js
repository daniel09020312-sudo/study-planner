/* 한 입 단어: Fahrenheit 451 단어 앱 */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var app = $('#app');
  var MIN = 60e3, DAY = 864e5;
  var IV = [0, 10 * MIN, DAY, 3 * DAY, 7 * DAY, 16 * DAY, 35 * DAY];
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- 저장 ---------- */
  var KEY = 'hanip-f451-v1', S;
  function fresh() { return { w: {}, days: {}, mark: {}, best: {}, set: { sound: false, vib: true, auto: true, speak: false, theme: 'auto', big: false }, scope: 'all', made: Date.now() }; }
  try { S = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { S = null; }
  if (!S || !S.w) S = fresh();
  var dflt = fresh(), k;
  for (k in dflt) if (S[k] == null) S[k] = dflt[k];
  for (k in dflt.set) if (S.set[k] == null) S.set[k] = dflt.set[k];
  var saveT = 0;
  function save() { clearTimeout(saveT); saveT = setTimeout(saveNow, 120); }
  function saveNow() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } }
  window.addEventListener('pagehide', saveNow);
  document.addEventListener('visibilitychange', function () { if (document.hidden) saveNow(); });

  /* ---------- 단어 준비 ---------- */
  function hash(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0; return h.toString(36); }
  function nw(s) { return String(s).toLowerCase().replace(/[’‘]/g, "'").replace(/\s+/g, ' ').trim(); }
  var UNITS = [], UI = {}, W = [], WI = {};
  (function parse() {
    var u = null, sec = null;
    String(window.F451 || '').split('\n').forEach(function (line) {
      line = line.trim();
      if (!line) return;
      if (line[0] === '#') { var p = line.slice(1).split('|').map(function (x) { return x.trim(); }); u = { id: p[0], name: p[1], short: p[2], color: p[3], secs: [] }; UNITS.push(u); UI[u.id] = u; return; }
      if (line[0] === '@') { sec = { n: line.slice(1).trim(), u: u.id, ids: [] }; sec.key = u.id + '-' + sec.n; u.secs.push(sec); return; }
      var i = line.indexOf(' = '); if (i < 0) return;
      var w = line.slice(0, i), m = line.slice(i + 3).trim(), hl = false, iq = false;
      while (w[0] === '*' || w[0] === '!') { if (w[0] === '*') hl = true; else iq = true; w = w.slice(1); }
      w = w.trim();
      var id = hash(nw(w) + '|' + m.replace(/\s/g, ''));
      var e = WI[id];
      if (!e) { e = { id: id, w: w, m: m, refs: [], hl: false, iq: false, n: W.length }; W.push(e); WI[id] = e; }
      if (hl) e.hl = true; if (iq) e.iq = true;
      e.refs.push(sec);
      if (sec.ids.indexOf(id) < 0) sec.ids.push(id);
    });
  })();
  var SEC = {}; UNITS.forEach(function (u) { u.secs.forEach(function (s) { SEC[s.key] = s; }); });
  // 같은 단어의 다른 뜻
  var BYW = {}; W.forEach(function (e) { var kk = nw(e.w); (BYW[kk] = BYW[kk] || []).push(e); });
  // 뜻 조각(쉼표로 나눈 것) - 보기에 뜻이 겹치는 단어를 넣지 않으려고
  function senses(m) { return m.replace(/\([^)]*\)/g, '').replace(/[~·‘’'"]/g, '').split(/[,/]/).map(function (x) { return x.replace(/\s/g, ''); }).filter(Boolean); }
  W.forEach(function (e) { e.ss = senses(e.m); e.pos = posOf(e.m); e.sp = spellable(e.w); });
  function posOf(m) { var s = m.replace(/\([^)]*\)/g, '').split(',')[0].trim(); if (/다$/.test(s)) return 'v'; if (/(한|인|운|된|는|은|의|진|른|린|난|없는|있는)$/.test(s)) return 'a'; if (/(게|히|이|로|서|에)$/.test(s)) return 'd'; return 'n'; }
  function spellable(w) { var s = w.replace(/’/g, "'"); return /^[A-Za-z' -]+$/.test(s) && !/(^| )(A|B)( |$)|v-ing|to-v|(^| )v$/.test(s) && s.length <= 26; }
  function clash(a, b) { if (a === b || nw(a.w) === nw(b.w)) return true; for (var i = 0; i < a.ss.length; i++) if (b.ss.indexOf(a.ss[i]) >= 0) return true; return a.m.replace(/\s/g, '') === b.m.replace(/\s/g, ''); }

  /* ---------- 글 ---------- */
  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  var IC = {
    play: '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/>',
    gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v2.2M12 19.3v2.2M4.2 4.2l1.6 1.6M18.2 18.2l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.2 19.8l1.6-1.6M18.2 5.8l1.6-1.6"/>',
    back: '<path d="M15 5l-7 7 7 7"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>',
    snd: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
    mute: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M16 9.5l5 5M21 9.5l-5 5"/>',
    say: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6"/>',
    cards: '<rect x="3" y="6" width="13" height="14" rx="2.5"/><path d="M8 3.5h10.5A2.5 2.5 0 0 1 21 6v11"/>',
    ko: '<path d="M4 5h16v11H9l-5 4z"/><path d="M8.5 9h4M10.5 9v4M14.5 8.5v5"/>',
    en: '<path d="M4 5h16v11H9l-5 4z"/><path d="M9 13.5l2-6 2 6M9.7 11.5h2.6M15 8v5.5"/>',
    pen: '<path d="M14.5 4.5l5 5L9 20H4v-5z"/><path d="M12.5 6.5l5 5"/>',
    bolt: '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>',
    link: '<path d="M9 7H6.5a4.5 4.5 0 0 0 0 9H9M15 7h2.5a4.5 4.5 0 0 1 0 9H15M8 11.5h8"/>',
    redo: '<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/>',
    flag: '<path d="M5 21V4M5 4.5h12l-2.5 4 2.5 4H5"/>',
    book: '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a1.5 1.5 0 0 0-1.5-1.5H4zM20 4.5h-6a2 2 0 0 0-2 2V20a1.5 1.5 0 0 1 1.5-1.5H20z"/>',
    star: '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8-4.3-4.1 5.9-.8z"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', search: '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    eye: '<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    quote: '<path d="M6 17c-1.5-1-2-2.6-2-4.5C4 9 6.5 6.8 9.5 6.5M14 17c-1.5-1-2-2.6-2-4.5 0-3.5 2.5-5.7 5.5-6"/><circle cx="7" cy="14.5" r="2.4"/><circle cx="15" cy="14.5" r="2.4"/>',
    flame: '<path d="M12 21c-3.9 0-6.5-2.6-6.5-6.1 0-4 3.7-6 4-10.4 2.6 1.6 3.6 4 3.4 6.2 1-.6 1.7-1.6 1.9-2.9 2 1.7 3.7 4.2 3.7 7.1 0 3.5-2.6 6.1-6.5 6.1z"/>'
  };
  function ic(n, cls) { return '<svg class="ic ' + (cls || '') + '" viewBox="0 0 24 24" aria-hidden="true">' + (IC[n] || '') + '</svg>'; }

  /* ---------- 기록 ---------- */
  function box(id) { var s = S.w[id]; return s ? s.b : -1; }
  function scopeName(sc) { sc = sc || S.scope; return sc === 'all' ? '전체' : sc === 'hl' ? '노란 칠 단어' : sc === 'iq' ? 'Important Quote' : UI[sc] ? UI[sc].short : sc; }
  function inScope(e, sc) { sc = sc || S.scope; if (sc === 'all') return true; if (sc === 'hl') return e.hl; if (sc === 'iq') return e.iq; return e.refs.some(function (r) { return r.u === sc; }); }
  function scopeWords() { return W.filter(function (e) { return inScope(e); }); }
  function learned(ws) { return ws.filter(function (e) { return box(e.id) >= 3; }).length; }
  function mastery(ws) { if (!ws.length) return 0; var s = 0; ws.forEach(function (e) { var b = box(e.id); if (b > 0) s += Math.min(b, 4) / 4; }); return s / ws.length; }
  function dk(t) { var d = new Date(t); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function today() { return dk(Date.now()); }
  function streak() { var n = 0, t = Date.now(); if (!S.days[dk(t)]) t -= DAY; while (S.days[dk(t)]) { n++; t -= DAY; } return n; }
  function wrongList(ws) { return ws.filter(function (e) { var s = S.w[e.id]; return s && s.x > 0 && s.b < 3; }); }
  function record(e, ok) {
    var s = S.w[e.id] || (S.w[e.id] = { b: 0, d: 0, l: 0, c: 0, x: 0 });
    var now = Date.now();
    if (ok) { s.b = Math.min((s.b < 0 ? 0 : s.b) + 1, 6); s.c++; }
    else { s.b = 0; s.x++; }
    s.d = now + IV[s.b]; s.l = now;
    var t = today(); S.days[t] = (S.days[t] || 0) + 1;
    save();
  }

  /* ---------- 소리·진동·발음 ---------- */
  var AC = null;
  function tone(seq) {
    if (!S.set.sound) return;
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)();
      var t0 = AC.currentTime;
      seq.forEach(function (n) {
        var o = AC.createOscillator(), g = AC.createGain();
        o.type = n[3] || 'sine'; o.frequency.value = n[0];
        g.gain.setValueAtTime(0, t0 + n[1]); g.gain.linearRampToValueAtTime(n[4] || 0.12, t0 + n[1] + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t0 + n[1] + n[2]);
        o.connect(g); g.connect(AC.destination); o.start(t0 + n[1]); o.stop(t0 + n[1] + n[2] + 0.02);
      });
    } catch (e) { }
  }
  var SND = {
    ok: function () { tone([[784, 0, 0.12], [1175, 0.07, 0.22]]); },
    no: function () { tone([[196, 0, 0.22, 'triangle', 0.14], [165, 0.08, 0.26, 'triangle', 0.1]]); },
    done: function () { tone([[523, 0, 0.3], [659, 0.1, 0.3], [784, 0.2, 0.4], [1047, 0.32, 0.6]]); },
    tap: function () { tone([[880, 0, 0.04, 'sine', 0.05]]); }
  };
  function vib(p) { if (S.set.vib && navigator.vibrate) try { navigator.vibrate(p); } catch (e) { } }
  var VOICE = null;
  function pickVoice() { try { var vs = speechSynthesis.getVoices(); VOICE = vs.filter(function (v) { return /^en[-_]US/i.test(v.lang); })[0] || vs.filter(function (v) { return /^en/i.test(v.lang); })[0] || null; } catch (e) { } }
  if ('speechSynthesis' in window) { pickVoice(); try { speechSynthesis.addEventListener('voiceschanged', pickVoice); } catch (e) { } }
  function speak(w) {
    if (!('speechSynthesis' in window)) { toast('이 기기에서는 발음을 들을 수 없어요'); return; }
    try {
      speechSynthesis.cancel();
      var t = String(w).replace(/~/g, ' ').replace(/\bA\b/g, 'A').replace(/to-v/g, 'to do').replace(/v-ing/g, 'doing').replace(/’/g, "'");
      var u = new SpeechSynthesisUtterance(t); u.lang = 'en-US'; u.rate = 0.9; if (VOICE) u.voice = VOICE;
      speechSynthesis.speak(u);
    } catch (e) { }
  }
  var toastT = 0;
  function toast(h) {
    var t = $('#toast'); if (!t) { t = document.createElement('div'); t.id = 'toast'; t.className = 'toast'; document.body.appendChild(t); }
    t.innerHTML = h; t.className = 'toast show'; clearTimeout(toastT); toastT = setTimeout(function () { t.className = 'toast'; }, 2400);
  }
  function burst(el) {
    if (reduced || !el) return;
    var r = el.getBoundingClientRect(), fx = $('#fx'), cols = ['var(--green)', 'var(--amber)', 'var(--logo)', 'var(--blue)'];
    for (var i = 0; i < 14; i++) {
      var p = document.createElement('i'); p.className = 'pt'; p.style.left = (r.left + r.width / 2) + 'px'; p.style.top = (r.top + r.height / 2) + 'px'; p.style.background = cols[i % 4];
      fx.appendChild(p);
      var a = Math.random() * Math.PI * 2, d = 40 + Math.random() * 70;
      var an = p.animate([{ transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }, { transform: 'translate(calc(-50% + ' + Math.cos(a) * d + 'px),calc(-50% + ' + Math.sin(a) * d + 'px)) scale(.3)', opacity: 0 }], { duration: 650 + Math.random() * 300, easing: 'cubic-bezier(.2,.8,.2,1)' });
      an.onfinish = (function (n) { return function () { n.remove(); }; })(p);
    }
  }

  /* ---------- 화면 이동 ---------- */
  var SCREENS = {}, AFTER = {}, view = { name: 'home', p: {} };
  function go(name, p, replace) {
    view = { name: name, p: p || {} };
    try { history[replace ? 'replaceState' : 'pushState']({ v: name, p: p || {} }, ''); } catch (e) { }
    show();
  }
  function show() {
    stopBolt();
    var f = SCREENS[view.name] || SCREENS.home;
    document.documentElement.classList.toggle('homev', view.name === 'home');
    app.innerHTML = '<div class="view v-' + view.name + '">' + f(view.p) + '</div>';
    window.scrollTo(0, 0);
    if (AFTER[view.name]) AFTER[view.name](view.p);
  }
  window.addEventListener('popstate', function (e) {
    if ($('.sheet.show')) { closeSheet(); }
    var st = e.state; view = st && st.v ? { name: st.v, p: st.p || {} } : { name: 'home', p: {} };
    if (view.name === 'quiz' && !R) view = { name: 'home', p: {} };
    if (view.name === 'bolt' && !B) view = { name: 'home', p: {} };
    show();
  });
  function ring(p, size, stroke) {
    var r = (size - stroke) / 2, c = 2 * Math.PI * r;
    return '<svg class="ring" width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '"><circle class="rbg" cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" stroke-width="' + stroke + '"/><circle class="rfg" cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" stroke-width="' + stroke + '" stroke-dasharray="' + c + '" stroke-dashoffset="' + c * (1 - p) + '" data-c="' + c + '"/></svg>';
  }
  function bar(p) { return '<span class="bar"><i style="width:' + Math.round(p * 100) + '%"></i></span>'; }
  function topbar(title, sub) {
    return '<header class="top"><button class="ibtn" data-act="back" aria-label="뒤로">' + ic('back') + '</button><div class="ttl"><b>' + esc(title) + '</b>' + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</div><span class="ibsp"></span></header>';
  }
  function scopeChips() {
    var items = [['all', '전체']].concat(UNITS.map(function (u) { return [u.id, u.short]; })).concat([['hl', '노란 칠'], ['iq', 'Quote']]);
    return '<div class="chips" role="tablist">' + items.map(function (x) {
      return '<button class="chip' + (S.scope === x[0] ? ' on' : '') + (x[0] === 'hl' ? ' chl' : '') + '" role="tab" aria-selected="' + (S.scope === x[0]) + '" data-act="scope" data-v="' + x[0] + '">' + esc(x[1]) + '</button>';
    }).join('') + '</div>';
  }
  function logoSvg() { return '<svg viewBox="0 0 48 48" aria-hidden="true"><rect class="lg-bg" width="48" height="48" rx="14"/><path class="lg-in" d="M24 39c-6.6 0-11-4.4-11-10.3 0-6.8 6.2-10.1 6.8-17.6 4.4 2.7 6.1 6.8 5.8 10.5 1.7-1 2.9-2.7 3.2-4.9 3.4 2.9 6.2 7.1 6.2 12 0 5.9-4.4 10.3-11 10.3z"/><path class="lg-in2" d="M24 35.5c-2.8 0-4.6-1.8-4.6-4.2 0-2.7 2.4-4.1 2.7-7.1 1.9 1.1 2.6 2.8 2.5 4.3.7-.4 1.2-1.1 1.3-2 1.4 1.2 2.7 2.9 2.7 4.8 0 2.4-1.8 4.2-4.6 4.2z"/></svg>'; }

  /* ---------- 홈 ---------- */
  function tile(act, icon, name, desc, badge, cls) {
    return '<button class="tile card ' + (cls || '') + '" data-act="' + act + '"><span class="tic">' + ic(icon) + '</span>' + (badge ? '<span class="tbadge">' + badge + '</span>' : '') + '<b>' + name + '</b><small>' + desc + '</small></button>';
  }
  SCREENS.home = function () {
    var ws = scopeWords(), ln = learned(ws), m = mastery(ws), unseen = ws.filter(function (e) { return !S.w[e.id]; }).length;
    var now = Date.now(), due = ws.filter(function (e) { var s = S.w[e.id]; return s && s.b > 0 && s.d <= now; }).length;
    var wr = wrongList(ws).length, mk = markList().filter(function (e) { return inScope(e); }).length;
    var h = '<header class="hhead"><div class="brand"><span class="logo">' + logoSvg() + '</span><div><b>한 입 단어</b><small>Fahrenheit 451 · Part 2·3</small></div></div>' +
      '<div class="hbtns"><button class="ibtn" data-act="sound" aria-label="효과음">' + ic(S.set.sound ? 'snd' : 'mute') + '</button><button class="ibtn" data-act="settings" aria-label="설정">' + ic('gear') + '</button></div></header>';
    h += scopeChips();
    h += '<div class="hgrid"><div class="hcl">';
    h += '<section class="hero card"><div class="hring">' + ring(m, 112, 11) + '<div class="hnum"><b><span id="hpct">' + Math.round(m * 100) + '</span><small>%</small></b><span>외운 정도</span></div></div>' +
      '<div class="hstats"><div><span>완전히 외운 단어</span><b>' + ln + '<small>/' + ws.length + '</small></b></div><div><span>오늘 푼 단어</span><b>' + (S.days[today()] || 0) + '</b></div><div><span>연속</span><b>' + streak() + '<small>일</small></b></div></div>' +
      '<button class="big primary" data-act="mix">' + ic('play') + '<span>한 판 하기<small>10단어 · 약 2분</small></span></button>' +
      '<p class="hint">' + (due ? '복습할 때가 된 단어 ' + due + '개' + (unseen ? ' · ' : '') : '') + (unseen ? '새 단어 ' + unseen + '개 남았어요' : (due ? '' : '모두 한 번씩 봤어요. 복습으로 굳혀요')) + '</p></section>';
    h += '<section class="tiles">' +
      tile('cards', 'cards', '카드 넘기기', '단어 보고 뜻 떠올리기') +
      tile('mmean', 'ko', '뜻 고르기', '영어 보고 뜻 고르기') +
      tile('mword', 'en', '단어 고르기', '뜻 보고 영어 고르기') +
      tile('mspell', 'pen', '철자 쓰기', '뜻 보고 직접 쓰기') +
      tile('bolt', 'bolt', '번개 O/X', '60초 동안 몇 개?', S.best.bolt ? '최고 ' + S.best.bolt : '') +
      tile('match', 'link', '짝 맞추기', '6쌍 빨리 잇기', S.best.match ? (S.best.match / 1000).toFixed(1) + '초' : '') +
      tile('wrong', 'redo', '오답 노트', wr ? wr + '개 다시 보기' : '틀린 단어 다시', wr ? String(wr) : '', wr ? 'hot' : '') +
      tile('marks', 'flag', '헷갈리는 단어', mk ? mk + '개 모음' : '깃발로 모아 두기') +
      tile('list', 'book', '단어장', '프린트 순서대로 보기', '', 'wide') +
      '</section></div><div class="hcr">';
    h += UNITS.filter(function (u) { return S.scope === 'all' || S.scope === u.id || S.scope === 'hl' || S.scope === 'iq'; }).map(function (u) {
      var secs = u.secs.map(function (s) { return { s: s, ws: s.ids.map(function (id) { return WI[id]; }).filter(function (e) { return inScope(e); }) }; }).filter(function (x) { return x.ws.length; });
      if (!secs.length) return '';
      var all = []; secs.forEach(function (x) { x.ws.forEach(function (e) { if (all.indexOf(e) < 0) all.push(e); }); });
      return '<div class="unit card c-' + u.color + '"><div class="uh"><span class="dot"></span><b>' + esc(u.name) + '</b><span class="upct">' + learned(all) + '/' + all.length + '</span></div>' +
        '<div class="secs">' + secs.map(function (x) {
          var l = learned(x.ws), done = l === x.ws.length;
          return '<button class="sec' + (done ? ' done' : '') + '" data-act="sec" data-k="' + x.s.key + '"><span class="sn">' + esc(x.s.n) + '</span><span class="sw">' + esc(x.ws.slice(0, 3).map(function (e) { return e.w; }).join(', ')) + (x.ws.length > 3 ? ' …' : '') + '</span>' + bar(l / x.ws.length) + '<span class="sc">' + l + '/' + x.ws.length + '</span></button>';
        }).join('') + '</div></div>';
    }).join('');
    h += '</div></div>';
    return h;
  };
  AFTER.home = function () {
    var r = $('.hero .rfg');
    if (r && !reduced) { var off = r.getAttribute('stroke-dashoffset'); r.setAttribute('stroke-dashoffset', r.dataset.c); r.getBoundingClientRect(); requestAnimationFrame(function () { r.setAttribute('stroke-dashoffset', off); }); }
  };

  /* ---------- 문제 만들기 ---------- */
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function distract(e, n) {
    var pool = W.filter(function (x) { return !clash(e, x); });
    var sameU = pool.filter(function (x) { return x.refs[0].u === e.refs[0].u; });
    var a = shuffle(sameU.filter(function (x) { return x.pos === e.pos; })), b = shuffle(pool.filter(function (x) { return x.pos === e.pos; })), c = shuffle(pool);
    var out = [];
    a.concat(b, c).forEach(function (x) { if (out.length < n && out.indexOf(x) < 0 && out.every(function (y) { return !clash(x, y); })) out.push(x); });
    return out;
  }
  function kindFor(e, forced) {
    if (forced === 'spell' && !e.sp) return 'word';
    if (forced) return forced;
    var b = box(e.id);
    if (b < 1) return 'mean';
    if (b === 1) return 'word';
    if (b === 2) return e.sp ? 'spell' : 'mean';
    var ks = e.sp ? ['mean', 'word', 'spell', 'spell'] : ['mean', 'word'];
    return ks[Math.floor(Math.random() * ks.length)];
  }
  function makeQ(e, forced) {
    var kd = kindFor(e, forced), q = { e: e, k: kd };
    if (kd !== 'spell') q.o = shuffle([e].concat(distract(e, 3)));
    return q;
  }
  function pickFor(pool, n) {
    var now = Date.now();
    var wrong = pool.filter(function (e) { var s = S.w[e.id]; return s && s.b === 0; }).sort(function (a, b) { return S.w[a.id].l - S.w[b.id].l; });
    var due = pool.filter(function (e) { var s = S.w[e.id]; return s && s.b > 0 && s.d <= now; }).sort(function (a, b) { return S.w[a.id].d - S.w[b.id].d; });
    var news = pool.filter(function (e) { return !S.w[e.id]; }).sort(function (a, b) { return a.n - b.n; });
    var out = wrong.slice(0, 4);
    due.forEach(function (e) { if (out.length < Math.ceil(n * 0.7) && out.indexOf(e) < 0) out.push(e); });
    news.forEach(function (e) { if (out.length < n && out.indexOf(e) < 0) out.push(e); });
    if (out.length < n) {
      var rest = pool.filter(function (e) { return out.indexOf(e) < 0; }).sort(function (a, b) { return (box(a.id) - box(b.id)) || ((S.w[a.id] ? S.w[a.id].d : 0) - (S.w[b.id] ? S.w[b.id].d : 0)); });
      rest.forEach(function (e) { if (out.length < n) out.push(e); });
    }
    return shuffle(out);
  }
  var R = null;
  function startRound(mode, p) {
    p = p || {};
    var list = [], title = '한 판', forced = null, pool = scopeWords();
    if (mode === 'mix') { list = pickFor(pool, 10); title = '한 판 · ' + scopeName(); }
    else if (mode === 'mean' || mode === 'word' || mode === 'spell') {
      forced = mode; if (mode === 'spell') pool = pool.filter(function (e) { return e.sp; });
      list = pickFor(pool, 10); title = mode === 'mean' ? '뜻 고르기' : mode === 'word' ? '단어 고르기' : '철자 쓰기';
    }
    else if (mode === 'sec') { var s = SEC[p.k]; var ws = s.ids.map(function (id) { return WI[id]; }); list = ws.length > 15 ? pickFor(ws, 15) : shuffle(ws); title = UI[s.u].short + ' · ' + s.n; }
    else if (mode === 'wrong') { list = shuffle(wrongList(pool)).slice(0, 15); title = '오답 다시 풀기'; }
    else if (mode === 'marks') { list = shuffle(markList().filter(function (e) { return inScope(e); })).slice(0, 15); title = '헷갈리는 단어'; }
    if (!list.length) { toast('풀 단어가 없어요'); return; }
    R = { mode: mode, p: p, title: title, list: list.map(function (e) { return makeQ(e, forced); }), i: 0, ok: 0, done: [], wrong: [], combo: 0 };
    go('quiz', {});
  }

  /* ---------- 문제 화면 ---------- */
  function markList() { return Object.keys(S.mark || {}).map(function (id) { return WI[id]; }).filter(Boolean).sort(function (a, b) { return S.mark[b.id] - S.mark[a.id]; }); }
  function markBtn(e) { var on = !!S.mark[e.id]; return '<button class="mkb' + (on ? ' on' : '') + '" data-act="mark" data-id="' + e.id + '" aria-pressed="' + on + '" aria-label="헷갈리는 단어">' + ic('flag') + '<span>' + (on ? '헷갈려요' : '헷갈려요') + '</span></button>'; }
  function where(e) { return e.refs.map(function (r) { return UI[r.u].short + ' ' + r.n; }).filter(function (x, i, a) { return a.indexOf(x) === i; }).join(' · '); }
  function tags(e) { return (e.hl ? '<span class="tag thl">노란 칠</span>' : '') + (e.iq ? '<span class="tag tiq">' + ic('quote') + 'Quote</span>' : ''); }
  SCREENS.quiz = function () {
    if (!R) return SCREENS.home();
    return '<header class="top qtop"><button class="ibtn" data-act="quit" aria-label="그만하기">' + ic('x') + '</button><div class="qprog"><span class="bar"><i id="qbar" style="width:0"></i></span><small id="qnum"></small></div><span class="ibsp combo" id="combo"></span></header><div id="qa"></div>';
  };
  AFTER.quiz = function () { renderQ(); };
  function renderQ() {
    var q = R.list[R.i], e = q.e, h = '';
    $('#qbar').style.width = (R.i / R.list.length * 100) + '%';
    $('#qnum').textContent = (R.i + 1) + ' / ' + R.list.length;
    var lbl = q.k === 'mean' ? '알맞은 뜻은?' : q.k === 'word' ? '알맞은 단어는?' : '영어로 써 보세요';
    h += '<div class="qcard card' + (q.k === 'mean' ? ' en' : '') + '"><div class="qk"><span>' + lbl + '</span>' + tags(e) + '</div>';
    if (q.k === 'mean') h += '<div class="qw"><span class="enw">' + esc(e.w) + '</span><button class="say" data-act="say" data-w="' + esc(e.w) + '" aria-label="발음 듣기">' + ic('say') + '</button></div>';
    else h += '<div class="qm">' + esc(e.m) + '</div>';
    h += '<div class="qwhere">' + esc(where(e)) + '</div></div>';
    if (q.k === 'spell') {
      var hint = e.w.replace(/’/g, "'").split('').map(function (c, i) { return /[A-Za-z]/.test(c) ? (i === 0 || /[ -]/.test(e.w[i - 1]) ? c : '_') : c; }).join('');
      h += '<div class="spell"><div class="shint" id="shint">' + esc(hint).replace(/_/g, '<i></i>') + '</div>' +
        '<input id="spin" class="spin" type="text" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done" inputmode="latin" placeholder="여기에 쓰기" aria-label="영어 단어">' +
        '<div class="srow2"><button class="big ghost sm" data-act="giveup">모르겠어요</button><button class="big primary sm" data-act="spok">확인</button></div></div>';
    } else {
      h += '<div class="choices">' + q.o.map(function (o, i) {
        return '<button class="ch' + (q.k === 'word' ? ' enc' : '') + '" data-act="pick" data-i="' + i + '"><span class="cn">' + (i + 1) + '</span><span class="ct">' + esc(q.k === 'mean' ? o.m : o.w) + '</span></button>';
      }).join('') + '<button class="ch idk" data-act="pick" data-i="-1"><span class="ct">잘 모르겠어요</span></button></div>';
    }
    $('#qa').innerHTML = h;
    $('#qa').classList.remove('qin'); void $('#qa').offsetWidth; $('#qa').classList.add('qin');
    if (q.k === 'mean' && S.set.speak) speak(e.w);
    if (q.k === 'spell') { var inp = $('#spin'); if (inp && !('ontouchstart' in window)) inp.focus(); }
  }
  function lev(a, b) {
    var m = a.length, n = b.length, d = [], i, j; for (i = 0; i <= m; i++) { d[i] = [i]; } for (j = 0; j <= n; j++) d[0][j] = j;
    for (i = 1; i <= m; i++) for (j = 1; j <= n; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[m][n];
  }
  function spNorm(s) { return nw(s).replace(/[^a-z' -]/g, '').replace(/-/g, ' ').replace(/\s+/g, ' ').trim(); }
  function onPick(i) {
    var q = R.list[R.i]; if (q.answered) return; q.answered = true;
    var ok = i >= 0 && q.o[i] === q.e;
    $$('.choices .ch').forEach(function (b, j) {
      b.disabled = true;
      if (j < q.o.length && q.o[j] === q.e) b.classList.add('right');
      else if (j === i) b.classList.add('wrongc');
      else b.classList.add('dim');
    });
    answer(ok, i >= 0 && !ok ? q.o[i] : null);
  }
  function onSpell(give) {
    var q = R.list[R.i]; if (q.answered) return;
    var inp = $('#spin'), v = inp ? inp.value : '';
    if (!give && !v.trim()) { inp.focus(); return; }
    q.answered = true;
    var a = spNorm(q.e.w), g = spNorm(v), ok = g === a, near = false;
    if (!ok && !give && a.length >= 5 && lev(a, g) === 1) { ok = true; near = true; }
    inp.disabled = true; inp.classList.add(ok ? (near ? 'near' : 'right') : 'wrongc');
    $$('.spell button').forEach(function (b) { b.disabled = true; });
    $('#shint').innerHTML = '<span class="ans">' + esc(q.e.w) + '</span>';
    answer(ok, null, near ? v : (give ? null : (v || null)), true);
  }
  function answer(ok, wrongE, typed, isSpell) {
    var q = R.list[R.i], e = q.e;
    record(e, ok);
    if (ok) { R.ok++; R.combo++; SND.ok(); vib(12); } else { R.combo = 0; R.wrong.push(e); SND.no(); vib([30, 40, 30]); }
    var c = $('#combo'); if (c) c.innerHTML = R.combo >= 3 ? ic('flame') + R.combo : '';
    if (ok && R.combo >= 3) c.classList.add('pop');
    showSheet(q, ok, wrongE, typed, isSpell);
  }
  function showSheet(q, ok, wrongE, typed, isSpell) {
    var e = q.e, others = (BYW[nw(e.w)] || []).filter(function (x) { return x !== e; });
    var h = '<div class="sh-in"><div class="sh-h"><span class="sh-badge">' + ic(ok ? 'check' : 'x') + '</span><b>' + (ok ? (typed ? '거의 맞았어요! 철자를 확인해요' : pick(['맞았어요', '좋아요', '정확해요'])) : '이렇게 외워요') + '</b>' + markBtn(e) + '</div>' +
      '<div class="sh-w"><span class="enw">' + esc(e.w) + '</span><button class="say" data-act="say" data-w="' + esc(e.w) + '" aria-label="발음 듣기">' + ic('say') + '</button></div><div class="sh-m">' + esc(e.m) + '</div>';
    if (typed && isSpell) h += '<p class="sh-x">내가 쓴 것: <s>' + esc(typed) + '</s></p>';
    if (wrongE) h += '<p class="sh-x">고른 것: <b>' + esc(wrongE.w) + '</b> = ' + esc(wrongE.m) + '</p>';
    if (others.length) h += '<p class="sh-x">다른 뜻으로도 나와요: ' + others.map(function (x) { return esc(x.m) + ' <small>(' + esc(where(x)) + ')</small>'; }).join(' / ') + '</p>';
    h += '<p class="sh-where">' + esc(where(e)) + tags(e) + '</p>';
    h += '<button class="big primary" data-act="next" id="nextb">' + (R.i + 1 >= R.list.length ? '결과 보기' : '다음') + '</button></div>';
    var sh = $('#sheet'); if (!sh) { sh = document.createElement('div'); sh.id = 'sheet'; document.body.appendChild(sh); }
    sh.className = 'sheet ' + (ok ? 'ok' : 'no'); sh.innerHTML = h;
    requestAnimationFrame(function () { sh.classList.add('show'); });
    if (ok && S.set.auto && !typed) { clearTimeout(R.autoT); R.autoT = setTimeout(function () { if (R && view.name === 'quiz' && R.list[R.i] === q) next(); }, others.length ? 1700 : 1000); }
  }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function closeSheet() { var sh = $('#sheet'); if (sh) { sh.classList.remove('show'); } }
  function next() {
    if (!R) return; clearTimeout(R.autoT);
    closeSheet();
    R.i++;
    if (R.i >= R.list.length) { SND.done(); go('result', {}, true); return; }
    renderQ();
  }
  SCREENS.result = function () {
    if (!R) return SCREENS.home();
    var n = R.list.length, p = R.ok / n, st = p >= 0.95 ? 3 : p >= 0.7 ? 2 : p >= 0.4 ? 1 : 0;
    var wr = R.wrong.filter(function (e, i, a) { return a.indexOf(e) === i; });
    return '<div class="res"><div class="stars">' + [0, 1, 2].map(function (i) { return '<i class="' + (i < st ? 'on' : '') + '" style="--d:' + i + '">' + ic('star') + '</i>'; }).join('') + '</div>' +
      '<div class="rscore"><b id="rs">' + R.ok + '</b><small>/' + n + '</small></div><p class="rmsg">' + (p === 1 ? '전부 맞았어요!' : p >= 0.7 ? '잘했어요. 틀린 것만 한 번 더 봐요' : '틀린 단어는 오답 노트에 모아 뒀어요') + '</p>' +
      (wr.length ? '<div class="rwrong card"><h3>다시 볼 단어</h3>' + wr.map(function (e) { return '<div class="rw"><span class="enw">' + esc(e.w) + '</span><span>' + esc(e.m) + '</span></div>'; }).join('') + '</div>' : '') +
      '<div class="rbtns">' + (wr.length ? '<button class="big" data-act="redowrong">' + ic('redo') + '틀린 것만 다시</button>' : '') + '<button class="big primary" data-act="again">' + ic('play') + '한 판 더</button><button class="big ghost" data-act="home">홈으로</button></div></div>';
  };
  AFTER.result = function () { if (R && R.ok / R.list.length >= 0.7) setTimeout(function () { burst($('.rscore')); }, 300); };

  /* ---------- 카드 넘기기 ---------- */
  var CD = null;
  function startCards(list, title) {
    if (!list.length) { toast('볼 단어가 없어요'); return; }
    CD = { list: list, i: 0, flip: false, know: 0, dont: [], title: title, rev: false };
    go('cards', {});
  }
  SCREENS.cards = function () {
    if (!CD) return SCREENS.home();
    return '<header class="top qtop"><button class="ibtn" data-act="back" aria-label="닫기">' + ic('x') + '</button><div class="qprog"><span class="bar"><i id="cbar"></i></span><small id="cnum"></small></div><button class="ibtn" data-act="cdir" aria-label="앞뒤 바꾸기" title="앞면 바꾸기">' + ic('redo') + '</button></header><div id="cwrap"></div>';
  };
  AFTER.cards = function () { paintCard(); };
  function paintCard() {
    var w = $('#cwrap'); if (!w || !CD) return;
    if (CD.i >= CD.list.length) {
      w.innerHTML = '<div class="res"><div class="rscore"><b>' + CD.know + '</b><small>/' + CD.list.length + '</small></div><p class="rmsg">알아요를 누른 단어</p>' +
        (CD.dont.length ? '<div class="rwrong card"><h3>몰라요 한 단어</h3>' + CD.dont.map(function (e) { return '<div class="rw"><span class="enw">' + esc(e.w) + '</span><span>' + esc(e.m) + '</span></div>'; }).join('') + '</div>' : '') +
        '<div class="rbtns">' + (CD.dont.length ? '<button class="big" data-act="cdont">' + ic('cards') + '몰라요만 다시 넘기기</button><button class="big" data-act="cdontq">' + ic('play') + '몰라요 단어 문제로 풀기</button>' : '') + '<button class="big ghost" data-act="home">홈으로</button></div></div>';
      $('#cbar').style.width = '100%'; $('#cnum').textContent = '끝'; return;
    }
    var e = CD.list[CD.i], front = CD.rev ? '<div class="fm">' + esc(e.m) + '</div>' : '<div class="fw enw">' + esc(e.w) + '</div>', back = CD.rev ? '<div class="fw enw">' + esc(e.w) + '</div>' : '<div class="fm">' + esc(e.m) + '</div>';
    $('#cbar').style.width = (CD.i / CD.list.length * 100) + '%'; $('#cnum').textContent = (CD.i + 1) + ' / ' + CD.list.length;
    w.innerHTML = '<button class="fcard' + (CD.flip ? ' flip' : '') + '" data-act="cflip" aria-label="뒤집기"><span class="fin"><span class="ff card">' + front + '<small class="fwhere">' + esc(where(e)) + '</small><span class="ftap">눌러서 뒤집기</span></span><span class="fb card">' + back + '<small class="fwhere">' + esc(where(e)) + '</small></span></span></button>' +
      '<div class="ctools"><button class="say" data-act="say" data-w="' + esc(e.w) + '" aria-label="발음 듣기">' + ic('say') + '</button>' + markBtn(e) + '</div>' +
      '<div class="cbtns"><button class="big" data-act="cno">몰라요</button><button class="big primary" data-act="cyes">알아요</button></div>';
    if (S.set.speak && !CD.rev) speak(e.w);
  }
  function cardAns(ok) {
    var e = CD.list[CD.i]; if (!e) return;
    if (ok) CD.know++; else { CD.dont.push(e); var s = S.w[e.id]; if (s && s.b > 0) { s.b = Math.max(0, s.b - 1); s.d = Date.now(); save(); } }
    CD.i++; CD.flip = false; SND.tap(); paintCard();
  }

  /* ---------- 번개 O/X ---------- */
  var B = null;
  SCREENS.bolt = function () {
    return '<header class="top qtop"><button class="ibtn" data-act="back" aria-label="그만하기">' + ic('x') + '</button><div class="qprog"><span class="bar tbar"><i id="btime" style="width:100%"></i></span><small id="bsc">0점</small></div><span class="ibsp"></span></header>' +
      '<div id="bwrap"><div class="bintro card"><span class="tic big">' + ic('bolt') + '</span><h2>번개 O/X</h2><p>단어와 뜻이 맞으면 O, 아니면 X.<br>60초 동안 최대한 많이! 틀리면 2초가 줄어요.</p><p class="hint">키보드: ← X · → O</p><button class="big primary" data-act="bgo">' + ic('play') + '시작</button></div></div>';
  };
  function stopBolt() { if (B && B.run) { B.run = false; cancelAnimationFrame(B.raf); } }
  function boltStart() {
    var pool = scopeWords(); if (pool.length < 6) pool = W;
    B = { pool: pool, ok: 0, no: 0, wrong: [], end: Date.now() + 60000, run: true, cur: null };
    nextBolt(); tickBolt();
  }
  function tickBolt() {
    if (!B || !B.run) return;
    var left = B.end - Date.now(), el = $('#btime');
    if (el) el.style.width = Math.max(0, left / 600) + '%';
    if (left <= 0) { endBolt(); return; }
    B.raf = requestAnimationFrame(tickBolt);
  }
  function nextBolt() {
    var e = B.pool[Math.floor(Math.random() * B.pool.length)], truth = Math.random() < 0.5, m = e.m;
    if (!truth) { var d = distract(e, 1)[0]; m = d.m; }
    B.cur = { e: e, m: m, t: truth };
    $('#bwrap').innerHTML = '<div class="bcard card"><div class="enw">' + esc(e.w) + '</div><div class="bm">' + esc(m) + '</div></div><div class="oxrow"><button class="oxb x" data-act="box" data-v="0" aria-label="X">X</button><button class="oxb o" data-act="box" data-v="1" aria-label="O">O</button></div>';
  }
  function boltAns(v) {
    if (!B || !B.run) return;
    var c = B.cur, ok = (v === 1) === c.t, card = $('.bcard');
    if (ok) { B.ok++; SND.ok(); vib(8); } else { B.no++; B.wrong.push(c.e); B.end -= 2000; SND.no(); vib([25, 30, 25]); }
    $('#bsc').textContent = B.ok + '점';
    if (card) card.classList.add(ok ? 'right' : 'wrongc');
    B.run = false;
    setTimeout(function () { if (!B) return; B.run = true; nextBolt(); tickBolt(); }, ok ? 180 : 650);
  }
  function endBolt() {
    B.run = false;
    var best = S.best.bolt || 0, nb = B.ok > best; if (nb) { S.best.bolt = B.ok; save(); }
    var wr = B.wrong.filter(function (e, i, a) { return a.indexOf(e) === i; });
    SND.done();
    $('#bwrap').innerHTML = '<div class="res"><div class="rscore"><b>' + B.ok + '</b><small>점</small></div><p class="rmsg">' + (nb ? '최고 기록이에요!' : '최고 ' + best + '점') + ' · 틀림 ' + B.no + '</p>' +
      (wr.length ? '<div class="rwrong card"><h3>틀린 단어</h3>' + wr.map(function (e) { return '<div class="rw"><span class="enw">' + esc(e.w) + '</span><span>' + esc(e.m) + '</span></div>'; }).join('') + '</div>' : '') +
      '<div class="rbtns"><button class="big primary" data-act="bgo">' + ic('redo') + '한 번 더</button><button class="big ghost" data-act="home">홈으로</button></div></div>';
    if (nb) burst($('.rscore'));
  }

  /* ---------- 짝 맞추기 ---------- */
  var M = null;
  function matchStart() {
    var pool = pickFor(scopeWords(), 12), set = [];
    pool.forEach(function (e) { if (set.length < 6 && set.every(function (y) { return !clash(e, y); })) set.push(e); });
    if (set.length < 3) { toast('단어가 모자라요'); return; }
    M = { set: set, L: shuffle(set), Rr: shuffle(set), sel: null, done: 0, miss: 0, t0: Date.now() };
    go('match', {});
  }
  SCREENS.match = function () {
    if (!M) return SCREENS.home();
    return topbar('짝 맞추기', '단어와 뜻을 차례로 눌러 이어요') + '<div class="mt"><div class="mcol">' + M.L.map(function (e) { return '<button class="mi enw" data-act="ml" data-id="' + e.id + '">' + esc(e.w) + '</button>'; }).join('') + '</div><div class="mcol">' +
      M.Rr.map(function (e) { return '<button class="mi" data-act="mr" data-id="' + e.id + '">' + esc(e.m) + '</button>'; }).join('') + '</div></div><p class="hint" id="mtime"></p>';
  };
  function onMatch(side, id, el) {
    if (!M || el.classList.contains('gone')) return;
    if (!M.sel || M.sel.side === side) {
      $$('.mi.sel').forEach(function (b) { b.classList.remove('sel'); });
      M.sel = { side: side, id: id, el: el }; el.classList.add('sel'); SND.tap(); return;
    }
    if (M.sel.id === id) {
      el.classList.add('gone'); M.sel.el.classList.add('gone'); M.sel.el.classList.remove('sel'); M.sel = null; M.done++; SND.ok(); vib(8);
      if (M.done === M.set.length) {
        var t = Date.now() - M.t0 + M.miss * 2000, best = S.best.match, nb = !best || t < best; if (nb) { S.best.match = t; save(); }
        SND.done();
        $('#mtime').innerHTML = '<b>' + (t / 1000).toFixed(1) + '초</b>' + (M.miss ? ' (틀림 ' + M.miss + '번 × 2초 포함)' : '') + (nb ? ' · 최고 기록!' : ' · 최고 ' + (best / 1000).toFixed(1) + '초') + '<br><button class="big primary sm" data-act="match">' + ic('redo') + '한 번 더</button>';
        if (nb) burst($('#mtime'));
      }
    } else {
      M.miss++; SND.no(); vib([20, 30, 20]);
      var a = M.sel.el; a.classList.remove('sel'); M.sel = null;
      [a, el].forEach(function (b) { b.classList.add('miss'); setTimeout(function () { b.classList.remove('miss'); }, 450); });
      var e = WI[id]; if (e && S.w[e.id] && S.w[e.id].b > 0) { /* 짝 맞추기는 기록을 바꾸지 않음 */ }
    }
  }

  /* ---------- 단어장 ---------- */
  var LV = { q: '', hide: '', open: {} };
  SCREENS.list = function () {
    return topbar('단어장', scopeName()) + scopeChips() +
      '<div class="lbar"><label class="lsearch">' + ic('search') + '<input id="lq" type="search" placeholder="영어나 뜻으로 찾기" value="' + esc(LV.q) + '" autocomplete="off" spellcheck="false"></label>' +
      '<div class="seg" role="group" aria-label="가리기"><button data-act="lhide" data-v="" class="' + (LV.hide === '' ? 'on' : '') + '">다 보기</button><button data-act="lhide" data-v="m" class="' + (LV.hide === 'm' ? 'on' : '') + '">뜻 가리기</button><button data-act="lhide" data-v="w" class="' + (LV.hide === 'w' ? 'on' : '') + '">영어 가리기</button></div></div>' +
      '<div id="lbody">' + listBody() + '</div>';
  };
  function listBody() {
    var q = LV.q.trim().toLowerCase(), h = '', n = 0;
    UNITS.forEach(function (u) {
      if (!(S.scope === 'all' || S.scope === u.id || S.scope === 'hl' || S.scope === 'iq')) return;
      var uh = '';
      u.secs.forEach(function (s) {
        var rows = s.ids.map(function (id) { return WI[id]; }).filter(function (e) { return inScope(e) && (!q || e.w.toLowerCase().indexOf(q) >= 0 || e.m.indexOf(q) >= 0); });
        if (!rows.length) return;
        n += rows.length;
        uh += '<div class="lsec card"><div class="lsh"><span class="sn">' + esc(s.n) + '</span><button class="tbtn" data-act="sec" data-k="' + s.key + '">' + ic('play') + '이 묶음 풀기</button></div>' + rows.map(function (e) {
          var b = box(e.id), st = b >= 3 ? 'ok' : b > 0 ? 'mid' : S.w[e.id] ? 'bad' : '', op = LV.open[e.id];
          return '<div class="lrow' + (e.hl ? ' hl' : '') + '"><span class="lst ' + st + '" title="' + (b >= 3 ? '외움' : b > 0 ? '외우는 중' : S.w[e.id] ? '틀림' : '아직') + '"></span>' +
            '<button class="lw enw' + (LV.hide === 'w' && !op ? ' cover' : '') + '" data-act="lopen" data-id="' + e.id + '"><span class="wt">' + esc(e.w) + '</span>' + (e.iq ? '<span class="qmark">' + ic('quote') + '</span>' : '') + '</button>' +
            '<button class="lm' + (LV.hide === 'm' && !op ? ' cover' : '') + '" data-act="lopen" data-id="' + e.id + '">' + esc(e.m) + '</button>' +
            '<button class="say sm" data-act="say" data-w="' + esc(e.w) + '" aria-label="발음 듣기">' + ic('say') + '</button><button class="lmk' + (S.mark[e.id] ? ' on' : '') + '" data-act="mark" data-id="' + e.id + '" aria-label="헷갈리는 단어">' + ic('flag') + '</button></div>';
        }).join('') + '</div>';
      });
      if (uh) h += '<h2 class="uhd c-' + u.color + '"><span class="dot"></span>' + esc(u.name) + '</h2>' + uh;
    });
    return h || '<p class="empty">찾는 단어가 없어요</p>';
  }
  function paintList() { var b = $('#lbody'); if (b) b.innerHTML = listBody(); }

  /* ---------- 오답·헷갈리는 단어 ---------- */
  function wordRows(list, act) {
    return list.map(function (e) {
      var s = S.w[e.id];
      return '<div class="wrow card"><div><span class="enw">' + esc(e.w) + '</span><button class="say sm" data-act="say" data-w="' + esc(e.w) + '" aria-label="발음 듣기">' + ic('say') + '</button><p>' + esc(e.m) + '</p><small>' + esc(where(e)) + (s && s.x ? ' · 틀림 ' + s.x + '번' : '') + '</small></div>' + (act === 'mark' ? '<button class="lmk on" data-act="mark" data-id="' + e.id + '" aria-label="빼기">' + ic('flag') + '</button>' : '') + '</div>';
    }).join('');
  }
  SCREENS.wrong = function () {
    var list = wrongList(scopeWords()).sort(function (a, b) { return S.w[b.id].x - S.w[a.id].x; });
    return topbar('오답 노트', scopeName()) + scopeChips() + (list.length ? '<div class="lead2"><p>틀린 단어 <b>' + list.length + '</b>개. 세 번 연달아 맞히면(외움) 저절로 빠져요.</p><div class="rbtns row"><button class="big primary sm" data-act="wquiz">' + ic('play') + '문제로 풀기</button><button class="big sm" data-act="wcards">' + ic('cards') + '카드로 보기</button></div></div>' + wordRows(list) : '<p class="empty">틀린 단어가 없어요</p>');
  };
  SCREENS.marks = function () {
    var list = markList().filter(function (e) { return inScope(e); });
    return topbar('헷갈리는 단어', scopeName()) + scopeChips() + (list.length ? '<div class="lead2"><p><b>' + list.length + '</b>개. 문제 풀다가 깃발을 누르면 여기에 모여요.</p><div class="rbtns row"><button class="big primary sm" data-act="mquiz">' + ic('play') + '문제로 풀기</button><button class="big sm" data-act="mcards">' + ic('cards') + '카드로 보기</button></div></div>' + wordRows(list, 'mark') : '<p class="empty">문제나 단어장에서 ' + ic('flag') + ' 깃발을 누르면 여기에 모여요</p>');
  };

  /* ---------- 설정 ---------- */
  SCREENS.settings = function () {
    function sw(k, label, desc) { return '<label class="srow"><span><b>' + label + '</b><small>' + desc + '</small></span><input type="checkbox" class="tog" data-set="' + k + '"' + (S.set[k] ? ' checked' : '') + '></label>'; }
    var tot = Object.keys(S.w).length;
    return topbar('설정') + '<div class="sets card">' +
      sw('sound', '효과음', '맞히고 틀릴 때 소리') + sw('vib', '진동', '지원하는 기기만') + sw('speak', '발음 저절로 듣기', '영어 단어가 나오면 읽어 줘요') + sw('auto', '맞히면 바로 다음', '맞힌 문제는 잠깐 보여 주고 넘어가요') + sw('big', '큰 글씨', '') +
      '<div class="srow"><span><b>화면</b><small>밝게, 어둡게, 기기 따라</small></span><div class="seg">' + [['auto', '자동'], ['light', '밝게'], ['dark', '어둡게']].map(function (x) { return '<button data-act="theme" data-v="' + x[0] + '" class="' + (S.set.theme === x[0] ? 'on' : '') + '">' + x[1] + '</button>'; }).join('') + '</div></div></div>' +
      '<div class="sets card"><div class="srow"><span><b>기록</b><small>푼 단어 ' + tot + '개 · 이 기기에만 저장돼요</small></span><button class="big sm ghost danger" data-act="reset">전체 초기화</button></div></div>' +
      '<p class="foot">ICPA 11기 Fahrenheit 451 VOCA (Part 2 Summary · Part 2 · Part 3 Summary · Part 3 Burning Bright) · 단어 ' + W.length + '개</p>';
  };
  function applyTheme() {
    var r = document.documentElement;
    if (S.set.theme === 'auto') r.removeAttribute('data-theme'); else r.setAttribute('data-theme', S.set.theme);
    r.classList.toggle('big', !!S.set.big);
    try { var dark = S.set.theme === 'dark' || (S.set.theme === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches); $('meta[name="theme-color"]').content = dark ? '#151316' : '#F4EEE4'; } catch (e) { }
  }
  applyTheme();

  /* ---------- 누르기 ---------- */
  var resetArm = 0;
  document.addEventListener('click', function (ev) {
    var el = ev.target.closest('[data-act]'); if (!el) return;
    var d = el.dataset, act = d.act;
    switch (act) {
      case 'back': if (history.length > 1 && history.state && history.state.v !== 'home') history.back(); else go('home', {}, true); break;
      case 'home': R = null; go('home', {}, true); break;
      case 'quit': if (!R || R.i === 0 || confirm('그만할까요? 푼 문제는 기록돼요.')) { closeSheet(); R = null; go('home', {}, true); } break;
      case 'scope': S.scope = d.v; save(); var y = window.scrollY; show(); if (view.name !== 'home') window.scrollTo(0, y); var c = $('.chip.on'); if (c) c.scrollIntoView({ inline: 'center', block: 'nearest' }); break;
      case 'sound': S.set.sound = !S.set.sound; save(); el.innerHTML = ic(S.set.sound ? 'snd' : 'mute'); if (S.set.sound) SND.ok(); break;
      case 'settings': go('settings'); break;
      case 'mix': startRound('mix'); break;
      case 'mmean': startRound('mean'); break;
      case 'mword': startRound('word'); break;
      case 'mspell': startRound('spell'); break;
      case 'sec': startRound('sec', { k: d.k }); break;
      case 'again': if (R) { var m = R.mode, p = R.p; startRound(m === 'wrong' || m === 'marks' ? 'mix' : m, p); } break;
      case 'redowrong': if (R) { var wr = R.wrong.filter(function (e, i, a) { return a.indexOf(e) === i; }); R = { mode: 'mix', p: {}, title: '틀린 것', list: shuffle(wr).map(function (e) { return makeQ(e, 'mean'); }), i: 0, ok: 0, wrong: [], combo: 0 }; go('quiz', {}, true); } break;
      case 'pick': onPick(+d.i); break;
      case 'spok': onSpell(false); break;
      case 'giveup': onSpell(true); break;
      case 'next': next(); break;
      case 'say': ev.stopPropagation(); speak(d.w); break;
      case 'mark': {
        var on = !S.mark[d.id]; if (on) S.mark[d.id] = Date.now(); else delete S.mark[d.id]; save();
        $$('[data-act="mark"][data-id="' + d.id + '"]').forEach(function (b) { b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
        toast(on ? '헷갈리는 단어에 넣었어요' : '헷갈리는 단어에서 뺐어요'); vib(8);
        if (view.name === 'marks' && !on) { var row = el.closest('.wrow'); if (row) row.remove(); }
        break;
      }
      case 'cards': startCards(pickFor(scopeWords(), 20), '카드 넘기기'); break;
      case 'cflip': CD.flip = !CD.flip; el.classList.toggle('flip', CD.flip); if (CD.flip && CD.rev && S.set.speak) speak(CD.list[CD.i].w); break;
      case 'cyes': cardAns(true); break;
      case 'cno': cardAns(false); break;
      case 'cdir': CD.rev = !CD.rev; CD.flip = false; paintCard(); toast(CD.rev ? '뜻을 보고 영어를 떠올려요' : '영어를 보고 뜻을 떠올려요'); break;
      case 'cdont': startCards(shuffle(CD.dont), '몰라요 다시'); break;
      case 'cdontq': { var l = CD.dont; R = { mode: 'mix', p: {}, title: '몰라요 단어', list: shuffle(l).map(function (e) { return makeQ(e, 'mean'); }), i: 0, ok: 0, wrong: [], combo: 0 }; go('quiz', {}, true); break; }
      case 'bolt': B = null; go('bolt'); break;
      case 'bgo': if (view.name !== 'bolt') go('bolt'); boltStart(); break;
      case 'box': boltAns(+d.v); break;
      case 'match': matchStart(); break;
      case 'ml': onMatch('l', d.id, el); break;
      case 'mr': onMatch('r', d.id, el); break;
      case 'list': go('list'); break;
      case 'lhide': LV.hide = d.v; LV.open = {}; $$('.lbar .seg button').forEach(function (b) { b.classList.toggle('on', b.dataset.v === d.v); }); paintList(); break;
      case 'lopen': if (LV.hide) { LV.open[d.id] = !LV.open[d.id]; $$('[data-act="lopen"][data-id="' + d.id + '"]').forEach(function (b) { b.classList.toggle('cover', !LV.open[d.id] && ((LV.hide === 'w' && b.classList.contains('lw')) || (LV.hide === 'm' && b.classList.contains('lm')))); }); } break;
      case 'wrong': go('wrong'); break;
      case 'marks': go('marks'); break;
      case 'wquiz': startRound('wrong'); break;
      case 'mquiz': startRound('marks'); break;
      case 'wcards': startCards(shuffle(wrongList(scopeWords())), '오답 카드'); break;
      case 'mcards': startCards(shuffle(markList().filter(function (e) { return inScope(e); })), '헷갈리는 단어'); break;
      case 'theme': S.set.theme = d.v; save(); applyTheme(); show(); break;
      case 'reset':
        if (Date.now() - resetArm < 3000) { var keep = S.set; S = fresh(); S.set = keep; saveNow(); resetArm = 0; toast('전체 초기화했어요'); show(); }
        else { resetArm = Date.now(); toast('한 번 더 누르면 모든 기록을 지워요'); }
        break;
    }
  });
  document.addEventListener('change', function (e) {
    var t = e.target; if (t.dataset && t.dataset.set) { S.set[t.dataset.set] = t.checked; save(); applyTheme(); if (t.dataset.set === 'sound' && t.checked) SND.ok(); }
  });
  document.addEventListener('input', function (e) { if (e.target.id === 'lq') { LV.q = e.target.value; paintList(); } });
  document.addEventListener('keydown', function (e) {
    if (e.target.id === 'spin' && e.key === 'Enter') { e.preventDefault(); var q = R && R.list[R.i]; if (q && q.answered) next(); else onSpell(false); return; }
    if (e.target.tagName === 'INPUT') return;
    if (view.name === 'quiz' && R) {
      var q2 = R.list[R.i];
      if (q2.answered) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); next(); } return; }
      if (/^[1-4]$/.test(e.key) && q2.o) onPick(+e.key - 1);
    } else if (view.name === 'bolt' && B && B.run) {
      if (e.key === 'ArrowLeft' || e.key === 'x') boltAns(0); else if (e.key === 'ArrowRight' || e.key === 'o') boltAns(1);
    } else if (view.name === 'cards' && CD && CD.i < CD.list.length) {
      if (e.key === ' ') { e.preventDefault(); var fc = $('.fcard'); if (fc) fc.click(); } else if (e.key === 'ArrowRight') cardAns(true); else if (e.key === 'ArrowLeft') cardAns(false);
    }
  });
  try { matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applyTheme); } catch (e) { }

  /* ---------- 시작 ---------- */
  try { history.replaceState({ v: 'home', p: {} }, ''); } catch (e) { }
  show();
  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js', { scope: './' }).catch(function () { }); });
  }
  window.__f451 = { S: function () { return S; }, W: W, UNITS: UNITS, R: function () { return R; }, start: startRound, clash: clash, distract: distract };
})();
