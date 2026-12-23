/* ---------- v123: 타이머 잠깐 멈추기. live.ps=멈춘 시각이면 lv가 그 시각에서 멈춘 값을 보여 주고,
   다시 시작하면 멈춘 만큼 start·flushed·run·next·last를 뒤로 미룸(pt=멈춘 시간 합계). 2시간 넘게 멈춰 두면 끝내고 기록 ---------- */
var PAUSE_MAX=+window.__PAUSE_MAX||2*3600000;
function timerPause(){
  var V=view(),L=V.me&&liveOf(V,V.me);if(!L||L.ps||!need())return;
  var n=clone(L);n.ps=Date.now();save('live/'+V.me,n);flash('타이머를 잠깐 멈췄습니다. 다시 시작을 누르면 이어서 잽니다.');
}
function timerResume(){
  var V=view(),L=V.me&&liveOf(V,V.me);if(!L||!L.ps||!need())return;
  var d=Math.max(0,Date.now()-(+L.ps)),n=clone(L);delete n.ps;
  ['start','flushed','run','next','last'].forEach(function(k){if(+n[k])n[k]=+n[k]+d;});
  n.pt=(+n.pt||0)+d;S.myPh=null;save('live/'+V.me,n);
}
function pauseTick(V,L,now){
  if(!L.ps||now-(+L.ps)<PAUSE_MAX)return false;
  secTail(L,now);flushLive(L,now);save('live/'+V.me,null);endFocus();flash('2시간 넘게 멈춰 둬서 타이머를 끝내고 멈추기 전까지 공부한 시간을 기록했습니다.');render();
  return true;
}
(function(){
  var lv0=lv;lv=function(L,now){var o=lv0(L,now);if(L&&L.ps)o.ps=true;return o;};
  var fi0=faceInfo;faceInfo=function(V,L,o){var f=fi0.apply(this,arguments);if(o&&o.ps){f.top='잠깐 멈춤';}return f;};
  var fh0=faceHtml;faceHtml=function(st,mid,o,f){var h=fh0.apply(this,arguments);return o&&o.ps?h.replace('<div class="tf ','<div class="tf tps '):h;};
  var ta0=timerActs;timerActs=function(o){var h=ta0.apply(this,arguments),b=o&&o.ps?'<button class="btn xl primary" data-act="timer-resume">다시 시작</button>':'<button class="btn xl soft" data-act="timer-pause">잠깐 멈추기</button>';return h.replace('<div class="tacts">','<div class="tacts">'+b);};
})();
