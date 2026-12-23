# ---------------------------------------------------------------- v125: 타이머 분은 실제로 흐른 날에 적음 (src/v125.js)
sub("  if(mins>0){editDay(today(),function(d){d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+mins);hhAdd(d,L.sid,mins);});cm+=mins;var td0=today();n.cd=obj(n.cd);n.cd[td0]=(+n.cd[td0]||0)+mins;}",
    "  if(mins>0){n.cd=obj(n.cd);flushParts(L,now,mins).forEach(function(p){editDay(p.d,function(d){d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+p.m);hhAddAt(d,L.sid,p.m,p.end);});n.cd[p.d]=(+n.cd[p.d]||0)+p.m;});cm+=mins;}")
sub("  editDay(today(),function(d){d.sx=obj(d.sx);var v=(+d.sx[L.sid]||0)+r;if(v>=60){v-=60;d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+1);hhAdd(d,L.sid,1);}",
    "  var tdS=liveDay(L,now),enS=liveWall(L,now).w1;editDay(tdS,function(d){d.sx=obj(d.sx);var v=(+d.sx[L.sid]||0)+r;if(v>=60){v-=60;d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+1);hhAddAt(d,L.sid,1,enS);}")
sub("td1=today();if(pend>0)cd[td1]=(+cd[td1]||0)+pend;", "td1=today();if(pend>0)flushParts(L,Date.now(),pend).forEach(function(p){cd[p.d]=(+cd[p.d]||0)+p.m;});")
sub("function ttEnter(){", open(BASE + '/src/v125.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
