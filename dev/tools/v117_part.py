# ---------------------------------------------------------------- v117: 개인용 방(cfg.solo) - 경쟁·대화 기능 숨김, 겨울방학 시간표 넣기(WINTER27) (src/v117.js)
sub("/* ---------- 공부방 ---------- */", open(BASE + '/src/v117.js', encoding='utf-8').read() + "\n/* ---------- 공부방 ---------- */")
sub("  var V=view();V0=V;\n  var gate=S.ready&&!V.me;", "  var V=view();V0=V;\n  var solo=isSolo(V);document.documentElement.classList.toggle('solo',solo);if(solo&&SOLO_HIDE.indexOf(S.tab)>=0)S.tab='cal';if(solo&&S.modal&&S.modal.type==='reward')S.modal=null;\n  var gate=S.ready&&!V.me;")
sub("  if(S.ready&&V.me&&!S.modal&&!S.check&&S.autoReward!==t&&t>=START&&t<=END&&canWrite()){", "  if(S.ready&&V.me&&!S.modal&&!S.check&&S.autoReward!==t&&t>=START&&t<=END&&canWrite()&&!isSolo(V)){")
sub("h+=x.in?'<span class=\"pill\">연속 출석", "h+=x.in?'<span class=\"pill attp\">연속 출석")
sub("'<button class=\"btn small primary\" data-act=\"open\" data-modal=\"reward\">출석하기</button>';", "'<button class=\"btn small primary attp\" data-act=\"open\" data-modal=\"reward\">출석하기</button>';")
sub("function goTab(nt){\n  if(TABS.indexOf(nt)<0)return;", "function goTab(nt){\n  if(TABS.indexOf(nt)<0)return;\n  if(isSolo()&&SOLO_HIDE.indexOf(nt)>=0)nt='cal';")
sub("</style>", """html.solo #navs [data-tab="rank"],html.solo #navs [data-tab="play"],html.solo #navs [data-tab="board"],html.solo #navs [data-tab="chat"],html.solo #moreMenu [data-tab="rank"],html.solo #moreMenu [data-tab="play"],html.solo #moreMenu [data-tab="board"]{display:none!important}
html.solo #c-tg,html.solo #c-cg,html.solo #c-people,html.solo #c-quiet,html.solo #c-flags,html.solo #c-rules,html.solo #c-badges,html.solo .cert:not(.cnow),html.solo .attp,html.solo .solox,html.solo [id^=c-rcmp-],html.solo [id^=c-rpts-],html.solo .pdh .tag,html.solo .pdh [data-act=cert],html.solo #c-past>.hint{display:none!important}
html.solo .rmore>.stack{display:contents}
.solosec .seg{margin-top:4px}
.solosec .hint b{color:var(--ink)}
</style>""")
# 시간표 종류 '자습'(self): 이름은 그대로(예: 매그나) 두고 노란 바탕·'자습' 표시로 구분
sub("var TTK={school:'학교',academy:'학원',etc:'기타'};", "var TTK={school:'학교',academy:'학원',self:'자습',etc:'기타'};")
sub("ps+'<span class=\"tbt\">'+esc(lab)+'</span><small>'+tm+'</small>'", "ps+'<span class=\"tbt\">'+esc(lab)+(b.k==='self'&&lab!=='자습'?'<em class=\"sjb\">자습</em>':'')+'</span><small>'+tm+'</small>'")
sub("[['academy','학원'],['etc','기타']].map(function(x){return '<button class=\"chip\" data-act=\"tt-xk\"", "[['academy','학원'],['self','자습'],['etc','기타']].map(function(x){return '<button class=\"chip\" data-act=\"tt-xk\"")
sub("case 'tt-xk':S.ttXK=el.getAttribute('data-v')==='academy'?'academy':'etc';break;", "case 'tt-xk':S.ttXK=(function(v){return v==='academy'||v==='self'?v:'etc';})(el.getAttribute('data-v'));break;")
sub("['school','academy','etc'].map(function(k){return '<button class=\"chip\" data-act=\"tt-ed-set\"", "['school','academy','self','etc'].map(function(k){return '<button class=\"chip\" data-act=\"tt-ed-set\"")
sub("</style>", """.ttb.fx.k-self{background:color-mix(in srgb,#E8B500 18%,var(--surface));border-left:3px solid color-mix(in srgb,#E0A800 70%,var(--surface));padding-left:7px}
.ttb.fx.k-self .sjb{margin-left:4px}
.ttrow.k-self i,.ttsum.fx.k-self i{background:#E0B21E}
.ttsum.fx.k-self{background:color-mix(in srgb,#E8B500 14%,var(--surface))}
</style>""")
# 개인용: 팀 문구 고치기, 다른 사람 과목·공지 숨기기
sub("<h1>공부방</h1><p>타이머를 켜면 모두에게 공부 중으로 보입니다.</p>", "<h1>공부방</h1><p>'+(isSolo(V)?'과목을 고르고 타이머를 켜서 공부 시간을 잽니다.':'타이머를 켜면 모두에게 공부 중으로 보입니다.')+'</p>")
sub("off=V.subs.filter(function(s){return skip[s.id];}),h='';", "off=V.subs.filter(function(s){return skip[s.id]&&!(isSolo(V)&&s.by&&s.by!==V.me);}),h='';")
sub("<h2>뺀 과목, 다른 사람 과목<small>", "<h2>'+(isSolo(V)?'뺀 과목':'뺀 과목, 다른 사람 과목')+'<small>")
sub("function noticeOf(V){var n=obj(V.cfg.notice);", "function noticeOf(V){if(isSolo(V))return null;var n=obj(V.cfg.notice);")
# 개인용: 오늘 카드는 '오늘 공부'(점수·순위 없이), 리포트는 점수·인증·참여 인원 비교 없이
sub("""<div class="ct"><h2>오늘 점수</h2><button class="btn small" data-act="open" data-modal="score">자세히</button></div>';
  h+='<div class="daysum">""", """<div class="ct"><h2>'+(isSolo(V)?'오늘 공부':'오늘 점수')+'</h2>'+(isSolo(V)?'':'<button class="btn small" data-act="open" data-modal="score">자세히</button>')+'</div>';
  h+='<div class="daysum solox">""")
