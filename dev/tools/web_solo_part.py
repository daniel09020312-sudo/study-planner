# 개인용 방(웹 판): 새 방 만들 때 '개인용/팀용' 고르기와 겨울방학 시간표 넣기, 설정 > 방에서 방 종류 바꾸기·시간표 넣기/빼기
sub("b+='<button class=\"nrchk\" data-act=\"nr-subj\"", """b+='<label class="lb">방 종류</label><div class="seg mini" role="group" aria-label="방 종류" style="grid-template-columns:1fr 1fr"><button data-act="nr-solo" data-v="0" aria-pressed="'+(S.nrSolo?'false':'true')+'">팀용 (친구들과)</button><button data-act="nr-solo" data-v="1" aria-pressed="'+(S.nrSolo?'true':'false')+'">개인용 (나 혼자)</button></div><p class="hint" style="margin-top:6px">'+(S.nrSolo?'개인용 방에는 순위·도전·게시판·메시지·상점과 점수·배지가 없습니다. 위 참여할 사람 칸의 맨 위 이름(없으면 \\'나\\')으로 들어갑니다.':'친구들과 같이 쓰는 방입니다.')+'</p>';
  if(S.nrSolo&&admCodeOn())b+='<button class="nrchk" data-act="nr-w27" aria-pressed="'+(S.nrW27!==false?'true':'false')+'"><i aria-hidden="true"></i>겨울방학 시간표(12/20~1/2) 넣기</button>';
  b+='<button class="nrchk" data-act="nr-subj\"""")
sub("if(typeof cfg.certHour!=='number')cfg.certHour=29;", "if(typeof cfg.certHour!=='number')cfg.certHour=29;\n  delete cfg.solo;if(S.nrSolo){cfg.solo=1;['notice','meet','prizes','prize','finalOk','cgoal','penalty','penaltyFinal'].forEach(function(k){delete cfg[k];});if(S.nrSubj){var Vs0=view(),sk0=Vs0.me?skipOf(Vs0,Vs0.me):{};Object.keys(subs).forEach(function(k){var x=subs[k];if(!x||sk0[k]){delete subs[k];return;}x=subs[k]=clone(x);x.by='m1';if(Vs0.me&&Array.isArray(x.items))x.items=x.items.filter(function(it){return it&&(!it.by||it.by===Vs0.me);}).map(function(it){var y=clone(it);if(y.by)y.by='m1';return y;});});}ppl=(ppl.length?ppl:['나']).slice(0,1);cfg.roster=ppl.map(function(n,i){return {id:'m'+(i+1),name:n};});}")
sub("      goRoom({url:url,room:room,name:nm,code:code});", "      if(S.nrSolo&&S.nrW27!==false&&admCodeOn()){try{sessionStorage.setItem('gbb_w27',room);}catch(e){}}\n      goRoom({url:url,room:room,name:nm,code:code});")
sub("    case 'nr-subj':S.nrSubj=!S.nrSubj;break;", """    case 'nr-subj':S.nrSubj=!S.nrSubj;break;
    case 'nr-solo':S.nrSolo=el.getAttribute('data-v')==='1';break;
    case 'nr-w27':S.nrW27=S.nrW27===false;break;
    case 'room-solo':{var Vso=view(),on=el.getAttribute('data-v')==='1';if(!Vso.me||adminId(Vso)!==Vso.me||!need())break;if(on===isSolo(Vso))break;if(on&&Vso.roster.length>1&&prev!=='solo1'){S.confirm='solo1';break;}editCfg(function(c){if(on){c.solo=1;delete c.notice;delete c.meet;}else delete c.solo;});if(on&&S.remote&&S.roomInfo&&S.roomInfo.code){var oc=S.roomInfo.code,ou=S.remote.url;fbRaw(ou,'joincode-'+oc,'DELETE').catch(function(){});var ni2={name:S.roomInfo.name||roomName(),code:'',at:Date.now()};S.net.write('meta/room',ni2).then(function(){S.roomInfo=ni2;roomTick();render();}).catch(function(){});}if(!on)S.codeTried=false;flash(on?'개인용 방으로 바꿨습니다. 점수·순위·메시지 같은 기능이 숨겨집니다.':'팀용 방으로 바꿨습니다.');break;}
    case 'w27-put':if(!admCodeOn()&&!w27Has(view()))break;if(w27Put())flash('겨울방학 시간표(12/20~1/2)를 시간표에 넣었습니다.');break;
    case 'w27-del':if(prev!=='w27del'){S.confirm='w27del';break;}w27Del();flash('넣었던 겨울방학 시간표를 뺐습니다.');break;""")
