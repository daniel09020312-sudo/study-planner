# ---------------------------------------------------------------- v127: 과목별 공부 시각 구간 기록과 리포트 칸 (src/v127.js, v127.css)
sub("  if(d.sx)r0.sx=obj(d.sx);", "  if(d.sx)r0.sx=obj(d.sx);\n  if(d.tl)r0.tl=obj(d.tl);")
sub("editDay(p.d,function(d){d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+p.m);hhAddAt(d,L.sid,p.m,p.end);});",
    "editDay(p.d,function(d){d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+p.m);hhAddAt(d,L.sid,p.m,p.end);tlAdd(d,L.sid,p.end-p.m*60000,p.end);});")
sub("+reportTimes(V,Wk,me)+", "+reportTimes(V,Wk,me)+reportTl(V,Wk)+")
sub("function ttEnter(){", open(BASE + '/src/v127.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
sub("</style>", open(BASE + '/src/v127.css', encoding='utf-8').read() + "</style>")
