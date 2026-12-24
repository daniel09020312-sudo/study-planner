# ---------------------------------------------------------------- v134: 지난 날 시간표도 끌어서 고치기, 할 일을 여러 날에 나눠 넣기 (src/v134.js)
# 지난 날 칸도 블록 끌기·길이 바꾸기(같은 날 안에서만, 다른 지난 날로는 안 됨). 새로 놓기(빈 곳 누르기·칩)는 예전처럼 막음
sub("tm=fmtHM(it.s)+'~'+fmtHM(it.e),dr=c.ro||c.lk?'':", "tm=fmtHM(it.s)+'~'+fmtHM(it.e),dr=c.lk||(c.ro&&ttLocked())?'':")
sub("(c.ro||c.lk?'':'<i class=\"tbr\"", "(c.lk||(c.ro&&ttLocked())?'':'<i class=\"tbr\"", 2)
sub("if(col&&(col.classList.contains('ro')||(DR.kind==='f'&&col.getAttribute('data-d')!==DR.d)))col=null;",
    "if(col&&((col.classList.contains('ro')&&col.getAttribute('data-d')!==DR.d)||(DR.kind==='f'&&col.getAttribute('data-d')!==DR.d)))col=null;")
# 나눠 넣기는 지난 날에도 조각을 더하고 뺌(guardDay 건너뜀)
sub("function guardDay(path,data){\n", "function guardDay(path,data){\n  if(S.spRaw)return data;\n")
# 할 일 시간 창: 지난 날도 시간 고치기, 나눠 넣기
sub("  if(mode!=='view'&&ttLocked())b+='<p class=\"hint ttlkh\">", "  if(ttLocked())b+='<p class=\"hint ttlkh\">")
sub("  if(mode!=='view'&&!ttLocked()){\n    b+='<div class=\"fld\"><h3>시간</h3>'+ttTimeRow('ttg-time'", "  if(!ttLocked()){\n    b+='<div class=\"fld\"><h3>시간</h3>'+ttTimeRow('ttg-time'")
sub("  var f='<div class=\"df\">'+(on&&mode!=='view'&&!ttLocked()?'<button class=\"btn\" data-act=\"ttg-off\">", "  if(!ttLocked())b+=spHtml(V,d,g);\n  var f='<div class=\"df\">'+(on&&!ttLocked()?'<button class=\"btn\" data-act=\"ttg-off\">")
sub("'<div class=\"ttb td'+cls+(g.done?' done':'')", "'<div class=\"ttb td'+cls+(g.done?' done':'')+(g.sp?' ttspl':'')")
sub("    case 'trim-go':trimGo();break;", "    case 'trim-go':trimGo();break;\n    case 'tt-spd':if(S.ttSp)S.ttSp.d=el.getAttribute('data-v');break;\n    case 'tt-split':ttSplit();break;\n    case 'tt-spdel':ttSpDel(el.getAttribute('data-v'));break;")
sub("function ttEnter(){", open(BASE + '/src/v134.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
sub("</style>", ".ttb.ttspl .tbt::after{content:'나눔';margin-left:4px;font-size:10px;font-weight:600;padding:0 4px;border-radius:5px;border:1px solid currentColor;opacity:.7;vertical-align:1px}\n.sppl{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:4px}.sppl li{display:flex;align-items:center;gap:8px;font-size:13px}.sppl li span{flex:1}.sppl li.on span{font-weight:700}\n</style>")
# 시간 없이 나눈 조각은 지난 날에도 날짜 아래 칩으로 보이고, 그 날 안에서 놓을 수 있음
sub("    if(!c.ro)c.un.forEach(function(x){", "    (c.ro?c.un.filter(function(x){return x.sp;}):c.un).forEach(function(x){")
sub("'\" '+(c.lk?'aria-disabled=\"true\" ':'data-act=\"tt-pick\"", "'\" '+(c.lk||(c.ro&&ttLocked())?'aria-disabled=\"true\" ':'data-act=\"tt-pick\"")
sub("if(el.classList.contains('ro')||ttLocked())break;", "if((el.classList.contains('ro')&&!(S.ttPick&&S.ttPick.d===el.getAttribute('data-d')))||ttLocked())break;")
