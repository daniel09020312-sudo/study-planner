# ---------------------------------------------------------------- v111: 전체 할 일 창에서 '할 것' 표시. progress.<나>.gap={'<날짜>|<id>'·'ib|<id>': 묶음 번호 1~6}(예전 값은 시각이라 1번으로 읽음).
# 위 줄에서 묶음(할 것 1~6, 색 GA_PC)을 고르고 줄의 '할 것'을 누르면 그 묶음, 같은 묶음이면 풀기. 과목 칸에서는 자리 그대로(색 띠만), '할 것' 거르기에서는 묶음별 칸.
sub("var GA_F=[['all','전체'],['left','남은 일'],['done','끝낸 일']];", """var GA_F=[['all','전체'],['left','남은 일'],['pin','할 것'],['done','끝낸 일']];
var GA_PN=6,GA_PC=['','#E5484D','#0090FF','#30A46C','#8E4EC6','#F76B15','#D6409F'];
function gaPin(V){return obj(obj(V.progress[V.me]).gap);}
function gaPg(v){v=+v||0;return v>=1&&v<=GA_PN?v:v?1:0;}
function gaPgBar(V,pin,inV){
  var G=S.ga,cur=gaPg(G.pg)||1,n={};inV.forEach(function(x){var g=gaPg(pin[x.k]);if(g&&!x.g.done)n[g]=(n[g]||0)+1;});
  var h='<div class="gapgs" role="group" aria-label="할 것 묶음 고르기"><span>표시할 묶음</span>';
  for(var i=1;i<=GA_PN;i++)h+='<button class="gapg" data-act="ga-pg" data-v="'+i+'" style="--pc:'+GA_PC[i]+'" aria-pressed="'+(cur===i?'true':'false')+'">할 것 '+i+(n[i]?' <b>'+n[i]+'</b>':'')+'</button>';
  return h+'</div>';
}
var GA_PCX=1;""")
sub("  var nDone=inV.filter(function(x){return x.g.done;}).length,list=G.hid?out:inV.filter(function(x){return G.f==='left'?!x.g.done:G.f==='done'?x.g.done:true;});",
    "  var pin=gaPin(V),nDone=inV.filter(function(x){return x.g.done;}).length,nPin=inV.filter(function(x){return gaPg(pin[x.k])&&!x.g.done;}).length,list=G.hid?out:inV.filter(function(x){return G.f==='left'?!x.g.done:G.f==='done'?x.g.done:G.f==='pin'?gaPg(pin[x.k])&&!x.g.done:true;});")
sub("'할 일 '+inV.length+'개, 끝낸 일 '+nDone+'개')", "'할 일 '+inV.length+'개, 끝낸 일 '+nDone+'개'+(nPin?', 할 것 '+nPin+'개':''))")
# 묶음 고르기 줄(뺀 할 일 보기가 아닐 때)
sub("  if(!list.length)b+='<p class=\"empty ibempty\">'+(G.hid?'이 창에서 뺀 할 일이 없습니다.':'보여 줄 할 일이 없습니다.')+'</p>';",
    "  if(!G.hid&&G.f!=='done')b+=gaPgBar(V,pin,inV);\n  if(!list.length)b+='<p class=\"empty ibempty\">'+(G.hid?'이 창에서 뺀 할 일이 없습니다.':G.f==='pin'?'\\'할 것\\'으로 표시한 할 일이 없습니다. 위에서 묶음을 고르고 할 일 옆 \\'할 것\\'을 눌러 표시하세요.':'보여 줄 할 일이 없습니다.')+'</p>';")
# '할 것' 거르기에서는 묶음별 칸
sub("    list.forEach(function(x){var k=V.subById[x.g.sid]&&!isEtcGoal(x.g)?x.g.sid:'';",
    "    list.forEach(function(x){var k=G.f==='pin'?'@'+gaPg(pin[x.k]):V.subById[x.g.sid]&&!isEtcGoal(x.g)?x.g.sid:'';")
sub("    keys.sort(function(a,c){return ibSubRank(V,a)-ibSubRank(V,c);});",
    "    keys.sort(function(a,c){return G.f==='pin'?(+a.slice(1))-(+c.slice(1)):ibSubRank(V,a)-ibSubRank(V,c);});")
sub("      var xs=grp[k],dn=xs.filter(function(x){return x.g.done;}).length;",
    "      var pk=k.charAt(0)==='@'?+k.slice(1):0;\n      /* 할 것으로 표시해도 자리는 그대로 */\n      var xs=grp[k],dn=xs.filter(function(x){return x.g.done;}).length;")
sub("      b+='<section class=\"ibcol gacol\"'+(k?' style=\"--sc:'+subCol(V,k)+'\"':'')+'><ul class=\"iblist\"><li class=\"ibgrp\"><i aria-hidden=\"true\"></i><b>'+esc(k?V.subName[k]:'과목 없음·기타')+'</b>",
    "      b+='<section class=\"ibcol gacol'+(pk?' gapcol':'')+'\"'+(pk?' style=\"--sc:'+GA_PC[pk]+'\"':k?' style=\"--sc:'+subCol(V,k)+'\"':'')+'><ul class=\"iblist\"><li class=\"ibgrp\"><i aria-hidden=\"true\"></i><b>'+esc(pk?'할 것 '+pk:k?V.subName[k]:'과목 없음·기타')+'</b>")
