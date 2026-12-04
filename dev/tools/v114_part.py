# ---------------------------------------------------------------- v114: 한글 입력 중 엔터(아이폰·맥 Safari는 조합 중 엔터를 keyCode 229 한 번만 보냄)도 data-enter 동작으로. 조합이 끝나면(compositionend) 실행, 그 사이 보통 엔터가 오면 한 번만
sub("  if(e.key!=='Enter'||e.isComposing||e.keyCode===229)return;\n  var t=e.target,a=t.getAttribute&&t.getAttribute('data-enter');",
    """  if(e.key==='Enter'&&(e.isComposing||e.keyCode===229)){var tc=e.target;if(tc&&tc.getAttribute&&tc.getAttribute('data-enter')&&tc.tagName!=='TEXTAREA'){e.preventDefault();tc.__entPend=Date.now();}return;}
  if(e.key!=='Enter')return;
  var t=e.target,a=t.getAttribute&&t.getAttribute('data-enter');
  if(t&&t.__entPend)t.__entPend=0;""")
sub("document.addEventListener('input',function(e){", """document.addEventListener('compositionend',function(e){
  var t=e.target;if(!t||!t.__entPend||Date.now()-t.__entPend>1500)return;
  setTimeout(function(){if(!t.__entPend)return;t.__entPend=0;var a=t.getAttribute('data-enter');if(!a||!document.body.contains(t))return;var k=t.getAttribute('data-draft');if(k)S.draft[k]=t.value;var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};act(a,t);},40);
});
document.addEventListener('input',function(e){""")
