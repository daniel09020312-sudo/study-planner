/* ---------- v128: 공부 시간 직접 지우기. 리포트 '날마다 공부한 시각'에서 구간마다 '지우기'(두 번, tl-del),
   날마다 '시간 빼기'(tl-trim: 오늘까지 어느 날이든, 마감 지난 날도) -> 공부 시간 빼기 창(S.trim.any) ---------- */
function tlHhSub(d,a,b,sid,n){
  if(!d.hh)return;var h=obj(d.hh);
  for(var t=b-30000;t>=a&&n>0;t-=60000){var k='h'+new Date(t).getHours(),o=obj(h[k]),v=+o[sid]||0;if(!v)continue;o[sid]=v-1;n--;if(!o[sid])delete o[sid];if(Object.keys(o).length)h[k]=o;else delete h[k];}
  if(Object.keys(h).length)d.hh=h;else delete d.hh;
  if(n>0)hhSub0(d,sid,n);
}
function tlDel(date,k){
  var V=view();if(!V.me||!need()||date>today())return;
  var g=obj(dayOf(V,V.me,date).tl)[k];if(!g)return;
  var sid=g.s,n=Math.max(1,Math.round((+g.b-+g.a)/60000)),u=snap(['days/'+V.me+'_'+date]);
  editDay(date,function(d){
    var m=Math.max(0,(+d.mins[sid]||0)-n);if(m)d.mins[sid]=m;else delete d.mins[sid];
    tlHhSub(d,+g.a,+g.b,sid,n);var t=obj(d.tl);delete t[k];if(Object.keys(t).length)d.tl=t;else delete d.tl;
  });
  S.tlDelK=null;flash(trimDL(date)+' '+subLabel(V,sid)+' '+tlHM(g.a)+'~'+tlHM(g.b)+'을 지웠습니다.',u);
}
