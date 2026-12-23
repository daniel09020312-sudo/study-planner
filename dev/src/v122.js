/* ---------- v122: 개인용 방 상점은 잉크 없이 모두 열림. 개인용 방에서 못 쓰는 것(이모티콘 팩: 메시지 없음, 칭호 장식: 배지 칭호 없음)은 뺌 ---------- */
var SOLO_SHOP_OUT=['stk','ttag'];
function soloShopIn(it){return !!it&&SOLO_SHOP_OUT.indexOf(it.cat)<0;}
(function(){
  var own0=shopOwns,shown0=shopShown,shop0=modalShop;
  shopOwns=function(V,id){if(isSolo(V)){var it=shopItem(id);if(soloShopIn(it))return true;}return own0.apply(this,arguments);};
  shopShown=function(V,id){if(isSolo(V)&&soloShopIn(shopItem(id)))return true;return shown0.apply(this,arguments);};
  modalShop=function(V){
    if(!isSolo(V))return shop0.apply(this,arguments);
    var cats=SHOP_CATS.filter(function(x){return SOLO_SHOP_OUT.indexOf(x[0])<0;}),ids=cats.map(function(x){return x[0];});
    var cat=ids.indexOf(S.shopCat)>=0?S.shopCat:'look',items=shopItems().filter(function(x){return x.cat===cat;}),ink={bal:Infinity,unl:true};
    var b='<p class="hint shsolo">개인용 방이라 잉크 없이 모두 쓸 수 있습니다. 고르면 바로 바뀝니다.</p>';
    b+='<div class="seg mini shcats" style="--i:'+ids.indexOf(cat)+';--n:'+cats.length+'" role="group" aria-label="상품 종류">'+cats.map(function(x){return '<button data-act="shop-cat" data-v="'+x[0]+'" aria-pressed="'+(cat===x[0]?'true':'false')+'">'+x[1]+'</button>';}).join('')+'</div>';
    if(cat==='ring')b+='<p class="hint shdeco">내 이름 동그라미에 두르는 테두리입니다.</p>';
    b+='<div class="shgrid" id="shg-'+cat+'">';
    items.forEach(function(it){
      var foc=S.shopFocus===it.id;
      b+='<div class="shi own'+(foc?' foc':'')+'" id="shi-'+esc(it.id.replace(':','-'))+'">'+shopPrev(it)+'<div class="shn"><b>'+esc(it.name)+'</b><small>'+esc(it.hid?String(it.desc).replace(/^히든 ?/,'')||hidCatName(it.cat):it.desc)+'</small></div><div class="sha">'+shopBtn(V,it,ink)+'</div></div>';
    });
    b+='</div><p class="hint" style="margin-top:14px">모양만 바뀌고 기록은 그대로입니다. 고른 모양은 이 기기에 저장됩니다.</p>';
    return dlg('wide',{id:'shop',t:'상점'},b);
  };
})();
