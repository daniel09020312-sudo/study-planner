# ---------------------------------------------------------------- v140: 자습 칸도 어디를 누르거나 끌어도 되게
# v119에서는 이름표만 눌려서 고르기·옮기기·지우기가 어려웠다. 이제 칸 전체가 눌리고(고정 일정 창), 끌린다.
# 할 일은 그 창의 '이 시간에 할 일 넣기'로, 칩을 고른 채 자습 칸을 누르면 바로 그 시간에 놓인다.
sub(".ttb.fx.ttbg{filter:opacity(.5);z-index:0;pointer-events:none;border-style:dashed}\n.ttb.fx.ttbg .tbt,.ttb.fx.ttbg .tbr{pointer-events:auto;align-self:flex-start}",
    ".ttb.fx.ttbg{filter:opacity(.5);z-index:0;border-style:dashed}\n.ttb.fx.ttbg.press,.ttb.fx.ttbg.resizing{filter:opacity(.85)}")
sub("""    case 'tt-open':{var tk=el.getAttribute('data-k');S.ttSel={k:tk,d:el.getAttribute('data-d'),id:id};""",
"""    case 'tt-open':{var tk=el.getAttribute('data-k'),tbc=el.classList.contains('ttbg')?el.closest('.ttcol'):null,tbm=tbc?ttSlotMin(tbc):null;
      if(tbc&&S.ttPick&&!ttLocked()&&(!tbc.classList.contains('ro')||S.ttPick.d===tbc.getAttribute('data-d'))){var pk2=S.ttPick;S.ttPick=null;ttCommit('q',pk2.d,pk2.id,tbm,tbm+60,tbc.getAttribute('data-d'));return;}
      S.ttSel={k:tk,d:el.getAttribute('data-d'),id:id,m:tbc&&!tbc.classList.contains('ro')?tbm:null};""")
sub("    case 'tt-put':{", """    case 'ttf-slot':{if(!S.ttSel||S.ttSel.m==null||ttLocked())break;S.ttSlot={d:S.ttSel.d,m:S.ttSel.m};S.draft.ttXT='';S.ttXDur=60;S.ttXK='etc';openModal('ttslot',null);return;}
    case 'tt-put':{""")
sub("function modalTTF(V){", """function ttSlotMin(col){
  var r0=+col.getAttribute('data-r0'),r1=+col.getAttribute('data-r1'),hh=+col.getAttribute('data-hh'),rc=col.getBoundingClientRect();
  return Math.max(r0,Math.min(r1-60,Math.floor((r0+((S.pt?S.pt.y:rc.top)-rc.top)*60/hh)/30)*30));
}
function modalTTF(V){""")
sub("""  if(x.k==='school'){var sl0=schLine(V,d);b+=""", """  if(x.k==='self'&&!x.off&&!ro&&S.ttSel.m!=null)b+='<div class="row" style="margin-top:12px"><button class="btn" data-act="ttf-slot">'+fmtHM(S.ttSel.m)+'에 할 일 넣기</button></div>';
  if(x.k==='school'){var sl0=schLine(V,d);b+=""")
sub("(ttLocked()&&modeOf(d)!=='view'?'<p class=\"hint ttlkh\">", "(ttLocked()?'<p class=\"hint ttlkh\">")
# 할 일이 자습 칸을 다 덮었을 때: 할 일 창에서 뒤의 자습 일정을 연다
sub("  if(!ttLocked())b+=spHtml(V,d,g);\n", """  if(!ttLocked())b+=spHtml(V,d,g);
  if(on)fixedOn(V,d).forEach(function(x){if(x.k==='self'&&x.s<e&&x.e>s)b+='<div class="row" style="margin-top:12px"><button class="btn small" data-act="tt-open" data-k="f" data-d="'+d+'" data-id="'+esc(x.id)+'">뒤의 자습 일정 열기: '+esc(x.t||TTK[x.k])+' '+fmtHM(x.s)+'~'+fmtHM(x.e)+'</button></div>';});
""")
# '이 날만 일정'은 다른 날로도 끌어 옮김(매주 일정은 예전처럼 같은 날 안에서만)
sub("""(b.moved?' moved':'')+''+(per.length?' hasp':'')+'" id=""", """(b.moved?' moved':'')+''+(per.length?' hasp':'')+'"'+(b.one?' data-one="1"':'')+' id=""")
sub("(DR.kind==='f'&&col.getAttribute('data-d')!==DR.d)", "(DR.kind==='f'&&!DR.src.hasAttribute('data-one')&&col.getAttribute('data-d')!==DR.d)")
sub("    var sn=snap(['progress/'+V.me]);\n    editTT(function(T){if(b.one)", """    var sn=snap(['progress/'+V.me]);
    if(b.one&&to&&to!==from){
      if(to<today()){flash('지난 날로는 옮길 수 없습니다.');render();return;}
      editTT(function(T){
        var it=arr(T.x[from]).filter(function(x){return x.id===id;})[0],a=arr(T.x[to]);if(!it)return;
        it=Object.assign({},it,{s:s,e:e});if(a.some(function(x){return x.id===id;}))it.id=rid('x');
        T.x[from]=arr(T.x[from]).filter(function(x){return x.id!==id;});T.x[to]=a.concat([it]);
      });
      flash(jos(b.t||TTK[b.k],'을','를')+' '+shortDate(to)+' '+DOW[pd(to).getDay()]+'요일 '+fmtHM(s)+'에 옮겨 놓았습니다.',sn);render();return;
    }
    editTT(function(T){if(b.one)""")
