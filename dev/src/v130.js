/* ---------- v130: 시간대에 직접 넣은 시간도 타이머 시간(d.mins, hh)으로 침. 새로 넣는 구간은 {s,a,b,m:2}.
   v129에서 직접 입력(manual)으로 넣은 구간(m:1)은 이름을 고른 뒤 한 번 mins로 옮김(tlMig) ---------- */
function tlaGo(){
  var V=view(),T=S.tla;if(!T||!V.me||!need())return;var c=tlaCheck(V);if(c.err){flash(c.err);return;}
  var u=snap(['days/'+V.me+'_'+T.date]);
  editDay(T.date,function(d){d.mins[T.sid]=Math.min(1200,(+d.mins[T.sid]||0)+c.n);hhAddAt(d,T.sid,c.n,c.b);var t=obj(d.tl);t['m'+Math.round(c.a/1000).toString(36)]={s:T.sid,a:c.a,b:c.b,m:2};d.tl=t;});
  if(S.modal&&S.modal.type==='tladd')closeModal();
  flash(trimDL(T.date)+' '+subLabel(V,T.sid)+' '+tlHM(c.a)+'~'+tlHM(c.b)+'을 넣었습니다.',u);
}
function tlDel(date,k){
  var V=view();if(!V.me||!need()||date>today())return;
  var g=obj(dayOf(V,V.me,date).tl)[k];if(!g)return;
  var sid=g.s,n=Math.max(1,Math.round((+g.b-+g.a)/60000)),u=snap(['days/'+V.me+'_'+date]);
  editDay(date,function(d){
    if(+g.m===1){d.manual=obj(d.manual);var mm=Math.max(0,(+d.manual[sid]||0)-n);if(mm)d.manual[sid]=mm;else delete d.manual[sid];}
    else{var m=Math.max(0,(+d.mins[sid]||0)-n);if(m)d.mins[sid]=m;else delete d.mins[sid];tlHhSub(d,+g.a,+g.b,sid,n);}
    var t=obj(d.tl);delete t[k];if(Object.keys(t).length)d.tl=t;else delete d.tl;
  });
  S.tlDelK=null;flash(trimDL(date)+' '+subLabel(V,sid)+' '+tlHM(g.a)+'~'+tlHM(g.b)+'을 지웠습니다.',u);
}
function tlMig(V){
  if(!V||!V.me||!netFresh())return;var did=S.tlMigDid=S.tlMigDid||{};
  var pre=V.me+'_';
  Object.keys(V.days||{}).forEach(function(k){
    if(k.indexOf(pre)!==0||did[k])return;var t=obj(obj(V.days[k]).tl),ks=Object.keys(t).filter(function(x){return t[x]&&+t[x].m===1;});if(!ks.length)return;did[k]=1;
    editDay(k.slice(pre.length),function(d){
      var tt=obj(d.tl);d.manual=obj(d.manual);
      ks.forEach(function(x){var g=tt[x];if(!g||+g.m!==1)return;var n=Math.max(1,Math.round((+g.b-+g.a)/60000)),sid=g.s;
        var mm=Math.max(0,(+d.manual[sid]||0)-n);if(mm)d.manual[sid]=mm;else delete d.manual[sid];
        d.mins[sid]=Math.min(1200,(+d.mins[sid]||0)+n);hhAddAt(d,sid,n,+g.b);g.m=2;});
      d.tl=tt;
    });
  });
}
function tlHhOnly(hh,L){
  var h=clone(obj(hh));
  L.forEach(function(g){if(+g.m!==2)return;for(var t=+g.b-30000;t>=+g.a;t-=60000){var k='h'+new Date(t).getHours(),o=h[k];if(o&&+o[g.s]>0){o[g.s]--;if(!o[g.s])delete o[g.s];}}});
  return h;
}
