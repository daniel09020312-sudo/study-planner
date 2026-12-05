# ---------------------------------------------------------------- v115: 게시판 댓글 안 보내지던 것 대비. 글은 입력 칸에서 직접 읽고(S.draft가 비어도), 비었으면 안내. 누름 처리에서 오류가 나면 위에 오류 안내. 끌기 표시(S.drag)가 끌기 없이 남아 화면이 멈추면 풀기
sub("    case 'reply':{\n      var rk='r:'+id,rt=String(S.draft['rep:'+id]||'').trim(),rp=S.att[rk];\n      if(!rt&&!rp)break;",
    """    case 'reply':{
      var rk='r:'+id,rt=String(S.draft['rep:'+id]||'').trim(),rp=S.att[rk];
      if(!rt){var rin=document.querySelector('[data-draft="rep:'+String(id).replace(/"/g,'')+'"]');if(rin){rt=String(rin.value||'').trim();S.draft['rep:'+id]=rin.value;}}
      if(!rt&&!rp){flash('댓글 내용을 적어 주세요.');break;}""")
sub("  else{var r=el.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top+r.height/2};}\n  act(el.getAttribute('data-act'),el);",
    "  else{var r=el.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top+r.height/2};}\n  actSafe(el.getAttribute('data-act'),el);")
sub("  var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};\n  act(a,t);\n});", "  var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};\n  actSafe(a,t);\n});")
sub("var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};act(a,t);\n}", "var r=t.getBoundingClientRect();S.pt={x:r.left+r.width/2,y:r.top};actSafe(a,t);\n}")
sub("function entFire(t){", """function actSafe(a,el){
  try{act(a,el);}catch(err){try{console.error('act error',a,err);}catch(x){}S.drag=false;try{flash('오류가 났습니다('+a+'): '+String(err&&err.message||err).slice(0,80));render();}catch(x){}}
}
/* 끌기가 끝났는데 S.drag가 남으면 화면이 다시 그려지지 않으므로 2초마다 확인해 풀기 */
setInterval(function(){if(!S.drag)return;var on=(DR&&DR.on)||(WD&&WD.on)||GD||IBD;if(on){S.dragSeen=0;return;}S.dragSeen=(S.dragSeen||0)+1;if(S.dragSeen>=2){S.drag=false;S.dragSeen=0;try{document.documentElement.classList.remove('ttdragging','wkdragging','gdragging');}catch(e){}render();}},2000);
function entFire(t){""")
