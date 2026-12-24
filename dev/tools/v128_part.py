# ---------------------------------------------------------------- v128: 공부 시간 직접 지우기 (src/v128.js)
# 구간 목록에 열쇠와 지우기 단추
sub("return Object.keys(t).map(function(k){return t[k];}).filter(function(x){return x&&x.s&&+x.b>+x.a;})",
    "return Object.keys(t).map(function(k){var x=t[k];return x&&typeof x==='object'?Object.assign({},x,{k:k}):x;}).filter(function(x){return x&&x.s&&+x.b>+x.a;})")
sub("+'</b><em>'+fmtMins(Math.round((+b.t.b-+b.t.a)/60000))+'</em></li>';",
    "+'</b><em>'+fmtMins(Math.round((+b.t.b-+b.t.a)/60000))+'</em>'+(r.d<=today()?'<button class=\"btn ghost tldel'+(S.tlDelK===r.d+'|'+b.t.k?' on':'')+'\" data-act=\"tl-del\" data-v=\"'+r.d+'|'+esc(b.t.k)+'\">'+(S.tlDelK===r.d+'|'+b.t.k?'정말 지우기':'지우기')+'</button>':'')+'</li>';")
sub("    var dd=pd(r.d),lab=(dd.getMonth()+1)+'/'+dd.getDate()+' '+DOW[dd.getDay()];\n    h+='<div class=\"tlr\"><div class=\"tlh\"><b>'+lab+'</b>'+(r.d===today()?' <small>오늘</small>':'')+'</div>';",
    "    var dd=pd(r.d),lab=(dd.getMonth()+1)+'/'+dd.getDate()+' '+DOW[dd.getDay()],tot0=dayOf(V,V.me,r.d),has0=Object.keys(tot0.mins).some(function(s){return +tot0.mins[s]>0;});\n    h+='<div class=\"tlr\"><div class=\"tlh\"><b>'+lab+'</b>'+(r.d===today()?' <small>오늘</small>':'')+(has0&&r.d<=today()?'<button class=\"btn ghost tltrim\" data-act=\"tl-trim\" data-v=\"'+r.d+'\">시간 빼기</button>':'')+'</div>';")
# 공부 시간 빼기 창: 리포트에서 연 날은 그 날로 고정, 마감 지난 날도
sub("  if(!T.stop){\n    b+='<div class=\"fld\"><h3>날짜</h3><div class=\"chips\">'",
    "  if(T.any)b+='<div class=\"fld\"><h3>날짜</h3><p><b>'+trimDL(T.date)+'</b></p></div>';\n  else if(!T.stop){\n    b+='<div class=\"fld\"><h3>날짜</h3><div class=\"chips\">'")
sub("if(date!==today()&&dayLocked(V,date)){flash('이 날은 마감이 지나 고칠 수 없습니다.');return;}",
    "if(!T.any&&date!==today()&&dayLocked(V,date)){flash('이 날은 마감이 지나 고칠 수 없습니다.');return;}if(date>today())return;var uT=snap(['days/'+V.me+'_'+date]);")
sub("flash(trimDL(date)+' '+subLabel(V,sid)+'에서 '+fmtMins(n)+'을 뺐습니다.');", "flash(trimDL(date)+' '+subLabel(V,sid)+'에서 '+fmtMins(n)+'을 뺐습니다.',uT);")
sub("(T.stop?'타이머를 끝내고 빼는 만큼을 뺍니다.':'오늘과 어제 기록만 고칠 수 있습니다.')", "(T.stop?'타이머를 끝내고 빼는 만큼을 뺍니다.':T.any?'늦은 시각에 공부한 시간부터 뺍니다.':'오늘과 어제 기록만 고칠 수 있습니다. 다른 날은 리포트의 \\'날마다 공부한 시각\\'에서 뺄 수 있습니다.')")
sub("    case 'trim-go':trimGo();break;",
    "    case 'trim-go':trimGo();break;\n    case 'tl-del':{var tdv=el.getAttribute('data-v');if(S.tlDelK===tdv){var tdi=tdv.indexOf('|');tlDel(tdv.slice(0,tdi),tdv.slice(tdi+1));}else S.tlDelK=tdv;break;}\n    case 'tl-trim':{var ttd=el.getAttribute('data-v');if(ttd>today())break;S.trim={stop:false,date:ttd,sid:'',n:30,any:1};S.draft.trimN='';S.modal={type:'trim'};S.closing=false;break;}")
