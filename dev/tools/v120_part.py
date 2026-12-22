# ---------------------------------------------------------------- v120: 시간표 옆으로 이어지는 스크롤 (src/v120.js)
sub("function ttEnter(){", open(BASE + '/src/v120.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
sub("  var cols=days.map(function(d){", "  var win=ttWin(days,n);\n  var cols=win.d.map(function(d){")
sub("if(!c.ro&&!c.lk&&c.d>=t)fillable+=c.un.length;", "if(!c.ro&&!c.lk&&c.d>=t&&days.indexOf(c.d)>=0)fillable+=c.un.length;")
sub("'\" id=\"vb-tt-'+days[0]+'-'+n+'\"", "'\" id=\"vb-tt-'+win.k+'-'+n+'\"")
sub("<div class=\"ttg n'+n+'\" style=\"--n:'+n+';--hh:'+HH+'px\">", "<div class=\"ttg ttw n'+n+'\" data-from=\"'+win.d[0]+'\" style=\"--n:'+n+';--m:'+win.d.length+';--hh:'+HH+'px\">")
sub("tsc.scrollTop=tv==='auto'?(+tsc.getAttribute('data-auto')||0):tv;}}", "tsc.scrollTop=tv==='auto'?(+tsc.getAttribute('data-auto')||0):tv;}}\n  try{ttXApply();}catch(e){}")
sub("</style>", """.ttscroll{container-type:inline-size;scroll-snap-type:x mandatory;scroll-padding-left:46px}
.ttg.ttw{grid-template-columns:46px repeat(var(--m),var(--cw));min-width:0;width:max-content}
.ttg.ttw.n1{--cw:calc(100cqw - 46px)}
.ttg.ttw.n3{--cw:max(92px,calc((100cqw - 46px) / 3))}
.ttg.ttw.n7{--cw:max(90px,calc((100cqw - 46px) / 7))}
.ttg.ttw .tth{scroll-snap-align:start}
.ttg.ttw .tthc{left:0;z-index:9}
.ttg.ttw .ttax{z-index:8}
</style>""")