sub("""+studyGoalBar(V,sumMins(dayOf(V,V.me,t).mins)+sumMins(dayOf(V,V.me,t).manual))+'<div class="cert">';""", """+studyGoalBar(V,sumMins(dayOf(V,V.me,t).mins)+sumMins(dayOf(V,V.me,t).manual))+'<div class="cert cnow">';""")
sub("""<p class="hint" style="margin-top:8px">직접 입력은 하루 1시간까지 점수에 들어갑니다.</p>""", """<p class="hint solox" style="margin-top:8px">직접 입력은 하루 1시간까지 점수에 들어갑니다.</p>""")
sub("""h+='<div class="tile" style="--k:2"><small>점수</small><b>'+me.pts+'점</b><span>'+order.length+'명 중 '+pos+'위</span></div>';
  h+='<div class="tile" style="--k:3"><small>출석</small><b>'+me.att+'일</b><span>인증 '+me.cert+'일</span></div></div>';""",
"""if(isSolo(V)){var spast=Wk.days.filter(function(d){return d<=t;}).length||1,sdays=me.daily.filter(function(m){return m>0;}).length;h+='<div class="tile" style="--k:2"><small>하루 평균</small><b>'+fmtMins(Math.round(me.mins/spast))+'</b><span>지난 '+spast+'일 기준</span></div><div class="tile" style="--k:3"><small>공부한 날</small><b>'+sdays+'일</b><span>'+spast+'일 중</span></div></div>';}
  else{h+='<div class="tile" style="--k:2"><small>점수</small><b>'+me.pts+'점</b><span>'+order.length+'명 중 '+pos+'위</span></div>';
  h+='<div class="tile" style="--k:3"><small>출석</small><b>'+me.att+'일</b><span>인증 '+me.cert+'일</span></div></div>';}""")
