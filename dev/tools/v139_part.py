# ---------------------------------------------------------------- v139: 아날로그 초침은 숫자로 보이는 초와 똑같이(예전엔 소수 초까지 돌고, 남은 시간 보기에서는 지난 초를 가리켰음)
sub("s:f&&f.idle?0:(((o.e||0)/1000)%60*6).toFixed(2)};}", "s:f&&f.idle?0:faceSec(o)*6};}\nfunction faceSec(o){return (o.mode==='sw'?Math.floor((o.e||0)/1000):Math.max(0,Math.ceil((o.left||0)/1000)))%60;}")
# 부채꼴이 눈금과 숫자를 가리지 않게 맨 아래로
sub("""<g class="pt">'+AN_TICKS+'</g>'+AN_NUMS+'<g'+pa+' data-k="an"><path class="ans" d="'+piePath(f.pie)+'"/>""", """<g'+pa+' data-k="an"><path class="ans" d="'+piePath(f.pie)+'"/><g class="pt">'+AN_TICKS+'</g>'+AN_NUMS+'""")
# 1초마다 하던 것을 내 타이머의 초가 바뀌는 순간에 맞춰서(숫자가 늦거나 한 초를 건너뛰지 않게)
sub("setInterval(tick,1000);", """(function(){
  function go(){var d=1000;try{tick();}finally{try{var L=V0&&V0.me&&V0.live[V0.me];if(L&&L.start&&!L.ps){d=1000-((Date.now()-L.start)%1000+1000)%1000+12;if(d<150)d+=1000;}}catch(e){}setTimeout(go,d);}}
  setTimeout(go,1000);
})();""")
