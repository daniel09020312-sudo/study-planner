# ---------------------------------------------------------------- v111: 전체 할 일 창에서 '할 것' 표시(progress.<나>.gap={'<날짜>|<id>'·'ib|<id>':시각}), 거르기 '할 것', 할 것은 칸 맨 위로
sub("var GA_F=[['all','전체'],['left','남은 일'],['done','끝낸 일']];", "var GA_F=[['all','전체'],['left','남은 일'],['pin','할 것'],['done','끝낸 일']];\nfunction gaPin(V){return obj(obj(V.progress[V.me]).gap);}")
sub("  var nDone=inV.filter(function(x){return x.g.done;}).length,list=G.hid?out:inV.filter(function(x){return G.f==='left'?!x.g.done:G.f==='done'?x.g.done:true;});",
    "  var pin=gaPin(V),nDone=inV.filter(function(x){return x.g.done;}).length,nPin=inV.filter(function(x){return pin[x.k]&&!x.g.done;}).length,list=G.hid?out:inV.filter(function(x){return G.f==='left'?!x.g.done:G.f==='done'?x.g.done:G.f==='pin'?pin[x.k]&&!x.g.done:true;});")
sub("'할 일 '+inV.length+'개, 끝낸 일 '+nDone+'개')", "'할 일 '+inV.length+'개, 끝낸 일 '+nDone+'개'+(nPin?', 할 것 '+nPin+'개':''))")
sub("if(!list.length)b+='<p class=\"empty ibempty\">'+(G.hid?'이 창에서 뺀 할 일이 없습니다.':'보여 줄 할 일이 없습니다.')+'</p>';",
    "if(!list.length)b+='<p class=\"empty ibempty\">'+(G.hid?'이 창에서 뺀 할 일이 없습니다.':G.f==='pin'?'\\'할 것\\'으로 표시한 할 일이 없습니다. 할 일 옆 \\'할 것\\'을 눌러 표시하세요.':'보여 줄 할 일이 없습니다.')+'</p>';")
sub("      var xs=grp[k],dn=xs.filter(function(x){return x.g.done;}).length;",
    "      var xs=grp[k].map(function(x,j){return {x:x,j:j,p:pin[x.k]&&!x.g.done?0:1};}).sort(function(a,c){return a.p-c.p||a.j-c.j;}).map(function(o){return o.x;}),dn=xs.filter(function(x){return x.g.done;}).length;")
sub("        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(x.d===t?' today':'')+'\" data-k=\"'+esc(x.k)+'\">';",
    "        var pn=!!pin[x.k]&&!g.done;\n        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(pn?' gapd':'')+(x.d===t?' today':'')+'\" data-k=\"'+esc(x.k)+'\">';")
sub("        b+='<button class=\"del\" data-act=\"'+(G.hid?'ga-show':'ga-hide')+'\" data-v=\"'+esc(x.k)+'\">'+(G.hid?'다시 넣기':'빼기')+'</button></li>';",
    "        if(!G.hid&&!g.done)b+='<button class=\"gapin\" data-act=\"ga-pin\" data-v=\"'+esc(x.k)+'\" aria-pressed=\"'+(pn?'true':'false')+'\" aria-label=\"'+esc(g.text)+(pn?' 할 것 표시 풀기':' 할 것으로 표시')+'\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M6 3.5h12v17l-6-4.2-6 4.2z\"/></svg>할 것</button>';\n        b+='<button class=\"del\" data-act=\"'+(G.hid?'ga-show':'ga-hide')+'\" data-v=\"'+esc(x.k)+'\">'+(G.hid?'다시 넣기':'빼기')+'</button></li>';")
sub("동그라미를 누르면 날짜와 상관없이 끝냄 표시가 바뀝니다.", "동그라미를 누르면 날짜와 상관없이 끝냄 표시가 바뀝니다. \\'할 것\\'으로 표시한 일은 칸 맨 위에 오고 \\'할 것\\'만 모아 볼 수 있습니다.")
sub("    case 'ga-f':", "    case 'ga-pin':{var pk=el.getAttribute('data-v');if(!pk||!need())break;editProg(function(p){p.gap=obj(p.gap);if(p.gap[pk])delete p.gap[pk];else p.gap[pk]=Date.now();});break;}\n    case 'ga-f':")
sub("</style>", """.gapin{display:inline-flex;align-items:center;gap:3px;min-height:32px;padding:0 8px;border:1px solid var(--line);border-radius:999px;background:none;color:var(--ink-3);font:inherit;font-size:11.5px;font-weight:600;cursor:pointer;white-space:nowrap;flex:none}
.gapin svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}
.gapin[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
.gapin[aria-pressed="true"] svg{fill:currentColor}
.garow.gapd{box-shadow:inset 3px 0 0 var(--accent);background:color-mix(in srgb,var(--accent) 7%,var(--surface))}
.gahead .ibview .chip{white-space:nowrap;flex:none}
.gahead .ibview{flex-wrap:wrap}
.garow{grid-template-columns:auto minmax(0,1fr) auto auto}
.garow.done{grid-template-columns:auto minmax(0,1fr) auto}
</style>""")
