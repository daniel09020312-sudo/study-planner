# ---------------------------------------------------------------- v113: 할 것 묶음 따로 보기(S.ga.fo): 고른 묶음만 진하게, 나머지 줄은 연하게(자리 그대로)
sub("<span>표시할 묶음</span><button class=\"linkbtn gapgren\"", "<span>표시할 묶음</span><button class=\"chip gafo\" data-act=\"ga-fo\" aria-pressed=\"'+(G.fo?'true':'false')+'\" style=\"--pc:'+GA_PC[cur]+'\">'+(G.fo?'모두 보기':'이 묶음만 보기')+'</button><button class=\"linkbtn gapgren\"")
sub("        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(pn?' gapd':'')", "        b+='<li class=\"ibrow garow'+(g.done?' done':'')+(pn?' gapd':'')+(G.fo&&!G.hid&&pn!==(gaPg(G.pg)||1)?' gadim':'')")
sub("    case 'ga-pgren':", "    case 'ga-fo':if(S.ga)S.ga.fo=!S.ga.fo;break;\n    case 'ga-pgren':")
sub("</style>", """.garow.gadim{opacity:.28;filter:saturate(.4);transition:opacity .2s}
.garow.gadim:hover,.garow.gadim:focus-within{opacity:.6}
.gafo{flex:none;white-space:nowrap}
.gafo[aria-pressed="true"]{background:var(--pc);border-color:var(--pc);color:#fff}
</style>""")
