# 개인용 방(웹 판): 새 방 만들 때 '개인용/팀용' 고르기와 겨울방학 시간표 넣기, 설정 > 방에서 방 종류 바꾸기·시간표 넣기/빼기
sub("b+='<button class=\"nrchk\" data-act=\"nr-subj\"", """b+='<label class="lb">방 종류</label><div class="seg mini" role="group" aria-label="방 종류" style="grid-template-columns:1fr 1fr"><button data-act="nr-solo" data-v="0" aria-pressed="'+(S.nrSolo?'false':'true')+'">팀용 (친구들과)</button><button data-act="nr-solo" data-v="1" aria-pressed="'+(S.nrSolo?'true':'false')+'">개인용 (나 혼자)</button></div><p class="hint" style="margin-top:6px">'+(S.nrSolo?'개인용 방에는 순위·도전·게시판·메시지·상점과 점수·배지가 없습니다. 위 참여할 사람 칸의 맨 위 이름(없으면 \\'나\\')으로 들어갑니다.':'친구들과 같이 쓰는 방입니다.')+'</p>';
  if(S.nrSolo)b+='<button class="nrchk" data-act="nr-w27" aria-pressed="'+(S.nrW27!==false?'true':'false')+'"><i aria-hidden="true"></i>겨울방학 시간표(12/20~1/2) 넣기</button>';
  b+='<button class="nrchk" data-act="nr-subj\"""")
sub("if(typeof cfg.certHour!=='number')cfg.certHour=29;", "if(typeof cfg.certHour!=='number')cfg.certHour=29;\n  delete cfg.solo;if(S.nrSolo){cfg.solo=1;ppl=(ppl.length?ppl:['나']).slice(0,1);cfg.roster=ppl.map(function(n,i){return {id:'m'+(i+1),name:n};});}")
sub("      goRoom({url:url,room:room,name:nm,code:code});", "      if(S.nrSolo&&S.nrW27!==false){try{sessionStorage.setItem('gbb_w27',room);}catch(e){}}\n      goRoom({url:url,room:room,name:nm,code:code});")
sub("    case 'nr-subj':S.nrSubj=!S.nrSubj;break;", """    case 'nr-subj':S.nrSubj=!S.nrSubj;break;
    case 'nr-solo':S.nrSolo=el.getAttribute('data-v')==='1';break;
    case 'nr-w27':S.nrW27=S.nrW27===false;break;
    case 'room-solo':{var Vso=view(),on=el.getAttribute('data-v')==='1';if(!Vso.me||adminId(Vso)!==Vso.me||!need())break;if(on===isSolo(Vso))break;if(on&&Vso.roster.length>1&&prev!=='solo1'){S.confirm='solo1';break;}editCfg(function(c){if(on)c.solo=1;else delete c.solo;});flash(on?'개인용 방으로 바꿨습니다. 점수·순위·메시지 같은 기능이 숨겨집니다.':'팀용 방으로 바꿨습니다.');break;}
    case 'w27-put':if(w27Put())flash('겨울방학 시간표(12/20~1/2)를 시간표에 넣었습니다.');break;
    case 'w27-del':if(prev!=='w27del'){S.confirm='w27del';break;}w27Del();flash('넣었던 겨울방학 시간표를 뺐습니다.');break;""")
sub("  h+='<div class=\"rmacts\"><button class=\"rmact mv\"", """  if(isAdm||isSolo(V)){h+='<div class="solosec" style="margin-top:12px"><label class="lb" style="margin-top:0">방 종류</label>';
    if(isAdm)h+='<div class="seg mini" role="group" aria-label="방 종류" style="grid-template-columns:1fr 1fr"><button data-act="room-solo" data-v="0" aria-pressed="'+(isSolo(V)?'false':'true')+'">팀용</button><button data-act="room-solo" data-v="1" aria-pressed="'+(isSolo(V)?'true':'false')+'">'+(S.confirm==='solo1'?'한 번 더 누르면 개인용':'개인용')+'</button></div>';
    h+='<p class="hint" style="margin-top:6px">'+(isSolo(V)?'<b>개인용 방</b>입니다. 할 일, 타이머, 시간표, 진도, 리포트만 보입니다.':'팀용 방입니다. 개인용으로 바꾸면 순위·도전·게시판·메시지·상점과 점수·배지가 숨겨집니다(기록은 지우지 않음).')+'</p>';
    if(isSolo(V)&&V.me)h+='<div class="row" style="margin-top:8px">'+(w27Has(V)?'<button class="btn small" data-act="w27-put">겨울방학 시간표 다시 넣기</button><button class="btn small" data-act="w27-del">'+(S.confirm==='w27del'?'한 번 더 누르면 뺍니다':'겨울방학 시간표 빼기')+'</button>':'<button class="btn small primary" data-act="w27-put">겨울방학 시간표(12/20~1/2) 넣기</button>')+'</div>';
    h+='</div>';}
  h+='<div class="rmacts"><button class="rmact mv\"""")
sub("function after(V){", """function soloSeedTick(V){
  if(S.w27Carry&&!S.modal&&!S.check&&V.me){S.w27Carry=false;if(typeof crRooms==='function'&&crRooms().length)setTimeout(function(){if(!S.modal){openModal('carry',null);render();}},300);return;}
  var fl=null;try{fl=sessionStorage.getItem('gbb_w27');}catch(e){}
  if(!fl||!S.remote||S.remote.room!==fl||!V.me||!S.ready||!canWrite()||!netFresh())return;
  try{sessionStorage.removeItem('gbb_w27');}catch(e){}
  if(!w27Has(V))w27Put();
  flash('개인용 방을 만들고 겨울방학 시간표를 넣었습니다. 다른 방의 할 일·과목은 설정 > 방 > 다른 방에서 가져오기로 옮길 수 있습니다.');
  S.w27Carry=true;
}
function after(V){
  try{soloSeedTick(V);}catch(e){}""")
sub("      try{sessionStorage.setItem('gbb_newroom','1');}catch(e){}", "      if(!S.nrSolo){try{sessionStorage.setItem('gbb_newroom','1');}catch(e){}}")