sub("function ttEnter(){", open(BASE + '/src/v128.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
sub("</style>", ".tlh{display:flex;align-items:center;gap:6px}.tlh .tltrim{margin-left:auto;min-height:30px;padding:4px 10px;font-size:12px}\n.tll li .tldel{min-height:28px;padding:3px 9px;font-size:12px;flex:none}.tll li .tldel.on{color:var(--bad,#d33);border-color:currentColor}\n</style>")
sub("h+='<p class=\"tle\">'+(r.man?'직접 넣은 시간 '+fmtMins(r.man)+'만 있습니다.':'기록 없음')+'</p></div>';return;",
    "var tm0=Object.keys(tot0.mins).reduce(function(a,s){return a+(+tot0.mins[s]||0);},0);h+='<p class=\"tle\">'+(tm0?'시각 없이 기록된 시간 '+fmtMins(tm0)+(r.man?' (직접 넣은 시간 '+fmtMins(r.man)+' 포함)':''):r.man?'직접 넣은 시간 '+fmtMins(r.man)+'만 있습니다.':'기록 없음')+'</p></div>';return;")
# 뺀 시간을 다른 날로 옮기기(시작 시각을 적으면 시각 기록도)
sub("S.trim={stop:stop,date:today(),sid:stop?L.sid:'',n:30};S.draft.trimN='';", "S.trim={stop:stop,date:today(),sid:stop?L.sid:'',n:30};S.draft.trimN='';S.draft.trimAt='';")
sub("S.trim={stop:false,date:ttd,sid:'',n:30,any:1};S.draft.trimN='';", "S.trim={stop:false,date:ttd,sid:'',n:30,any:1};S.draft.trimN='';S.draft.trimAt='';")
sub("else if(tk==='n'){S.trim.n=+tv||30;S.draft.trimN='';}", "else if(tk==='to')S.trim.to=tv;else if(tk==='n'){S.trim.n=+tv||30;S.draft.trimN='';}")
sub("  if(sel.row)b+='<p class=\"hint\">'+(sel.ok?", "  if(!T.stop)b+=trimToHtml(T);\n  if(sel.row)b+='<p class=\"hint\">'+(sel.ok?")
sub("var uT=snap(['days/'+V.me+'_'+date]);", "var toD=!stop&&T.to&&T.to!==date&&T.to<=today()?T.to:'',uT=snap(['days/'+V.me+'_'+date].concat(toD?['days/'+V.me+'_'+toD]:[]));")
sub("editDay(date,function(d){var m=Math.max(0,(+d.mins[sid]||0)-n);if(m)d.mins[sid]=m;else delete d.mins[sid];hhSub(d,sid,n);});",
    "editDay(date,function(d){var m=Math.max(0,(+d.mins[sid]||0)-n);if(m)d.mins[sid]=m;else delete d.mins[sid];hhSub(d,sid,n);});\n  if(toD){trimMove(toD,sid,n);if(S.modal&&S.modal.type==='trim')closeModal();flash(trimDL(date)+' '+subLabel(V,sid)+' '+fmtMins(n)+'을 '+trimDL(toD)+'로 옮겼습니다.',uT);return;}")
sub("function trimGo(){", """function trimToHtml(T){
  var b='<div class="fld"><h3>뺀 시간은</h3><div class="chips">'+chipBtn('trim-set','to','','지우기',!T.to);
  for(var i=7;i>=0;i--){var d=addDays(today(),-i);if(d!==T.date)b+=chipBtn('trim-set','to',d,'옮기기: '+trimDL(d),T.to===d);}
  b+='</div>';
  if(T.to)b+='<label class="hint" style="display:block;margin-top:8px">시작 시각 (적으면 그 날 공부한 시각에도 들어갑니다)</label><input type="time" data-draft="trimAt" data-live="1" value="'+esc(S.draft.trimAt||'')+'" style="margin-top:4px">';
  return b+'</div>';
}
function trimMove(to,sid,n){
  var at=/^(\\d{1,2}):(\\d{2})$/.exec(S.draft.trimAt||''),st=0;
  if(at){var x=pd(to);x.setHours(+at[1],+at[2],0,0);if(+at[1]<DAY_H)x.setDate(x.getDate()+1);st=x.getTime();}
  editDay(to,function(d){d.mins[sid]=Math.min(1200,(+d.mins[sid]||0)+n);if(st){hhAddAt(d,sid,n,st+n*60000);tlAdd(d,sid,st,st+n*60000);}});
}
function trimGo(){""")
sub("</style>", ".tlt i{white-space:nowrap}.tlt i:last-child:not(:first-child){transform:translateX(-100%)}\n</style>")
