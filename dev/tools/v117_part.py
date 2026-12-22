# ---------------------------------------------------------------- v117: 개인용 방(cfg.solo) - 경쟁·대화 기능 숨김, 겨울방학 시간표 넣기(WINTER27) (src/v117.js)
sub("/* ---------- 공부방 ---------- */", open(BASE + '/src/v117.js', encoding='utf-8').read() + "\n/* ---------- 공부방 ---------- */")
sub("  var V=view();V0=V;\n  var gate=S.ready&&!V.me;", "  var V=view();V0=V;\n  var solo=isSolo(V);document.documentElement.classList.toggle('solo',solo);if(solo&&SOLO_HIDE.indexOf(S.tab)>=0)S.tab='cal';if(solo&&S.modal&&(S.modal.type==='reward'||S.modal.type==='shop'))S.modal=null;\n  var gate=S.ready&&!V.me;")
sub("  if(S.ready&&V.me&&!S.modal&&!S.check&&S.autoReward!==t&&t>=START&&t<=END&&canWrite()){", "  if(S.ready&&V.me&&!S.modal&&!S.check&&S.autoReward!==t&&t>=START&&t<=END&&canWrite()&&!isSolo(V)){")
sub("h+=x.in?'<span class=\"pill\">연속 출석", "h+=x.in?'<span class=\"pill attp\">연속 출석")
sub("'<button class=\"btn small primary\" data-act=\"open\" data-modal=\"reward\">출석하기</button>';", "'<button class=\"btn small primary attp\" data-act=\"open\" data-modal=\"reward\">출석하기</button>';")
sub("function goTab(nt){\n  if(TABS.indexOf(nt)<0)return;", "function goTab(nt){\n  if(TABS.indexOf(nt)<0)return;\n  if(isSolo()&&SOLO_HIDE.indexOf(nt)>=0)nt='cal';")
sub("</style>", """html.solo #navs [data-tab="rank"],html.solo #navs [data-tab="play"],html.solo #navs [data-tab="board"],html.solo #navs [data-tab="chat"],html.solo #moreMenu [data-tab="rank"],html.solo #moreMenu [data-tab="play"],html.solo #moreMenu [data-tab="board"],html.solo #shopBtn{display:none!important}
html.solo #c-songs,html.solo #c-tg,html.solo #c-cg,html.solo #c-people,html.solo #c-quiet,html.solo #c-flags,html.solo #c-rules,html.solo #c-badges,html.solo .cert,html.solo .attp{display:none!important}
.solosec .seg{margin-top:4px}
.solosec .hint b{color:var(--ink)}
</style>""")
