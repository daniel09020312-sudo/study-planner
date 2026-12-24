# ---------------------------------------------------------------- v137: 노동요 지우기 단추를 곡 줄에 바로(예전엔 댓글 칸을 펼쳐야 나왔고 내가 올린 곡만). 방장은 누구 곡이든. 되돌리기 가능, 듣던 곡이면 플레이어도 닫음
sub("""태그 고치기</button><button class="del" data-act="song-del" data-id="'+esc(x.id)+'">'+(S.confirm==='song:'+x.id?'한 번 더':'곡 삭제')+'</button>':'')""", """태그 고치기</button>':'')""")
sub("""+SG_ICON.cmt+'<span>'+cs.length+'</span></button>';\n""", """+SG_ICON.cmt+'<span>'+cs.length+'</span></button>';
    if(x.mid===V.me||adminId(V)===V.me)h+='<button class="sgd'+(S.confirm==='song:'+x.id?' sure':'')+'" data-act="song-del" data-id="'+esc(x.id)+'" aria-label="'+esc(x.title)+' 지우기">'+(S.confirm==='song:'+x.id?'지울까요?':SG_ICON.del)+'</button>';\n""")
sub("""  cmt:'<svg viewBox""", """  del:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M10 7V4.5h4V7M7 7l1 12.5h8L17 7M10.2 10.5v5.5M13.8 10.5v5.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  cmt:'<svg viewBox""")
sub("""{if(need())save('songs/'+id,null);}else S.confirm='song:'+id;break;""", """{if(need())songDel(id);}else S.confirm='song:'+id;break;""")
sub("function ttEnter(){", """function songDel(id){
  var V=view(),x=V.songs[id];if(!x||!(x.mid===V.me||adminId(V)===V.me))return;
  var sn=snap(['songs/'+id]);
  if(S.songPlay===id)S.songPlay=null;if(S.songOpen===id)S.songOpen=null;
  if(V.me&&obj(obj(V.progress[V.me]).now).id===id)editProg(function(p){delete p.now;});
  save('songs/'+id,null);flash('노동요 '+cut(x.title,20)+' 지웠습니다.',sn);
}
function ttEnter(){""")
sub("</style>", """#c-songs .sgd{display:inline-flex;align-items:center;justify-content:center;min-width:44px;height:36px;padding:0 8px;border:0;border-radius:10px;background:none;color:var(--ink-3);font:inherit;font-size:12.5px;font-weight:600;white-space:nowrap;cursor:pointer}
#c-songs .sgd svg{width:17px;height:17px}
#c-songs .sgd.sure{color:#d23b3b;background:color-mix(in srgb,#d23b3b 12%,transparent)}
</style>""")