sub("""<span><i style="background:var(--ink-3);opacity:.45"></i>참여 인원 평균</span>""", """<span class="solox"><i style="background:var(--ink-3);opacity:.45"></i>참여 인원 평균</span>""")
sub("""me.daily,avg)+'</section>';""", """me.daily,isSolo(V)?avg.map(function(){return 0;}):avg)+'</section>';""")
sub("""<th>할 일</th><th>점수</th><th>인증</th></tr></thead><tbody>';""", """<th>할 일</th><th class="solox">점수</th><th class="solox">인증</th></tr></thead><tbody>';""")
sub("""+'</td><td>'+(me.dpts[i]||'-')+'</td><td>'+(me.dcert[i]?'완료':'-')+'</td></tr>';""", """+'</td><td class="solox">'+(me.dpts[i]||'-')+'</td><td class="solox">'+(me.dcert[i]?'완료':'-')+'</td></tr>';""")
sub("""<td>'+me.done+'/'+me.n+'</td><td>'+me.pts+'</td><td>'+me.cert+'일</td></tr></tbody>""", """<td>'+me.done+'/'+me.n+'</td><td class="solox">'+me.pts+'</td><td class="solox">'+me.cert+'일</td></tr></tbody>""")
sub("""['연속 출석',streak+'일'],['인증한 날',me.cert+'일']].forEach(""", """].concat(isSolo(V)?[['할 일 달성',me.n?Math.round(me.done/me.n*100)+'%':'-'],['지난주보다',(me.mins-pm.mins>=0?'+':'-')+fmtMins(Math.abs(me.mins-pm.mins))]]:[['연속 출석',streak+'일'],['인증한 날',me.cert+'일']]).forEach(""")
# 개인용: 공부방 오른쪽에 오늘 할 일(사람 카드 자리), 리포트는 카드를 두 열로 고르게 채움(비어 보이는 곳 없앰)
sub("+'</div><div class=\"stack\">'+songsCard(V,1)+peopleCard(V,t,2)", "+'</div><div class=\"stack\">'+songsCard(V,1)+(isSolo(V)?goalsCard(V,t,2):'')+peopleCard(V,t,2)")
sub("</style>", """@media (min-width:900px){html.solo #view-report>.cols{display:block;column-count:2;column-gap:16px}
html.solo #view-report>.cols>.stack{display:contents}
html.solo #view-report>.cols .card{break-inside:avoid;display:block;margin:0 0 16px;width:100%}
html.solo #view-report>.cols.rmore{margin-top:0}}
</style>""")
sub("+moreBtn('rcmp',order.length)+'</section></div></div>'+reportMore(V,from,Wk,Pv)+'</div>';", "+moreBtn('rcmp',order.length)+'</section></div>'+(isSolo(V)?reportMore(V,from,Wk,Pv)+'</div>':'</div>'+reportMore(V,from,Wk,Pv))+'</div>';")
sub("html.solo #view-report>.cols>.stack{display:contents}", "html.solo #view-report>.cols>.stack,html.solo #view-report>.cols>.rmore,html.solo #view-report>.cols>.rmore>.stack{display:contents}")
# 개인용: 왼쪽 줄 선택 표시(--i)는 보이는 탭 순서로(숨긴 순위 탭 때문에 리포트 표시가 설정 단추 위로 내려가던 것)
sub("  navs.style.setProperty('--i',TABS.indexOf(S.tab));", "  navs.style.setProperty('--i',(solo?TABS.filter(function(x){return SOLO_HIDE.indexOf(x)<0;}):TABS).indexOf(S.tab));")
