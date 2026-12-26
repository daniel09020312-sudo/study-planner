# ---------------------------------------------------------------- v141: 고정 일정 하나씩 다른 날에 복사
sub("function ttEnter(){", open(BASE + '/src/v141.js', encoding='utf-8').read() + "function ttEnter(){")
sub("  if(x.k==='school'){var sl0=schLine(V,d);b+=", "  b+=cpHtml(V,d,x);\n  if(x.k==='school'){var sl0=schLine(V,d);b+=")
sub("    case 'ttf-slot':{", "    case 'ttf-cp':cpGo(el.getAttribute('data-v'));break;\n    case 'ttf-slot':{")
# 하루짜리 일정도 과목 여러 개를 읽음(복사한 학원)
sub("out.push({id:b.id,k:TTK[b.k]?b.k:'etc',t:String(b.t||''),sid:b.sid||'',s:+b.s,e:+b.e,one:true});", "out.push({id:b.id,k:TTK[b.k]?b.k:'etc',t:String(b.t||''),sid:b.sid||'',sids:b.sids||'',s:+b.s,e:+b.e,one:true});")
