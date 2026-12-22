/* ---------- v117: 개인용 방(meta/config solo=1). 혼자 쓰는 방이라 순위·도전·게시판·메시지 탭, 상점, 점수·출석·인증·배지 알림, 같이 공부하기·반 목표·노동요 같은 칸을 숨기고 할 일·타이머·시간표·진도·리포트만 남김 ---------- */
var SOLO_HIDE=['rank','play','board','chat'];
function isSolo(V){V=V||V0;return !!(V&&V.cfg&&V.cfg.solo);}
(function(){
  function guard(fn){return function(V){if(isSolo(V))return;return fn.apply(this,arguments);};}
  eggTick=guard(eggTick);finRevTick=guard(finRevTick);cgTick=guard(cgTick);meetTick=guard(meetTick);lotTick=guard(lotTick);afterPlay=guard(afterPlay);
  var pop0=pop;pop=function(d){if(isSolo())return;return pop0.apply(this,arguments);};
})();
/* 겨울방학 시간표(2026-12-20 ~ 2027-01-02). 매그나는 가서 자습하는 곳이라 이름은 '매그나', 종류는 자습(self). 시간표 '이 날만 일정'(progress.<나>.tt.x)에 넣음, id가 w27로 시작 */
var WINTER27=(function(){
  var E={};function e(d,a,b,k,t){(E[d]=E[d]||[]).push([a,b,k,t]);}
  function A(d,ml){e(d,'08:30','12:00','self','매그나');e(d,'12:00','13:10','etc',ml||'점심');e(d,'13:10','18:00','self','매그나');e(d,'18:00','19:00','etc','저녁');e(d,'19:00','22:00','academy','수학');}
  function B(d,ml,ev){e(d,'08:30','12:00','self','매그나');e(d,'12:00','13:10','etc',ml||'점심');e(d,'13:10','17:20','self','매그나');e(d,'17:20','18:30','etc','저녁');e(d,'18:30','22:00','self',ev||'매그나');}
  function C(d){e(d,'09:00','12:00','academy','수학');e(d,'12:00','13:10','etc','점심');e(d,'13:10','17:20','self','매그나');e(d,'17:20','18:30','etc','저녁');e(d,'18:30','22:00','self','매그나');}
  e('2026-12-20','18:00','21:00','academy','오르다 국어');
  A('2026-12-21');B('2026-12-22','점심(급식)');A('2026-12-23');B('2026-12-24','점심(급식)');B('2026-12-25');C('2026-12-26');
  e('2026-12-27','09:00','12:30','academy','시대인재 국어');e('2026-12-27','13:30','17:00','academy','시대인재 통과');e('2026-12-27','18:20','22:00','academy','시대인재 통사');
  B('2026-12-29','점심(급식)','매그나 (시대인재 수능영어 인강)');A('2026-12-30');
  e('2027-01-01','08:30','12:00','self','매그나');e('2027-01-01','12:00','13:10','etc','점심');e('2027-01-01','13:10','14:00','self','매그나');e('2027-01-01','14:00','16:00','academy','엘리트 화학');e('2027-01-01','16:00','17:20','self','매그나');e('2027-01-01','17:20','18:30','etc','저녁');e('2027-01-01','18:30','22:00','self','매그나');
  C('2027-01-02');
  return E;
})();
function w27Has(V){var x=ttData(V).x;return Object.keys(x).some(function(d){return arr(x[d]).some(function(b){return b&&String(b.id||'').indexOf('w27')===0;});});}
function w27Put(){
  var V=view();if(!V.me||!need())return false;
  var lim=addDays(today(),-21);
  editTT(function(T){Object.keys(WINTER27).forEach(function(d){if(d<lim)return;var a=arr(T.x[d]).filter(function(b){return !(b&&String(b.id||'').indexOf('w27')===0);});WINTER27[d].forEach(function(r,i){var p=function(t){var q=t.split(':');return +q[0]*60+(+q[1]);};a.push({id:'w27'+d.replace(/-/g,'')+i,k:r[2],t:r[3],s:p(r[0]),e:p(r[1])});});T.x[d]=a;});});
  return true;
}
function w27Del(){editTT(function(T){Object.keys(T.x).forEach(function(d){T.x[d]=arr(T.x[d]).filter(function(b){return !(b&&String(b.id||'').indexOf('w27')===0);});});});}
/* 예전에 넣은 겨울방학 시간표('매그나 자습', 기타)는 새 모양(이름 '매그나', 종류 자습)으로 */
function w27Old(V){var x=ttData(V).x;return Object.keys(x).some(function(d){return arr(x[d]).some(function(b){return b&&String(b.id||'').indexOf('w27')===0&&String(b.t||'').indexOf('매그나 자습')===0;});});}
