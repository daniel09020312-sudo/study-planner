/* ---------- v134: 하나의 할 일을 여러 날·여러 시간에 나눠 넣기. 할 일 시간 창(ttg)의 '나눠 넣기':
   날짜(지난 7일~앞으로 2주) + 시작·끝 -> 그 날에 같은 할 일 조각(새 id, sp=묶음 id(처음 할 일의 id), ts/te)을 더함. 조각은 따로 끝냄.
   창에 나눠 둔 곳 목록과 빼기(tt-spdel) ---------- */
function spParts(V,sp){
  var out=[],pre=V.me+'_';
  Object.keys(V.days||{}).forEach(function(k){if(k.indexOf(pre)!==0)return;var d=k.slice(pre.length);arr(obj(V.days[k]).goals).forEach(function(g){if(g&&(g.sp===sp||g.id===sp)&&!g.mv)out.push({d:d,g:g});});});
  return out.sort(function(a,b){return a.d<b.d?-1:a.d>b.d?1:(+a.g.ts||0)-(+b.g.ts||0);});
}
function spHtml(V,d,g){
  if(g.mv)return '';
  var T=S.ttSp=S.ttSp&&S.ttSp.id===g.id?S.ttSp:{id:g.id,d:addDays(d<today()?today():d,1)<=addDays(today(),13)?addDays(d<today()?today():d,1):today()};
  var b='<div class="fld"><h3>여러 날에 나눠 넣기<small>같은 할 일을 다른 날·시간에도 놓습니다. 지난 날에도 넣을 수 있고, 나눈 칸은 따로 끝냄 표시합니다.</small></h3><div class="chips">';
  for(var i=-7;i<14;i++){var x=addDays(today(),i);b+=chipBtn('tt-spd','d',x,(i===0?'오늘 ':'')+trimDL(x),T.d===x);}
  b+='</div><p class="hint" style="margin:10px 0 0">시간은 비워 두고 바로 넣어도 됩니다.</p><div class="ttime" style="margin-top:8px"><input type="time" step="600" data-draft="ttSpA" data-live="1" value="'+esc(S.draft.ttSpA||'')+'" aria-label="시작"><span>~</span><input type="time" step="600" data-draft="ttSpB" data-live="1" value="'+esc(S.draft.ttSpB||'')+'" aria-label="끝"></div>';
  b+='<div class="row" style="margin-top:8px"><button class="btn" data-act="tt-split">이 날에 나눠 넣기</button></div>';
  var sp=g.sp||g.id,ps=spParts(V,sp);
  if(ps.length>1){
    b+='<ul class="sppl">';
    ps.forEach(function(p){var me=p.d===d&&p.g.id===g.id,can=p.g.id!==sp&&!p.g.done;b+='<li'+(me?' class="on"':'')+'><span>'+trimDL(p.d)+' '+(placed(p.g)?fmtHM(+p.g.ts)+'~'+fmtHM(+p.g.te):'시간 안 정함')+(p.g.done?' · 끝냄':'')+(me?' · 지금 보는 칸':'')+'</span>'+(can?'<button class="btn ghost small" data-act="tt-spdel" data-v="'+p.d+'|'+esc(p.g.id)+'">빼기</button>':'')+'</li>';});
    b+='</ul>';
  }
  return b+'</div>';
}
function ttSplit(){
  var V=view();if(!V.me||!need())return;var g=ttSelGoal(),d0=S.ttSel&&S.ttSel.d,T=S.ttSp;if(!g||!T)return;
  var d=T.d,a=parseHM(S.draft.ttSpA),e=parseHM(S.draft.ttSpB);
  if(!d||d<addDays(today(),-7)){flash('날짜를 골라 주세요.');return;}
  var no=a==null&&e==null;
  if(!no&&(a==null||e==null||e<=a)){flash('시작과 끝을 모두 적거나 모두 비워 주세요. 끝이 시작보다 늦어야 합니다.');return;}
  if(dayOf(V,V.me,d).goals.length>=GMAX){flash(shortDate(d)+'에는 할 일이 가득 찼습니다.');return;}
  var sp=g.sp||g.id,c=clone(g),paths=['days/'+V.me+'_'+d];if(d0!==d)paths.push('days/'+V.me+'_'+d0);
  var sn=snap(paths);
  delete c.mv;delete c.done;delete c.doneAt;c.id=rid('g');c.sp=sp;if(no){delete c.ts;delete c.te;}else{c.ts=a;c.te=Math.min(e,29*60);}
  if(!g.sp)editDay(d0,function(x){x.goals.forEach(function(q){if(q.id===g.id)q.sp=sp;});});
  S.spRaw=true;try{editDay(d,function(x){x.goals.push(c);});}finally{S.spRaw=false;}
  S.draft.ttSpA='';S.draft.ttSpB='';
  flash(no?trimDL(d)+'에 나눠 넣었습니다. 시간표 날짜 아래 칩을 끌어 시간을 정할 수 있습니다.':trimDL(d)+' '+fmtHM(a)+'~'+fmtHM(c.te)+'에 나눠 넣었습니다.',sn);
}
function ttSpDel(v){
  var V=view();if(!V.me||!need())return;var i=v.indexOf('|'),d=v.slice(0,i),id=v.slice(i+1);
  var sn=snap(['days/'+V.me+'_'+d]);
  S.spRaw=true;try{editDay(d,function(x){x.goals=x.goals.filter(function(q){return q.id!==id||q.done;});});}finally{S.spRaw=false;}
  flash(trimDL(d)+'에 나눠 둔 칸을 뺐습니다.',sn);
}
