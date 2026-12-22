/* v121: 시간표 가로 넘기기를 부드럽게. 손가락 방향을 처음 움직일 때 정하고(TTS.ax),
   가로면 세로 움직임을 막고(preventDefault) 손가락을 따라 scrollLeft를 옮긴 뒤,
   놓으면 빠르기를 보고 하루 칸 단위로 부드럽게 멈춘다(ttXAnim). 세로면 브라우저에 맡기고 가로는 안 움직인다(.ttscroll touch-action:pan-y). */
var TTS=null;
function ttEase(t){return 1-Math.pow(1-t,3);}
function ttXAnim(sc,to,done){
  if(TTX.raf)cancelAnimationFrame(TTX.raf);
  var fr=sc.scrollLeft,d=to-fr,t0=0,ms=Math.max(200,Math.min(420,180+Math.abs(d)*0.35));
  if(Math.abs(d)<1){sc.scrollLeft=to;sc.__lx=to;TTX.anim=false;if(done)done();return;}
  TTX.anim=true;
  function step(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/ms);sc.scrollLeft=fr+d*ttEase(k);sc.__lx=sc.scrollLeft;
    if(k<1)TTX.raf=requestAnimationFrame(step);else{TTX.raf=0;TTX.anim=false;if(done)done();}}
  TTX.raf=requestAnimationFrame(step);
}
function ttXStop(){if(TTX.raf){cancelAnimationFrame(TTX.raf);TTX.raf=0;}TTX.anim=false;}
document.addEventListener('touchstart',function(e){
  TTS=null;var t=e.target;if(!t||!t.closest||e.touches.length!==1)return;
  var sc=t.closest('#ttScroll');if(!sc||t.closest('.ttchip,.tbr,.ttbchk'))return;
  ttXStop();clearTimeout(TTX.t);
  var p=e.touches[0];TTS={sc:sc,x0:p.clientX,y0:p.clientY,sl0:sc.scrollLeft,ax:null,s:[[Date.now(),sc.scrollLeft]]};
},{passive:true});
document.addEventListener('touchmove',function(e){
  if(!TTS)return;if((typeof DR!=='undefined'&&DR&&DR.on)||e.touches.length!==1){TTS=null;return;}
  var p=e.touches[0],dx=p.clientX-TTS.x0,dy=p.clientY-TTS.y0;
  if(!TTS.ax){if(!dx&&!dy)return;TTS.ax=Math.abs(dx)>Math.abs(dy)?'x':'y';}
  if(TTS.ax!=='x')return;
  e.preventDefault();
  var sc=TTS.sc,max=sc.scrollWidth-sc.clientWidth;sc.scrollLeft=Math.max(0,Math.min(max,TTS.sl0-dx));sc.__lx=sc.scrollLeft;
  var now=Date.now();TTS.s.push([now,sc.scrollLeft]);while(TTS.s.length>2&&now-TTS.s[0][0]>100)TTS.s.shift();
},{passive:false});
function ttTouchEnd(){
  var T=TTS;TTS=null;if(!T||T.ax!=='x')return;
  var sc=T.sc,cw=ttColW(sc);if(!cw)return;
  var a=T.s[0],b=T.s[T.s.length-1],v=b[0]>a[0]?(b[1]-a[1])/(b[0]-a[0]):0; // px/ms, 오른쪽으로 갈수록 +
  if(Date.now()-b[0]>80)v=0;
  var m=sc.querySelectorAll('.ttcol').length,n=ttSpan(),i0=Math.round(T.sl0/cw),idx=Math.round((sc.scrollLeft+v*120)/cw);
  if(idx===i0&&Math.abs(v)>0.3)idx+=v>0?1:-1;
  idx=Math.max(0,Math.min(m-n,idx));
  ttXAnim(sc,Math.round(idx*cw),ttXSync);
}
document.addEventListener('touchend',ttTouchEnd,{passive:true});
document.addEventListener('touchcancel',ttTouchEnd,{passive:true});
