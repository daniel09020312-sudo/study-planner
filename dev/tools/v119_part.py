# ---------------------------------------------------------------- v119: 자습 칸은 연하게, 그 위에 할 일
# 시간표의 '자습'(k self) 고정 일정은 칸을 나누지 않고 칸 전체 폭에 연하게 깔린다(뒤 배경).
# 그 시간에 할 일을 놓으면 자습 위에 겹쳐 보인다. 자습 칸의 빈 곳을 누르거나 끌어 놓으면 아래 시간 칸으로 간다
# (이름표·길이 손잡이만 자습 칸을 누르고 끈다). 빈 시간 채우기도 자습 시간을 비어 있는 것으로 본다.
sub("    var items=c.fx.map(function(b){return {k:'f',b:b,s:b.s,e:b.e};}).concat(c.sc.map(function(x){return {k:'sc',x:x,s:x.s,e:x.e};})).concat(c.pl.map(function(g){return {k:'g',g:g,s:+g.ts,e:+g.te};}));\n    ttLanes(items);",
    "    var items=c.fx.map(function(b){return {k:'f',b:b,s:b.s,e:b.e};}).concat(c.sc.map(function(x){return {k:'sc',x:x,s:x.s,e:x.e};})).concat(c.pl.map(function(g){return {k:'g',g:g,s:+g.ts,e:+g.te};}));\n    var bgs=items.filter(function(it){return it.k==='f'&&it.b.k==='self';});items=items.filter(function(it){return !(it.k==='f'&&it.b.k==='self');});\n    ttLanes(items);bgs.forEach(function(it){it.lane=0;it.lanes=1;it.bg=1;});items=bgs.concat(items);")
sub("h+='<div class=\"ttb fx k-'+b.k+cls+", "h+='<div class=\"ttb fx k-'+b.k+(it.bg?' ttbg':'')+cls+")
sub("var busy=fixedOn(V,d).map(function(b){return [b.s,b.e];})", "var busy=fixedOn(V,d).filter(function(b){return b.k!=='self';}).map(function(b){return [b.s,b.e];})")
sub("</style>", """.ttb.fx.ttbg{filter:opacity(.5);z-index:0;pointer-events:none;border-style:dashed}
.ttb.fx.ttbg .tbt,.ttb.fx.ttbg .tbr{pointer-events:auto;align-self:flex-start}
.ttb.fx.ttbg:hover,.ttb.fx.ttbg:focus-visible{filter:opacity(.75)}
.ttcol .ttb.td{z-index:1}
.ttb.ttghost.ttbg{z-index:80;filter:none}
</style>""")
