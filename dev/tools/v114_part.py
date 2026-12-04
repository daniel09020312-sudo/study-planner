# ---------------------------------------------------------------- v114: 한글 입력 중 엔터(아이폰·아이패드·맥 Safari는 조합 중 엔터를 isComposing/keyCode 229로 한 번만 보냄)도 data-enter 동작으로.
# 조합 엔터면 t.__entPend, compositionend(40ms)·keyup(20ms)·늦어도 300ms 뒤에 한 번 실행(entFire). 그 사이 보통 엔터가 오면 그것만.
sub("  if(e.key!=='Enter'||e.isComposing||e.keyCode===229)return;\n  var t=e.target,a=t.getAttribute&&t.getAttribute('data-enter');",
    """  if(e.key==='Enter'&&(e.isComposing||e.keyCode===229)){var tc=e.target;if(tc&&tc.getAttribute&&tc.getAttribute('data-enter')&&tc.tagName!=='TEXTAREA'){e.preventDefault();tc.__entPend=Date.now();setTimeout(function(){entFire(tc);},300);}return;}
  if(e.key!=='Enter')return;
  var t=e.target,a=t.getAttribute&&t.getAttribute('data-enter');
  if(t&&t.__entPend)t.__entPend=0;""")
sub("document.addEventListener('input',function(e){", """function entFire(t){
  if(!t||!t.__entPend)return;t.__entPend=0;var a=t.getAttribute('data-enter');if(!a||!document.body.contains(t))return;
  var k=t.getAttribute('data-draft');if(k)S.draft[k]=t.value;var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};act(a,t);
}
document.addEventListener('compositionend',function(e){var t=e.target;if(t&&t.__entPend)setTimeout(function(){entFire(t);},40);});
document.addEventListener('keyup',function(e){var t=e.target;if(e.key==='Enter'&&t&&t.__entPend)setTimeout(function(){entFire(t);},20);});
document.addEventListener('input',function(e){""")
# 게시판 댓글 칸: 자판의 엔터를 '보내기'로
sub("data-enter=\"reply\" data-id=\"'+esc(q.id)+'\" maxlength=\"500\"", "data-enter=\"reply\" enterkeyhint=\"send\" data-id=\"'+esc(q.id)+'\" maxlength=\"500\"")
