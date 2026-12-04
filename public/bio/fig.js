/* 새싹 실험실: 노트 그림 (색은 CSS 변수). 화학 앱의 구조식 그리기(MOL)는 쓰지 않아서 빈 것으로 둔다. */
(function () {
  'use strict';
  window.MOL = { db: {}, has: function () { return false; }, svg: function () { return ''; }, ascii: function () { return ''; } };
  function t(x, y, s, c) { return '<text x="' + x + '" y="' + y + '" class="ft ' + (c || '') + '">' + s + '</text>'; }
  function box(x, y, w, h, c, r) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r == null ? 10 : r) + '" class="fill-' + c + '"/>'; }
  function ar(d, c) { return '<path class="fl ar ' + (c || '') + '" d="' + d + '"/>'; }
  var F = {};

  F.growth = function () {
    return '<svg class="fig" viewBox="0 0 340 200">' +
      ar('M40 180V14') + ar('M40 180H330') + t(26, 100, '개체 수', 's') + t(300, 196, '시간', 's') +
      '<path d="M40 176 C120 172 170 150 200 20" fill="none" stroke="var(--red)" stroke-width="2.5"/>' +
      '<path d="M40 176 C110 170 140 120 180 90 C220 62 270 58 326 56" fill="none" stroke="var(--blue)" stroke-width="2.5"/>' +
      '<line x1="40" y1="54" x2="326" y2="54" class="fl dash"/>' +
      t(186, 34, '이론적 (J자형)', 'cr r') + t(326, 40, '실제 (S자형)', 'cb r') + t(48, 48, '환경 수용력', 's l') +
      t(235, 120, '환경 저항', 's') + '</svg>';
  };
  F.cycle = function () {
    var a = '', b = '';
    for (var x = 0; x <= 280; x += 4) {
      var ya = 100 - 50 * Math.sin(x / 280 * 4 * Math.PI), yb = 130 - 30 * Math.sin((x - 30) / 280 * 4 * Math.PI);
      a += (x ? 'L' : 'M') + (40 + x) + ' ' + ya.toFixed(1);
      b += (x ? 'L' : 'M') + (40 + x) + ' ' + yb.toFixed(1);
    }
    return '<svg class="fig" viewBox="0 0 340 190">' + ar('M40 180V14') + ar('M40 180H330') + t(26, 100, '개체 수', 's') + t(300, 194, '시간', 's') +
      '<path d="' + a + '" fill="none" stroke="var(--green)" stroke-width="2.5"/><path d="' + b + '" fill="none" stroke="var(--red)" stroke-width="2.5"/>' +
      '<line x1="75" y1="20" x2="75" y2="180" class="fl dash"/><line x1="105" y1="20" x2="105" y2="180" class="fl dash"/>' +
      t(80, 44, 'A종 (피식자)', 's l') + t(110, 112, 'B종 (포식자)', 's l') + t(90, 16, '포식자의 최댓값이 늦게', 'xs') + '</svg>';
  };
  F.tree = function () {
    var names = ['침팬지', '개', '까치', '악어', '도마뱀'], xs = [40, 100, 170, 230, 300];
    var s = '<svg class="fig" viewBox="0 0 340 210">';
    names.forEach(function (n, i) { s += t(xs[i], 18, n, 'b'); });
    s += '<path class="fl" d="M40 28V70H100V28M70 70V150"/>';
    s += '<path class="fl" d="M170 28V70H230V28M200 70V110H300V28M250 110V150"/>';
    s += '<path class="fl" d="M70 150H250M160 150V190"/>';
    s += '<circle cx="70" cy="70" r="7" fill="none" stroke="var(--red)" stroke-width="2"/><circle cx="200" cy="70" r="7" fill="none" stroke="var(--red)" stroke-width="2"/><circle cx="250" cy="110" r="7" fill="none" stroke="var(--red)" stroke-width="2"/>';
    s += t(70, 92, '분기점 A', 'xs cr') + t(200, 92, '분기점 B', 'xs cr') + t(276, 128, '분기점 C', 'xs cr');
    s += box(120, 178, 80, 26, 'a', 8) + t(160, 195, '공통 조상', 's');
    return s + '</svg>';
  };
  F.snp = function () {
    var rows = [['A', 'r'], ['G', 'g'], ['T', 'b']], s = '<svg class="fig" viewBox="0 0 340 130">';
    rows.forEach(function (r, i) {
      var y = 30 + i * 36;
      s += t(30, y + 5, '사람 ' + (i + 1), 's');
      'GCA'.split('').forEach(function (c, j) { s += t(80 + j * 22, y + 5, c, ''); });
      s += box(138, y - 14, 26, 26, r[1], 6) + t(151, y + 5, r[0], 'b');
      'CGTTAGA'.split('').forEach(function (c, j) { s += t(180 + j * 22, y + 5, c, ''); });
    });
    return s + t(151, 126, 'SNP', 'cr') + '</svg>';
  };
  F.caffeine = function () {
    return '<svg class="fig" viewBox="0 0 340 150">' +
      '<path d="M20 120H320" stroke="var(--line2)" stroke-width="10"/>' + t(170, 145, '뇌세포의 세포막', 's') +
      box(60, 70, 60, 46, 'b', 12) + t(90, 98, '수용체', 'xs') + '<circle cx="90" cy="54" r="16" class="fill-g"/>' + t(90, 26, '아데노신 → 졸림', 's') +
      box(220, 70, 60, 46, 'b', 12) + t(250, 98, '수용체', 'xs') + '<circle cx="250" cy="54" r="16" class="fill-r"/>' + t(250, 26, '카페인이 대신 붙음 → 각성', 's') +
      '</svg>';
  };
  F.pcr = function () {
    var st = [['변성', '94~95 ℃', 'r', '수소 결합 끊김', '→ 단일 가닥'], ['프라이머 결합', '55~65 ℃', 'b', 'G+C 비율에 따라', '최적 온도 다름'], ['신장', '72 ℃', 'a', 'Taq 중합 효소가', '새 가닥 합성']], s = '<svg class="fig" viewBox="0 0 340 214">';
    st.forEach(function (x, i) {
      var y = 8 + i * 62;
      s += box(20, y, 170, 46, x[2], 14) + t(105, y + 20, x[0], 'b') + t(105, y + 37, x[1], 's');
      s += t(202, y + 20, x[3], 'xs l') + t(202, y + 36, x[4], 'xs l');
      if (i < 2) s += ar('M105 ' + (y + 48) + 'V' + (y + 60));
    });
    s += t(170, 206, '변성 → 결합 → 신장을 약 30회 반복', 's cr');
    return s + '</svg>';
  };
  F.life = function () {
    var st = [['알', '1일'], ['1령 유충', '1일'], ['2령 유충', '1일'], ['3령 유충', '2~3일'], ['번데기', '3~4일'], ['성충', '']];
    var s = '<svg class="fig" viewBox="0 0 340 250">', cx = 170, cy = 125, R = 92;
    st.forEach(function (x, i) {
      var a = -Math.PI / 2 + i * 2 * Math.PI / 6, px = cx + R * Math.cos(a), py = cy + R * Math.sin(a);
      s += box(px - 42, py - 15, 84, 30, i === 5 ? 'a' : i === 4 ? 'r' : i === 0 ? 'b' : 'g', 15) + t(px, py + 5, x[0], 's');
      var a2 = a + Math.PI / 6, lx = cx + (R + 28) * Math.cos(a2), ly = cy + (R + 28) * Math.sin(a2);
      if (x[1]) s += t(lx, ly + 4, x[1], 'xs cb');
    });
    s += '<circle cx="170" cy="125" r="62" fill="none" stroke="var(--line2)" stroke-dasharray="4 5"/>' + t(170, 120, '알 → 성체', 'xs') + t(170, 136, '약 10~15일', 'xs');
    return s + '</svg>';
  };
  F.poly = function () {
    var arms = ['2L', '2R', '3L', '3R', 'X', '4'], s = '<svg class="fig" viewBox="0 0 340 226">', cx = 170, cy = 100;
    arms.forEach(function (n, i) {
      var a = i * Math.PI / 3 + 0.3, L = n === '4' ? 26 : 80, x = cx + L * Math.cos(a), y = cy + L * Math.sin(a);
      s += '<path d="M' + cx + ' ' + cy + 'Q' + (cx + L * 0.6 * Math.cos(a + 0.4)).toFixed(1) + ' ' + (cy + L * 0.6 * Math.sin(a + 0.4)).toFixed(1) + ' ' + x.toFixed(1) + ' ' + y.toFixed(1) + '" fill="none" stroke="var(--' + ['red', 'amber', 'blue', 'green', 'teal', 'purple'][i] + ')" stroke-width="12" stroke-linecap="round" stroke-dasharray="6 3"/>';
      s += t((cx + (L + 16) * Math.cos(a)).toFixed(1), (cy + (L + 16) * Math.sin(a) + 4).toFixed(1), n, 'b');
    });
    s += '<circle cx="170" cy="100" r="13" class="fill-a"/>' + t(170, 220, '염색체가 동원체(가운데)에 모여 한 덩어리', 'xs');
    return s + '</svg>';
  };
  F.xcross = function () {
    return '<svg class="fig" viewBox="0 0 340 170">' +
      box(20, 10, 130, 44, 'r', 14) + t(85, 30, '붉은 눈 수컷', 'b') + t(85, 46, 'XᴿY', 's') +
      box(190, 10, 130, 44, 'b', 14) + t(255, 30, '흰 눈 암컷', 'b') + t(255, 46, 'XʳXʳ', 's') +
      ar('M85 56 L130 100') + ar('M255 56 L210 100') + t(170, 80, '×', 'b') +
      box(20, 110, 130, 50, 'b', 14) + t(85, 131, '수컷 자손 XʳY', 'b') + t(85, 149, '모두 흰 눈', 'cb') +
      box(190, 110, 130, 50, 'r', 14) + t(255, 131, '암컷 자손 XᴿXʳ', 'b') + t(255, 149, '모두 붉은 눈', 'cr') +
      '</svg>';
  };
  window.FIG = F;
})();
