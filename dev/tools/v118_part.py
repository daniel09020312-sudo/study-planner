# ---------------------------------------------------------------- v118: 초 단위 기록, 목표 시간 분·초
# 타이머가 끝날 때 1분이 안 되는 남은 초를 day.sx={과목:초}에 더하고 60초가 차면 1분으로 넘긴다.
# 목표 시간 L.g/S.goal은 분(소수 가능, 25.5 = 25분 30초). 10초 ~ 300분.
sub("  if(d.ord)r0.ord=1;\n  return r0;", "  if(d.ord)r0.ord=1;\n  if(d.sx)r0.sx=obj(d.sx);\n  return r0;")
sub("function clampN(v,lo,hi,d){", """function goalClamp(v,d){v=+v;if(!(v>0))return d==null?60:d;v=Math.round(v*60)/60;return Math.max(1/6,Math.min(300,v));}
function fmtGoal(m){var t=Math.max(0,Math.round((+m||0)*60)),h=Math.floor(t/3600),mm=Math.floor(t%3600/60),ss=t%60,r=[];if(h)r.push(h+'시간');if(mm)r.push(mm+'분');if(ss||!r.length)r.push(ss+'초');return r.join(' ');}
function fmtSec(t){t=Math.max(0,Math.round(+t||0));var h=Math.floor(t/3600),mm=Math.floor(t%3600/60),ss=t%60,r=[];if(h)r.push(h+'시간');if(mm)r.push(mm+'분');if(ss||!r.length)r.push(ss+'초');return r.join(' ');}
function secTail(L,now){
  var r=Math.floor(lv(L,now).focus/1000)%60;if(!(r>0)||!L.sid)return;
  editDay(today(),function(d){d.sx=obj(d.sx);var v=(+d.sx[L.sid]||0)+r;if(v>=60){v-=60;d.mins[L.sid]=Math.min(1200,(+d.mins[L.sid]||0)+1);hhAdd(d,L.sid,1);}if(v)d.sx[L.sid]=v;else delete d.sx[L.sid];if(!Object.keys(d.sx).length)delete d.sx;});
}
function goalFromDraft(){var m=S.draft.goalM,s=S.draft.goalS;if(m==null&&s==null)return;var g=goalClamp((+(m==null?Math.floor(S.goal):m)||0)+(+(s==null?Math.round(S.goal*60)%60:s)||0)/60,S.goal);S.goal=g;S.goalCustom=true;lsSet('gbb_goal',String(g));delete S.draft.goalM;delete S.draft.goalS;}
function clampN(v,lo,hi,d){""")
sub("S.goal=clampN(lsGet('gbb_goal'),10,240,60);", "S.goal=goalClamp(lsGet('gbb_goal'),60);")
# 목표 시간 표시
sub("f.top='목표 '+fmtMins(L.g);", "f.top='목표 '+fmtGoal(L.g);")
sub("top:'목표 '+fmtMins(g),", "top:'목표 '+fmtGoal(g),")
sub("artist=o.over?'목표 '+fmtMins(+L.g)+' 채움':'목표 '+fmtMins(+L.g)+' · '", "artist=o.over?'목표 '+fmtGoal(+L.g)+' 채움':'목표 '+fmtGoal(+L.g)+' · '")
sub("flash('목표한 '+fmtMins(L.g)+'을 채웠습니다.", "flash('목표한 '+fmtGoal(L.g)+'을 채웠습니다.")
# 직접 설정: 분·초 칸
i=s.index('    if(gc)h+=\'<div class="trow"><span>목표</span><div class="amt"><button data-act="goal-adj"')
j=s.index('\n',i)
s=s[:i]+"""    if(gc){var gt=Math.round(g*60);h+='<div class="trow"><span>목표</span><div class="amt"><button data-act="goal-adj" data-d="-1" aria-label="1분 줄이기">-1분</button><b>'+fmtGoal(g)+'</b><button data-act="goal-adj" data-d="1" aria-label="1분 늘리기">+1분</button></div></div><div class="trow gms"><span>직접</span><input type="number" inputmode="numeric" min="0" max="300" id="goalM" data-draft="goalM" data-enter="goal-apply" value="'+Math.floor(gt/60)+'" aria-label="목표 분"><span>분</span><input type="number" inputmode="numeric" min="0" max="59" id="goalS" data-draft="goalS" data-enter="goal-apply" value="'+(gt%60)+'" aria-label="목표 초"><span>초</span><button class="btn small" data-act="goal-apply">정하기</button></div>';}"""+s[j:]
sub("case 'goal-set':S.goal=clampN(el.getAttribute('data-v'),10,240,60);", "case 'goal-set':S.goal=goalClamp(el.getAttribute('data-v'),60);")
sub("case 'goal-adj':S.goal=Math.max(10,Math.min(240,S.goal+(+el.getAttribute('data-d')||0)));", "case 'goal-apply':goalFromDraft();break;\n    case 'goal-adj':goalFromDraft();S.goal=goalClamp(S.goal+(+el.getAttribute('data-d')||0),S.goal);")
sub("  else if(S.tmode==='goal'){d.mode='goal';d.g=S.goal;}", "  else if(S.tmode==='goal'){goalFromDraft();d.mode='goal';d.g=S.goal;}")
# 끝날 때 남은 초 기록
sub("flagSession(V,L,Date.now());flushLive(L,Date.now());save('live/'+V.me,null);S.check=null;", "flagSession(V,L,Date.now());secTail(L,Date.now());flushLive(L,Date.now());save('live/'+V.me,null);S.check=null;")
sub("if(now-runStart(L)>MAXRUN){flagSession(V,L,now);flushLive(L,now);", "if(now-runStart(L)>MAXRUN){flagSession(V,L,now);secTail(L,now);flushLive(L,now);")
sub("else if(o.over){flagSession(V,L,now);flushLive(L,now);", "else if(o.over){flagSession(V,L,now);secTail(L,now);flushLive(L,now);")
# 공부방: 오늘 합계와 오늘 기록을 초까지
sub("total=sumMins(day.mins)+sumMins(day.manual);\n  var h='<div class=\"view\" id=\"view-room\">", "total=sumMins(day.mins)+sumMins(day.manual),totS=total*60+sumMins(day.sx);\n  var h='<div class=\"view\" id=\"view-room\">")
sub("<h2>공부 타이머<small>오늘 '+fmtMins(total)+'</small>", "<h2>공부 타이머<small>오늘 '+fmtSec(totS)+'</small>")
sub("Object.keys(day.mins).concat(Object.keys(day.manual)).forEach(function(x){if((+day.mins[x]||0)+(+day.manual[x]||0)>0)keys[x]=1;});",
    "Object.keys(day.mins).concat(Object.keys(day.manual),Object.keys(obj(day.sx))).forEach(function(x){if((+day.mins[x]||0)+(+day.manual[x]||0)+(+obj(day.sx)[x]||0)>0)keys[x]=1;});")
sub("var a=+day.mins[x]||0,b=+day.manual[x]||0;h+='<li id=\"tm-'+esc(x)+'\"><span>'+esc(subLabel(V,x))+(b?'<small>직접 입력 '+fmtMins(b)+'</small>':'')+'</span><span><b>'+fmtMins(a+b)+'</b>",
    "var a=+day.mins[x]||0,b=+day.manual[x]||0,c=+obj(day.sx)[x]||0;h+='<li id=\"tm-'+esc(x)+'\"><span>'+esc(subLabel(V,x))+(b?'<small>직접 입력 '+fmtMins(b)+'</small>':'')+'</span><span><b>'+fmtSec((a+b)*60+c)+'</b>")
css = ".trow.gms{gap:6px;flex-wrap:wrap}.trow.gms input{width:64px;min-height:40px;padding:0 8px;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);font:inherit;text-align:center}"
sub("</style>", css + "\n</style>")