sub("  h+='<div class=\"rmacts\"><button class=\"rmact mv\"", """  if(isAdm||isSolo(V)){h+='<div class="solosec" style="margin-top:12px"><label class="lb" style="margin-top:0">방 종류</label>';
    if(isAdm)h+='<div class="seg mini" role="group" aria-label="방 종류" style="grid-template-columns:1fr 1fr"><button data-act="room-solo" data-v="0" aria-pressed="'+(isSolo(V)?'false':'true')+'">팀용</button><button data-act="room-solo" data-v="1" aria-pressed="'+(isSolo(V)?'true':'false')+'">'+(S.confirm==='solo1'?'한 번 더 누르면 개인용':'개인용')+'</button></div>';
    h+='<p class="hint" style="margin-top:6px">'+(isSolo(V)?'<b>개인용 방</b>입니다. 할 일, 타이머, 시간표, 진도, 리포트만 보입니다.':'팀용 방입니다. 개인용으로 바꾸면 순위·도전·게시판·메시지·상점과 점수·배지가 숨겨집니다(기록은 지우지 않음).')+'</p>';
    if(isSolo(V)&&V.me&&(admCodeOn()||w27Has(V)))h+='<div class="row" style="margin-top:8px">'+(w27Has(V)?'<button class="btn small" data-act="w27-put">겨울방학 시간표 다시 넣기</button><button class="btn small" data-act="w27-del">'+(S.confirm==='w27del'?'한 번 더 누르면 뺍니다':'겨울방학 시간표 빼기')+'</button>':'<button class="btn small primary" data-act="w27-put">겨울방학 시간표(12/20~1/2) 넣기</button>')+'</div>';
    h+='</div>';}
  h+='<div class="rmacts"><button class="rmact mv\"""")
sub("function after(V){", """function soloSeedTick(V){
  if(!S.w27Fix&&isSolo(V)&&V.me&&S.ready&&canWrite()&&netFresh()&&w27Old(V)){S.w27Fix=true;w27Put();}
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
# 개인용 방은 참여 코드가 없음(팀 방과 따로): 만들 때 코드·joincode를 만들지 않고, 저절로 만들지도 않음. 개인용으로 바꾸면 코드를 지움
sub("  newCode(url).then(function(code){", "  (S.nrSolo?Promise.resolve(''):newCode(url)).then(function(code){")
sub("jobs.push(['joincode-'+code,{r:room,n:nm,at:now}]);", "if(code)jobs.push(['joincode-'+code,{r:room,n:nm,at:now}]);")
sub("if(!ri.code&&!S.codeTried&&canWrite()){", "if(!ri.code&&!S.codeTried&&canWrite()&&S.ready&&!isSolo()){")
sub("<div><small>참여 코드</small><b class=\"rmcode\">'+(ri.code?fmtCode(ri.code):'만드는 중')+'</b></div>", "'+(isSolo(V)?'<div><small>방 종류</small><b>개인용 (나 혼자)</b></div>':'<div><small>참여 코드</small><b class=\"rmcode\">'+(ri.code?fmtCode(ri.code):'만드는 중')+'</b></div>')+'")
sub("h+='<div class=\"row\" style=\"margin-top:10px\"><button class=\"btn small primary\" data-act=\"open\" data-modal=\"invite\"", "if(isSolo(V))h+='<div class=\"row\" style=\"margin-top:10px\">'+(isAdm?'<button class=\"btn small\" data-act=\"open\" data-modal=\"roomadm\">방 이름 바꾸기</button>':'')+(isStandalone()?'':'<button class=\"btn small\" data-act=\"open\" data-modal=\"a2hs\">앱으로 추가하기</button>')+'</div>';\n  else h+='<div class=\"row\" style=\"margin-top:10px\"><button class=\"btn small primary\" data-act=\"open\" data-modal=\"invite\"")
sub("if(!(V.me&&adminId(V)===V.me&&ri.code))return dlg", "if(!(V.me&&adminId(V)===V.me&&(ri.code||isSolo(V))))return dlg")
sub("b+='<div class=\"sec\"><h3>참여 코드<small>", "if(!isSolo(V))b+='<div class=\"sec\"><h3>참여 코드<small>")
# 개인용: 설정에서 팀 기능(할 일 공개, 점수 초기화, 비밀번호, 참여 인원, 규칙, 찌르기 알림, 공지, 점수 집계 기간) 숨김
for _t in ['<div class="fld"><h3>내 할 일 공개', '<div class="sec"><h3>내 점수 초기화', '<div class="sec"><h3>내 비밀번호', '<div class="sec"><h3>참여 인원<small', '<div class="sec"><h3>규칙', '<div class="sec"><h3>찌르기 알림<small', '<div class="sec"><h3>공지', '<div class="sec"><h3>점수 집계 기간<small']:
    sub(_t, _t.replace('class="fld"', 'class="fld solox"').replace('class="sec"', 'class="sec solox"'))
