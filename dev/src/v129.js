/* ---------- v129: 시간대에 직접 넣기. 리포트 '날마다 공부한 시각'에서 날마다 '+ 넣기'(창 tladd: 과목·시작·끝).
   직접 넣은 시간은 d.manual에 더하고(점수는 예전 직접 입력과 같은 규칙) d.tl에 {s,a,b,m:1}로 시각을 남김 ---------- */
function tlSub(d,sid,n){
  if(!d.tl||!(n>0))return;var t=obj(d.tl),ms=n*60000;
  Object.keys(t).filter(function(k){return t[k]&&t[k].s===sid&&!t[k].m;}).sort(function(x,y){return +t[y].b-+t[x].b;}).forEach(function(k){
    if(ms<=0)return;var x=t[k],len=+x.b-+x.a;
    if(len<=ms+30000){delete t[k];ms-=len;}else{x.b=+x.b-ms;ms=0;}
  });
  if(Object.keys(t).length)d.tl=t;else delete d.tl;
}
function tlDel(date,k){
  var V=view();if(!V.me||!need()||date>today())return;
  var g=obj(dayOf(V,V.me,date).tl)[k];if(!g)return;
  var sid=g.s,n=Math.max(1,Math.round((+g.b-+g.a)/60000)),u=snap(['days/'+V.me+'_'+date]);
  editDay(date,function(d){
    if(g.m){d.manual=obj(d.manual);var mm=Math.max(0,(+d.manual[sid]||0)-n);if(mm)d.manual[sid]=mm;else delete d.manual[sid];}
    else{var m=Math.max(0,(+d.mins[sid]||0)-n);if(m)d.mins[sid]=m;else delete d.mins[sid];tlHhSub(d,+g.a,+g.b,sid,n);}
    var t=obj(d.tl);delete t[k];if(Object.keys(t).length)d.tl=t;else delete d.tl;
  });
  S.tlDelK=null;flash(trimDL(date)+' '+subLabel(V,sid)+' '+tlHM(g.a)+'~'+tlHM(g.b)+'을 지웠습니다.',u);
}
function tlAt(date,v){var m=/^(\d{1,2}):(\d{2})$/.exec(v||'');if(!m)return 0;var x=pd(date);x.setHours(+m[1],+m[2],0,0);if(+m[1]<DAY_H)x.setDate(x.getDate()+1);return x.getTime();}
function tlaCheck(V){
  var T=S.tla;if(!T)return {err:''};
  var a=tlAt(T.date,S.draft.tlaA),b=tlAt(T.date,S.draft.tlaB);
  if(!T.sid)return {err:'과목을 골라 주세요.'};
  if(!a||!b)return {err:'시작과 끝 시각을 적어 주세요.'};
  if(b<=a)return {err:'끝 시각이 시작보다 늦어야 합니다. (하루는 새벽 5시까지입니다.)'};
  if(b-a>600*60000)return {err:'한 번에 10시간까지 넣을 수 있습니다.'};
  if(b>Date.now()+60000)return {err:'아직 오지 않은 시각은 넣을 수 없습니다.'};
  var hit=tlList(V,V.me,T.date).filter(function(g){return +g.a<b&&+g.b>a;})[0];
  if(hit)return {err:'이미 기록된 '+subLabel(V,hit.s)+' '+tlHM(hit.a)+'~'+tlHM(hit.b)+'과 겹칩니다.'};
  return {a:a,b:b,n:Math.round((b-a)/60000),err:''};
}
function modalTlAdd(V){
  var T=S.tla,c=tlaCheck(V),b='<p class="hint">공부한 시각을 직접 넣습니다. 직접 넣은 시간으로 기록되고, 날마다 공부한 시각에 함께 보입니다.</p>';
  b+='<div class="fld"><h3>날짜</h3><p><b>'+trimDL(T.date)+'</b></p></div>';
  b+='<div class="fld"><h3>과목</h3><div class="chips">'+mySubs(V).map(function(s){return chipBtn('tla-set','sid',s.id,subLabel(V,s.id),T.sid===s.id);}).join('')+'</div></div>';
  b+='<div class="fld"><h3>시각</h3><div class="tlarow"><input type="time" data-draft="tlaA" data-live="1" value="'+esc(S.draft.tlaA||'')+'" aria-label="시작 시각"><span>~</span><input type="time" data-draft="tlaB" data-live="1" value="'+esc(S.draft.tlaB||'')+'" aria-label="끝 시각"></div></div>';
  b+='<p class="hint">'+(c.err?esc(c.err):esc(subLabel(V,T.sid))+' '+tlHM(c.a)+' ~ '+tlHM(c.b)+' <b>'+fmtMins(c.n)+'</b>')+'</p>';
  return dlg('wide',{id:'tladd',t:'공부한 시각 넣기'},b,'<span class="hint">새벽 0~5시는 이 날 밤으로 칩니다.</span><div class="df"><button class="btn primary" data-act="tla-go"'+(c.err?' disabled':'')+'>넣기</button></div>');
}
function tlaGo(){
  var V=view(),T=S.tla;if(!T||!V.me||!need())return;var c=tlaCheck(V);if(c.err){flash(c.err);return;}
  var u=snap(['days/'+V.me+'_'+T.date]);
  editDay(T.date,function(d){d.manual=obj(d.manual);d.manual[T.sid]=Math.min(1200,(+d.manual[T.sid]||0)+c.n);var t=obj(d.tl);t['m'+Math.round(c.a/1000).toString(36)]={s:T.sid,a:c.a,b:c.b,m:1};d.tl=t;});
  if(S.modal&&S.modal.type==='tladd')closeModal();
  flash(trimDL(T.date)+' '+subLabel(V,T.sid)+' '+tlHM(c.a)+'~'+tlHM(c.b)+'을 넣었습니다.',u);
}
function reportTl(V,Wk){
  var days=Wk.days,rows=[],lo=24*60,hi=0,col=function(s){return s==='etc'?SGRAY:subCol(V,s);};
  days.forEach(function(d){
    var x=dayOf(V,V.me,d),L=tlList(V,V.me,d),T=L.filter(function(g){return !g.m;}),hh=obj(x.hh),man=0,msum=0,blocks=[],ap=false;
    Object.keys(x.manual).forEach(function(s){man+=+x.manual[s]||0;});
    L.forEach(function(g){if(g.m)msum+=Math.round((+g.b-+g.a)/60000);});
    var ex=function(g){var a=tlMin(d,g.a),b=tlMin(d,g.b);blocks.push({s:g.s,a:a,b:b,t:g,m:!!g.m});lo=Math.min(lo,a);hi=Math.max(hi,b);};
    if(T.length)T.forEach(ex);
    else Object.keys(hh).forEach(function(k){var hr=+k.slice(1),o=obj(hh[k]),m0=(hr<DAY_H?hr+24:hr)*60,off=0;Object.keys(o).forEach(function(s){var v=+o[s]||0;if(!v)return;blocks.push({s:s,a:m0+off,b:m0+off+v,ap:1});off+=v;ap=true;});lo=Math.min(lo,m0);hi=Math.max(hi,m0+60);});
    L.filter(function(g){return g.m;}).forEach(ex);
    rows.push({d:d,bl:blocks,man:Math.max(0,man-msum),ap:ap});
  });
  var h='<section class="card" id="c-rtl-'+S.repWeek+'" style="--k:5"><div class="ct"><h2>날마다 공부한 시각</h2><small>타이머·직접 넣은 시각</small></div>';
  if(hi<=lo){lo=DAY_H*60;hi=(DAY_H+24)*60;}
  lo=Math.max(DAY_H*60,Math.floor(lo/60)*60);hi=Math.min((DAY_H+24)*60,Math.ceil(hi/60)*60);if(hi-lo<180)hi=Math.min((DAY_H+24)*60,lo+180);
  var span=hi-lo,ticks='';for(var m=lo;m<=hi;m+=60){var hr=(m/60)%24;if((m-lo)%(span>720?180:120)===0)ticks+='<i style="left:'+((m-lo)/span*100).toFixed(2)+'%">'+hr+'시</i>';}
  h+='<div class="tlx">';
  rows.forEach(function(r){
    if(r.d>today())return;
    var dd=pd(r.d),lab=(dd.getMonth()+1)+'/'+dd.getDate()+' '+DOW[dd.getDay()],tot0=dayOf(V,V.me,r.d),has0=Object.keys(tot0.mins).some(function(s){return +tot0.mins[s]>0;});
    h+='<div class="tlr"><div class="tlh"><b>'+lab+'</b>'+(r.d===today()?' <small>오늘</small>':'')+'<span class="tlbtns"><button class="btn ghost tltrim" data-act="tl-addopen" data-v="'+r.d+'">+ 넣기</button>'+(has0?'<button class="btn ghost tltrim" data-act="tl-trim" data-v="'+r.d+'">시간 빼기</button>':'')+'</span></div>';
    if(!r.bl.length){var tm0=Object.keys(tot0.mins).reduce(function(a,s){return a+(+tot0.mins[s]||0);},0);h+='<p class="tle">'+(tm0?'시각 없이 기록된 시간 '+fmtMins(tm0)+(r.man?' (직접 넣은 시간 '+fmtMins(r.man)+' 따로)':''):r.man?'시각 없이 직접 넣은 시간 '+fmtMins(r.man)+'만 있습니다.':'기록 없음')+'</p></div>';return;}
    h+='<div class="tlbar"><span class="tlt">'+ticks+'</span>'+r.bl.map(function(b){var l=(Math.max(b.a,lo)-lo)/span*100,w=Math.max(.6,(Math.min(b.b,hi)-Math.max(b.a,lo))/span*100);return '<em class="'+(b.m?'tlm':'')+'" style="left:'+l.toFixed(2)+'%;width:'+w.toFixed(2)+'%;--c:'+col(b.s)+';background:'+col(b.s)+(b.ap?';opacity:.55':'')+'" title="'+esc(subLabel(V,b.s))+'"></em>';}).join('')+'</div>';
    if(r.ap)h+='<p class="tle">타이머 시간은 시간대만 기록된 날이라 몇 시쯤 했는지만 보입니다.</p>';
    var ex=r.bl.filter(function(b){return b.t;});
    if(ex.length){
      h+='<ul class="tll">';
      ex.forEach(function(b){var kk=r.d+'|'+b.t.k,on=S.tlDelK===kk;h+='<li><i style="background:'+col(b.s)+'"></i><span>'+esc(subLabel(V,b.s))+(b.m?' <small class="tlmk">직접</small>':'')+'</span><b>'+tlHM(b.t.a)+' ~ '+tlHM(b.t.b)+'</b><em>'+fmtMins(Math.round((+b.t.b-+b.t.a)/60000))+'</em><button class="btn ghost tldel'+(on?' on':'')+'" data-act="tl-del" data-v="'+esc(kk)+'">'+(on?'정말 지우기':'지우기')+'</button></li>';});
      h+='</ul>';
    }
    if(r.man)h+='<p class="tle">시각 없이 직접 넣은 시간 '+fmtMins(r.man)+'은 막대에서 빠졌습니다.</p>';
    h+='</div>';
  });
  return h+'</div></section>';
}
