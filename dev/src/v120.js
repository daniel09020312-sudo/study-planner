/* v120: 시간표도 날짜가 이어지게 옆으로 스크롤 (할 일 목록 v71과 같은 방식)
   보이는 n일(S.ttStart부터) 앞뒤로 TTW_B일씩 더 그리고(S.ttWinFrom), 스크롤이 멈추면 보이는 첫날로 S.ttStart를 맞춘다.
   끝 가까이 가면 창을 다시 잡고(S.ttWinFrom) 같은 날이 보이게 scrollLeft를 맞춘다(S.ttXSet -> ttXApply). */
var TTW_B=7,TTX={t:0};
function ttWin(days,n){
  var st=days[0],m=n+2*TTW_B,f=S.ttWinFrom,ok=f&&S.ttWinN===n&&S.ttSeen===st&&diffDays(f,st)>=0&&diffDays(f,st)<=m-n;
  if(!ok){if(!(f&&S.ttWinN===n&&S.ttSeen===st))S.ttAnK=(S.ttAnK||0)+1;S.ttWinFrom=f=addDays(st,-TTW_B);S.ttWinN=n;S.ttSeen=st;S.ttXSet=true;}
  var d=[];for(var i=0;i<m;i++)d.push(addDays(f,i));
  return {d:d,k:S.ttAnK||0};
}
function ttColW(sc){var c=sc&&sc.querySelector('.ttcol');return c?c.getBoundingClientRect().width:0;}
function ttXApply(){
  if(!S.ttXSet)return;var sc=document.getElementById('ttScroll'),g=sc&&sc.querySelector('.ttg.ttw');if(!g)return;
  S.ttXSet=false;var cw=ttColW(sc);if(!cw)return;
  sc.scrollLeft=Math.round(diffDays(g.getAttribute('data-from'),S.ttStart||today())*cw);sc.__lx=sc.scrollLeft;
}
function ttXSync(){
  var sc=document.getElementById('ttScroll'),g=sc&&sc.querySelector('.ttg.ttw');if(!g)return;
  if(S.drag||(typeof DR!=='undefined'&&DR)||(typeof TTS!=='undefined'&&TTS)||TTX.anim){TTX.t=setTimeout(ttXSync,300);return;}
  var cw=ttColW(sc);if(!cw)return;
  var n=ttSpan(),m=sc.querySelectorAll('.ttcol').length,fv=Math.max(0,Math.min(m-n,Math.round(sc.scrollLeft/cw))),from=g.getAttribute('data-from'),ns=addDays(from,fv);
  if(Math.abs(sc.scrollLeft-fv*cw)>2&&typeof ttXAnim==='function'){ttXAnim(sc,Math.round(fv*cw),ttXSync);return;}
  if(ns===S.ttStart)return;
  S.ttStart=ns;S.ttSeen=ns;S.ttPick=null;S.vbDir=0;
  if(fv<2||fv+n>m-2){S.ttWinFrom=addDays(ns,-TTW_B);S.ttXSet=true;}
  S.ttScrollY=sc.scrollTop;render();
}
document.addEventListener('scroll',function(e){
  var sc=e.target;if(!sc||sc.id!=='ttScroll')return;
  if(sc.__lx===sc.scrollLeft||TTX.anim)return;sc.__lx=sc.scrollLeft;
  clearTimeout(TTX.t);TTX.t=setTimeout(ttXSync,170);
},true);
