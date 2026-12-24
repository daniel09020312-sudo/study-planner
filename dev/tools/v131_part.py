# ---------------------------------------------------------------- v131: 시간표 가로 스크롤 자리 (v120 고침)
# 칸 폭은 변형(등장 효과의 scale 등)에 영향받지 않는 계산 폭으로
sub("function ttColW(sc){var c=sc&&sc.querySelector('.ttcol');return c?c.getBoundingClientRect().width:0;}",
    "function ttColW(sc){var c=sc&&sc.querySelector('.ttcol');if(!c)return 0;var w=parseFloat(getComputedStyle(c).width)||0;return w||c.getBoundingClientRect().width;}")
# 새로 그려진 시간표(다른 탭·보기에서 돌아옴)는 늘 S.ttStart 자리로. 등장 효과가 끝난 뒤에도 칸에 맞는지 한 번 더 확인
sub("  if(!S.ttXSet)return;var sc=document.getElementById('ttScroll'),g=sc&&sc.querySelector('.ttg.ttw');if(!g)return;\n  S.ttXSet=false;var cw=ttColW(sc);if(!cw)return;",
    "  var sc=document.getElementById('ttScroll'),g=sc&&sc.querySelector('.ttg.ttw');if(!g)return;\n  if(!S.ttXSet&&sc.__xok)return;\n  S.ttXSet=false;var cw=ttColW(sc);if(!cw)return;sc.__xok=1;clearTimeout(TTX.fix);TTX.fix=setTimeout(ttXFix,450);")
sub("function ttXSync(){", """function ttXFix(){
  var sc=document.getElementById('ttScroll'),g=sc&&sc.querySelector('.ttg.ttw');if(!g)return;
  if(S.drag||(typeof DR!=='undefined'&&DR)||(typeof TTS!=='undefined'&&TTS)||TTX.anim)return;
  var cw=ttColW(sc);if(!cw)return;var want=Math.round(diffDays(g.getAttribute('data-from'),S.ttStart||today())*cw);
  if(Math.abs(sc.scrollLeft-want)>2){sc.scrollLeft=want;sc.__lx=sc.scrollLeft;}
}
function ttXSync(){""")
