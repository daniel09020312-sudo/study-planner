/* ---------- v127: 과목을 몇 시부터 몇 시까지 했는지. 타이머가 분을 적을 때 day.tl={k<시작>:{s:과목,a:시작ms,b:끝ms}}에 구간을 남김
   (같은 과목이 3분 안에 이어지면 한 구간). 시간을 빼면(hhSub) 늦은 구간부터 줄임. 리포트 '날마다 공부한 시각' 칸 ---------- */
var TL_GAP=3*60000;
function tlAdd(d,sid,a,b){
  if(!(b>a))return;var t=obj(d.tl),best=null;
  Object.keys(t).forEach(function(k){var x=t[k];if(x&&x.s===sid&&+x.b>=a-TL_GAP&&+x.a<=b&&(!best||+x.b>+t[best].b))best=k;});
  if(best){var y=t[best];y.a=Math.min(+y.a,a);y.b=Math.max(+y.b,b);}
  else t['k'+Math.round(a/1000).toString(36)]={s:sid,a:a,b:b};
  d.tl=t;
}
function tlSub(d,sid,n){
  if(!d.tl||!(n>0))return;var t=obj(d.tl),ms=n*60000;
  Object.keys(t).filter(function(k){return t[k]&&t[k].s===sid;}).sort(function(x,y){return +t[y].b-+t[x].b;}).forEach(function(k){
    if(ms<=0)return;var x=t[k],len=+x.b-+x.a;
    if(len<=ms+30000){delete t[k];ms-=len;}else{x.b=+x.b-ms;ms=0;}
  });
  if(Object.keys(t).length)d.tl=t;else delete d.tl;
}
var hhSub0=hhSub;hhSub=function(d,sid,n){hhSub0(d,sid,n);tlSub(d,sid,n);};
function tlList(V,mid,date){var t=obj(dayOf(V,mid,date).tl);return Object.keys(t).map(function(k){return t[k];}).filter(function(x){return x&&x.s&&+x.b>+x.a;}).sort(function(x,y){return +x.a-+y.a;});}
function tlHM(ms){var x=new Date(+ms);return x.getHours()+':'+(x.getMinutes()<10?'0':'')+x.getMinutes();}
function tlMin(date,ms){return Math.round((+ms-pd(date).getTime())/60000);}
function reportTl(V,Wk){
  var days=Wk.days,rows=[],lo=24*60,hi=0,any=0,col=function(s){return s==='etc'?SGRAY:subCol(V,s);};
  days.forEach(function(d){
    var x=dayOf(V,V.me,d),L=tlList(V,V.me,d),hh=obj(x.hh),man=0,blocks=[];
    Object.keys(x.manual).forEach(function(s){man+=+x.manual[s]||0;});
    if(L.length){L.forEach(function(g){var a=tlMin(d,g.a),b=tlMin(d,g.b);blocks.push({s:g.s,a:a,b:b,t:g});lo=Math.min(lo,a);hi=Math.max(hi,b);});}
    else Object.keys(hh).forEach(function(k){var hr=+k.slice(1),o=obj(hh[k]),m0=(hr<DAY_H?hr+24:hr)*60,off=0;Object.keys(o).forEach(function(s){var v=+o[s]||0;if(!v)return;blocks.push({s:s,a:m0+off,b:m0+off+v,ap:1});off+=v;});lo=Math.min(lo,m0);hi=Math.max(hi,m0+60);});
    if(blocks.length||man)any=1;
    rows.push({d:d,bl:blocks,man:man,ap:!L.length&&blocks.length});
  });
  var h='<section class="card" id="c-rtl-'+S.repWeek+'" style="--k:5"><div class="ct"><h2>날마다 공부한 시각</h2><small>타이머 기록</small></div>';
  if(!any)return h+'<p class="empty">이 주에 타이머로 공부한 기록이 없습니다.</p></section>';
  if(hi<=lo){lo=DAY_H*60;hi=(DAY_H+24)*60;}
  lo=Math.max(DAY_H*60,Math.floor(lo/60)*60);hi=Math.min((DAY_H+24)*60,Math.ceil(hi/60)*60);if(hi-lo<180)hi=Math.min((DAY_H+24)*60,lo+180);
  var span=hi-lo,ticks='';for(var m=lo;m<=hi;m+=60){var hr=(m/60)%24;if((m-lo)%(span>720?180:120)===0)ticks+='<i style="left:'+((m-lo)/span*100).toFixed(2)+'%">'+hr+'시</i>';}
  h+='<div class="tlx">';
  rows.forEach(function(r){
    if(r.d>today()&&!r.bl.length&&!r.man)return;
    var dd=pd(r.d),lab=(dd.getMonth()+1)+'/'+dd.getDate()+' '+DOW[dd.getDay()];
    h+='<div class="tlr"><div class="tlh"><b>'+lab+'</b>'+(r.d===today()?' <small>오늘</small>':'')+'</div>';
    if(!r.bl.length){h+='<p class="tle">'+(r.man?'직접 넣은 시간 '+fmtMins(r.man)+'만 있습니다.':'기록 없음')+'</p></div>';return;}
    h+='<div class="tlbar"><span class="tlt">'+ticks+'</span>'+r.bl.map(function(b){var l=(Math.max(b.a,lo)-lo)/span*100,w=Math.max(.6,(Math.min(b.b,hi)-Math.max(b.a,lo))/span*100);return '<em style="left:'+l.toFixed(2)+'%;width:'+w.toFixed(2)+'%;background:'+col(b.s)+(b.ap?';opacity:.55':'')+'" title="'+esc(subLabel(V,b.s))+'"></em>';}).join('')+'</div>';
    if(r.ap)h+='<p class="tle">시간대만 기록된 날이라 몇 시쯤 했는지만 보입니다.</p>';
    else{
      h+='<ul class="tll">';
      r.bl.forEach(function(b){h+='<li><i style="background:'+col(b.s)+'"></i><span>'+esc(subLabel(V,b.s))+'</span><b>'+tlHM(b.t.a)+' ~ '+tlHM(b.t.b)+'</b><em>'+fmtMins(Math.round((+b.t.b-+b.t.a)/60000))+'</em></li>';});
      h+='</ul>';
    }
    if(r.man)h+='<p class="tle">직접 넣은 시간 '+fmtMins(r.man)+'은 시각이 없어 빠졌습니다.</p>';
    h+='</div>';
  });
  return h+'</div></section>';
}
