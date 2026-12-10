# ---------------------------------------------------------------- v116: 메시지에서 사진 여러 장 한꺼번에(최대 10장). 고르기 칸 multiple, 대화(c:) 첨부는 S.att[key]=첫 장, S.attX[key]=나머지. 보낼 때 첫 장은 글과 함께, 나머지는 사진만 차례로 한 장씩 메시지
sub('<input type="file" id="filePick" accept="image/*" tabindex="-1" aria-hidden="true">', '<input type="file" id="filePick" accept="image/*" multiple tabindex="-1" aria-hidden="true">')
sub("""  var f=filePick.files&&filePick.files[0],key=S.pickFor;S.pickFor=null;
  if(!f||!key)return;
  compress(f).then(function(d){S.att[key]=d;render();}).catch(function(){flash('사진을 처리하지 못했습니다. 다른 사진으로 다시 시도해 주세요.');});""",
"""  var fl=filePick.files?Array.prototype.slice.call(filePick.files):[],key=S.pickFor;S.pickFor=null;
  if(!fl.length||!key)return;
  var many=key.indexOf('c:')===0,MAXP=10;
  if(!many)fl=fl.slice(0,1);
  else{var have=(S.att[key]?1:0)+(S.attX[key]||[]).length;if(have+fl.length>MAXP){flash('사진은 한 번에 '+MAXP+'장까지 보낼 수 있습니다.');fl=fl.slice(0,Math.max(0,MAXP-have));}}
  var out=[];
  fl.reduce(function(pr,f){return pr.then(function(){return compress(f).then(function(d){out.push(d);}).catch(function(){});});},Promise.resolve()).then(function(){
    if(!out.length){flash('사진을 처리하지 못했습니다. 다른 사진으로 다시 시도해 주세요.');return;}
    if(!many){S.att[key]=out[0];render();return;}
    var all=(S.att[key]?[S.att[key]]:[]).concat(S.attX[key]||[],out);S.att[key]=all[0];S.attX[key]=all.slice(1);render();
  });""")
sub("""function attach(key){
  var d=S.att[key];
  if(!d)return '';""", """function attach(key){
  var d=S.att[key];
  if(!d)return '';
  var xs=S.attX[key]||[];
  if(xs.length){var all=[d].concat(xs);return '<div class="thumb thumbs"><div class="thl">'+all.map(function(u,i){return '<span class="thi"><img src="'+esc(u)+'" alt="첨부할 사진 '+(i+1)+'"><button class="thx" data-act="att-one" data-for="'+esc(key)+'" data-v="'+i+'" aria-label="'+(i+1)+'번째 사진 빼기">×</button></span>';}).join('')+'</div><span class="hint">사진 '+all.length+'장을 보냅니다.</span><button class="del" data-act="att-del" data-for="'+esc(key)+'">모두 빼기</button></div>';}""")
sub("    case 'att-del':delete S.att[el.getAttribute('data-for')];break;",
    """    case 'att-del':delete S.att[el.getAttribute('data-for')];delete S.attX[el.getAttribute('data-for')];break;
    case 'att-one':{var ak1=el.getAttribute('data-for'),ai=+el.getAttribute('data-v'),al=(S.att[ak1]?[S.att[ak1]]:[]).concat(S.attX[ak1]||[]);al.splice(ai,1);if(al.length){S.att[ak1]=al[0];S.attX[ak1]=al.slice(1);}else{delete S.att[ak1];delete S.attX[ak1];}break;}""")
sub("""        putPic(mid,mpic).then(function(){S.busyMsg=false;mdoc.at=Date.now();save('msgs/'+mid,mdoc);S.draft['msg:'+id]='';delete S.att[ak];S.sync=true;render();})""",
"""        var mrest=(S.attX[ak]||[]).slice();
        putPic(mid,mpic).then(function(){mdoc.at=Date.now();save('msgs/'+mid,mdoc);S.draft['msg:'+id]='';delete S.att[ak];delete S.attX[ak];S.sync=true;render();
          return mrest.reduce(function(pr,pd){return pr.then(function(){var xid=rid('x');return putPic(xid,pd).then(function(){save('msgs/'+xid,{from:Vm.me,to:id,text:'',pic:true,at:Date.now()});render();});});},Promise.resolve());})
          .then(function(){S.busyMsg=false;render();})""")
sub("loaded:{},pics:{},att:{},", "loaded:{},pics:{},att:{},attX:{},")
sub("</style>", """.thumb.thumbs{flex-wrap:wrap;align-items:center;gap:8px}
.thumbs .thl{display:flex;gap:6px;overflow-x:auto;max-width:100%;flex:1 1 100%;padding:2px 0;scrollbar-width:none}
.thumbs .thl::-webkit-scrollbar{display:none}
.thumbs .thi{position:relative;flex:none}
.thumbs .thi img{width:64px;height:64px;object-fit:cover;border-radius:10px;display:block}
.thumbs .thx{position:absolute;top:-4px;right:-4px;width:24px;height:24px;border-radius:50%;border:0;background:rgba(0,0,0,.65);color:#fff;font-size:15px;line-height:24px;padding:0;cursor:pointer}
.thumbs .hint{flex:1}
</style>""")
