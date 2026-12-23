/* ---------- v125: 타이머 분은 실제로 흐른 시각의 날(dayKey)에 적음. 예전에는 적는 순간의 today()에 몰아서 적어,
   앱이 꺼져 있다가 새벽 5시 뒤에 열리면 전날 밤 시간이 새 날로 들어갔음. 적지 않은 구간 [w0,w1]을 날 경계로 비례해 나눔 ---------- */
function liveWall(L,now){var w1=Math.min(now,runStart(L)+MAXRUN);if(L.ps)w1=Math.min(w1,+L.ps);var w0=+L.flushed||+L.start||w1;return {w0:Math.min(w0,w1),w1:w1};}
function liveDay(L,now){return dayKey(liveWall(L,now).w1);}
function flushParts(L,now,mins){
  var W=liveWall(L,now),w0=W.w0,w1=W.w1,span=w1-w0,segs=[];
  if(span<60000)return [{d:dayKey(w1),m:mins,end:w1}];
  for(var a=w0;a<w1;){var d=dayKey(a),nb=new Date(pd(d).getTime());nb.setDate(nb.getDate()+1);nb.setHours(DAY_H,0,0,0);var b=Math.min(w1,nb.getTime());if(b<=a)b=w1;segs.push({d:d,len:b-a,end:b});a=b;}
  var out=segs.map(function(s){var x=mins*s.len/span;return {d:s.d,m:Math.floor(x),r:x-Math.floor(x),end:s.end};}),left=mins-out.reduce(function(t,s){return t+s.m;},0);
  out.slice().sort(function(a,b){return b.r-a.r;}).forEach(function(s){if(left>0){s.m++;left--;}});
  return out.filter(function(s){return s.m>0;});
}
function hhAddAt(d,sid,mins,end){
  var h=obj(d.hh);d.hh=h;mins=Math.min(Math.round(mins)||0,600);
  for(var i=mins;i>=1;i--){var k='h'+new Date(end-(i-0.5)*60000).getHours(),o=h[k]=obj(h[k]);o[sid]=(+o[sid]||0)+1;}
}
