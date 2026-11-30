# ---------------------------------------------------------------- v112: 할 것 묶음 이름 바꾸기(progress.<나>.gapn={p<번호>:이름}, 12자까지, 비우면 '할 것 N')
sub("<span>표시할 묶음</span>';", "<span>표시할 묶음</span><button class=\"linkbtn gapgren\" data-act=\"ga-pgren\" aria-expanded=\"'+(G.ren?'true':'false')+'\">'+(G.ren?'닫기':'이름 바꾸기')+'</button>';")
sub("function gaPg(v){", """function gaPgName(V,n){var m=obj(obj(V.progress[V.me]).gapn)['p'+n];return m?String(m):'할 것 '+n;}
function gaPg(v){""")
sub("'\">할 것 '+i+(n[i]?' <b>'+n[i]+'</b>':'')+'</button>';", "'\">'+esc(gaPgName(V,i))+(n[i]?' <b>'+n[i]+'</b>':'')+'</button>';")
sub("  return h+'</div>';\n}\nvar GA_PCX", """  h+='</div>';
  if(G.ren)h+='<div class="gapgin" style="--pc:'+GA_PC[cur]+'"><i aria-hidden="true"></i><input type="text" id="gaPgName" data-draft="gaPgName" data-enter="ga-pgsave" maxlength="12" placeholder="할 것 '+cur+'" aria-label="묶음 이름"><button class="btn small primary" data-act="ga-pgsave">저장</button></div>';
  return h;
}
var GA_PCX""")
sub("esc(pk?'할 것 '+pk:", "esc(pk?gaPgName(V,pk):")
sub("(pn?'할 것 '+pn:'할 것')+'</button>';", "(pn?esc(cut(gaPgName(V,pn),8)):'할 것')+'</button>';")
sub("    case 'ga-pg':if(S.ga)S.ga.pg=+el.getAttribute('data-v')||1;break;", """    case 'ga-pg':if(S.ga){S.ga.pg=+el.getAttribute('data-v')||1;if(S.ga.ren){var Vr=view();S.draft.gaPgName=obj(obj(Vr.progress[Vr.me]).gapn)['p'+S.ga.pg]||'';}}break;
    case 'ga-pgren':if(S.ga){S.ga.ren=!S.ga.ren;if(S.ga.ren){var Vr2=view(),pr=gaPg(S.ga.pg)||1;S.draft.gaPgName=obj(obj(Vr2.progress[Vr2.me]).gapn)['p'+pr]||'';S.focusAfter='gaPgName';}}break;
    case 'ga-pgsave':{if(!S.ga||!need())break;var pn2=gaPg(S.ga.pg)||1,nm=String(S.draft.gaPgName||'').replace(/\\s+/g,' ').trim().slice(0,12);editProg(function(p){p.gapn=obj(p.gapn);if(nm)p.gapn['p'+pn2]=nm;else delete p.gapn['p'+pn2];});S.ga.ren=false;flash(nm?'묶음 이름을 \\''+nm+'\\'(으)로 바꿨습니다.':'묶음 이름을 처음대로 되돌렸습니다.');break;}""")
sub("</style>", """.gapgren{flex:none;font-size:12px;white-space:nowrap;margin-left:2px}
.gapgin{display:flex;gap:6px;align-items:center;margin:-2px 0 10px}
.gapgin i{width:12px;height:12px;border-radius:50%;background:var(--pc);flex:none}
.gapgin input{flex:1;min-width:0}
</style>""")
