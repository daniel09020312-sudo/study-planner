/* v141: 고정 일정(학원·자습·기타) 하나를 다른 날에 복사. 창의 날짜 칩을 누르면 같은 시간에 '이 날만 일정'(tt.x, cp=원래 일정 id)으로,
   다시 누르면 그 복사본을 뺌. '이 날에 하나 더'는 바로 뒤 시간에. */
function cpRaw(V,d,id){return arr(obj(obj(obj(V.progress[V.me]).tt).x)[d]).filter(function(b){return b&&b.id===id;})[0]||null;}
function cpRoot(V,d,x){return x.one?(obj(cpRaw(V,d,x.id)).cp||x.id):x.id;}
function cpOn(V,d,x,root){
  var r={mine:null,same:false};
  fixedOn(V,d).forEach(function(b){
    if(b.k!==x.k||b.t!==x.t||b.s!==x.s||b.e!==x.e)return;
    var w=b.one?obj(cpRaw(V,d,b.id)):{};if(w.cp===root)r.mine=b.id;else r.same=true;
  });
  return r;
}
function cpHtml(V,d,x){
  if(x.k==='school'||x.off||ttLocked())return '';
  var root=cpRoot(V,d,x),b='<div class="fld" id="ttcp"><h3>다른 날에 복사<small>누르면 '+fmtHM(x.s)+'~'+fmtHM(x.e)+'에 하나 더 놓입니다. 다시 누르면 빠집니다.</small></h3><div class="chips">';
  for(var i=-7;i<21;i++){var y=addDays(today(),i);if(y===d)continue;var o=cpOn(V,y,x,root),on=!!(o.mine||o.same);b+='<button class="chip" data-act="ttf-cp" data-v="'+y+'" aria-pressed="'+(on?'true':'false')+'">'+(i===0?'오늘 ':'')+trimDL(y)+(o.same&&!o.mine?' 있음':'')+'</button>';}
  return b+'</div><div class="row" style="margin-top:10px"><button class="btn small" data-act="ttf-cp" data-v="'+d+'">이 날에 하나 더</button></div></div>';
}
function cpGo(to){
  var V=view(),x=ttSelFixed(),d=S.ttSel&&S.ttSel.d;if(!x||!d||!to||x.k==='school'||ttLocked())return;if(!need())return;
  var root=cpRoot(V,d,x),sn=snap(['progress/'+V.me]),day=shortDate(to)+' '+DOW[pd(to).getDay()]+'요일',nm=x.t||TTK[x.k],s=x.s,e=x.e;
  if(to!==d){
    var o=cpOn(V,to,x,root);
    if(o.mine){editTT(function(T){T.x[to]=arr(T.x[to]).filter(function(b){return b.id!==o.mine;});});flash(day+'에 복사한 '+jos(nm,'을','를')+' 뺐습니다.',sn);return;}
    if(o.same){flash(day+' 같은 시간에 이미 있습니다.');return;}
  }else{
    var len=e-s;if(e+len<=29*60){s=e;e=s+len;}else if(s-len>=5*60){e=s;s=e-len;}
  }
  editTT(function(T){
    var n={id:rid('x'),k:x.k,t:x.t,s:s,e:e,cp:root};if(x.sid)n.sid=x.sid;if(x.sids)n.sids=x.sids;
    T.x[to]=arr(T.x[to]).concat([n]);
  });
  flash(jos(nm,'을','를')+' '+day+' '+fmtHM(s)+'~'+fmtHM(e)+'에 복사했습니다.',sn);
}