sub("'+(k&&!G.hid?'<button class=\"linkbtn ibgadd\" data-act=\"ga-addsub\"", "'+(k&&!pk&&!G.hid?'<button class=\"linkbtn ibgadd\" data-act=\"ga-addsub\"")
sub("        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(x.d===t?' today':'')+'\" data-k=\"'+esc(x.k)+'\">';",
    "        var pn=g.done?0:gaPg(pin[x.k]);\n        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(pn?' gapd':'')+(x.d===t?' today':'')+'\" data-k=\"'+esc(x.k)+'\"'+(pn?' style=\"--pc:'+GA_PC[pn]+'\"':'')+'>';")
sub("'+(x.ib?'날짜 없음 (할 일 모음)':x.d===t?'오늘':gaDateLab(x.d))+'</small>",
    "'+(pk&&V.subName[g.sid]?esc(V.subName[g.sid])+' · ':'')+(x.ib?'날짜 없음 (할 일 모음)':x.d===t?'오늘':gaDateLab(x.d))+'</small>")
sub("        b+='<button class=\"del\" data-act=\"'+(G.hid?'ga-show':'ga-hide')+'\" data-v=\"'+esc(x.k)+'\">'+(G.hid?'다시 넣기':'빼기')+'</button></li>';",
    "        if(!G.hid&&!g.done)b+='<button class=\"gapin\" data-act=\"ga-pin\" data-v=\"'+esc(x.k)+'\" aria-pressed=\"'+(pn?'true':'false')+'\" aria-label=\"'+esc(g.text)+(pn?' 할 것 '+pn+', 누르면 바꾸거나 풀기':' 할 것으로 표시')+'\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M6 3.5h12v17l-6-4.2-6 4.2z\"/></svg>'+(pn?'할 것 '+pn:'할 것')+'</button>';\n        b+='<button class=\"del\" data-act=\"'+(G.hid?'ga-show':'ga-hide')+'\" data-v=\"'+esc(x.k)+'\">'+(G.hid?'다시 넣기':'빼기')+'</button></li>';")
sub("동그라미를 누르면 날짜와 상관없이 끝냄 표시가 바뀝니다.", "동그라미를 누르면 날짜와 상관없이 끝냄 표시가 바뀝니다. 위에서 묶음(할 것 1, 2…)을 고르고 \\'할 것\\'을 누르면 그 색 묶음으로 표시되고(자리는 그대로), 같은 묶음에서 다시 누르면 풀립니다.")
sub("    case 'ga-f':", """    case 'ga-pg':if(S.ga)S.ga.pg=+el.getAttribute('data-v')||1;break;
    case 'ga-pin':{var pk=el.getAttribute('data-v');if(!pk||!need())break;var pcur=gaPg(S.ga&&S.ga.pg)||1;editProg(function(p){p.gap=obj(p.gap);if(gaPg(p.gap[pk])===pcur)delete p.gap[pk];else p.gap[pk]=pcur;});break;}
    case 'ga-f':""")
sub("</style>", """.gapin{display:inline-flex;align-items:center;gap:3px;min-height:32px;padding:0 8px;border:1px solid var(--line);border-radius:999px;background:none;color:var(--ink-3);font:inherit;font-size:11.5px;font-weight:600;cursor:pointer;white-space:nowrap;flex:none}
.gapin svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}
.gapin[aria-pressed="true"]{background:var(--pc,var(--accent));border-color:var(--pc,var(--accent));color:#fff}
.gapin[aria-pressed="true"] svg{fill:currentColor}
.garow.gapd{box-shadow:inset 4px 0 0 var(--pc,var(--accent));background:color-mix(in srgb,var(--pc,var(--accent)) 9%,var(--surface))}
.gapcol{background:color-mix(in srgb,var(--sc) 8%,var(--fill))}
.gahead .ibview .chip{white-space:nowrap;flex:none}
.gahead .ibview{flex-wrap:wrap}
.garow{grid-template-columns:auto minmax(0,1fr) auto auto}
.garow.done{grid-template-columns:auto minmax(0,1fr) auto}
.gapgs{display:flex;gap:6px;align-items:center;overflow-x:auto;scrollbar-width:none;padding:2px 0 8px}
.gapgs::-webkit-scrollbar{display:none}
.gapgs>span{font-size:12px;color:var(--ink-3);white-space:nowrap;flex:none}
.gapg{flex:none;display:inline-flex;align-items:center;gap:4px;min-height:34px;padding:0 11px;border-radius:999px;border:1.5px solid var(--pc);background:none;color:var(--pc);font:inherit;font-size:12.5px;font-weight:700;cursor:pointer;white-space:nowrap}
.gapg b{font-size:11px;padding:0 5px;border-radius:999px;background:color-mix(in srgb,var(--pc) 16%,transparent)}
.gapg[aria-pressed="true"]{background:var(--pc);color:#fff}
.gapg[aria-pressed="true"] b{background:rgba(255,255,255,.25)}
</style>""")
