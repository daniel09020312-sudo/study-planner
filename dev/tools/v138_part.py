# ---------------------------------------------------------------- v138: 시간표를 열면 7일 보기는 오늘이 세 번째 칸(그제부터), 세로는 아침 8시부터
sub("function ttDays(){var n=ttSpan(),st=S.ttStart||today(),out=[];", """function ttDef(d){d=d||today();return ttSpan()===7?addDays(d,-2):d;}
function ttDays(){
  var td=today();if(!S.ttStart||(S.ttDefD&&S.ttDefD!==td&&S.ttStart===ttDef(S.ttDefD)))S.ttStart=ttDef(td);S.ttDefD=td; // 보던 채로 날이 바뀌면 새 오늘 기준으로
  var n=ttSpan(),st=S.ttStart,out=[];""")
s=s.replace("S.ttStart||today())*cw)","S.ttStart||ttDef())*cw)")
sub("function ttEnter(){S.ttStart=S.date||today();", "function ttEnter(){var t=today(),d=S.date||t,k=diffDays(t,d);S.ttStart=ttDef(ttSpan()===7&&k>=-2&&k<=4?t:d);")
sub("S.ttStart=tn===0?today():addDays(st0", "S.ttStart=tn===0?ttDef():addDays(st0")
sub("if(ttDays().indexOf(today())>=0)S.ttStart=today();\n      S.ttSpan=nv;", "var hadT=ttDays().indexOf(today())>=0;\n      S.ttSpan=nv;if(hadT)S.ttStart=ttDef();")
sub("(+lsGet('gbb_ttspan'));S.ttPrevSpan=null;}else{S.ttPrevSpan=n1;", "(+lsGet('gbb_ttspan'));S.ttPrevSpan=null;S.ttStart=ttDef(tdd);}else{S.ttPrevSpan=n1;")
_a=s.index("  if(hasT)auto=nm-60;\n");_b=s.index("  auto=Math.max(r0,Math.min(r1,auto));",_a)
s=s[:_a]+"  auto=8*60;\n"+s[_b:]
sub("""data-auto="'+Math.round(px(auto))+'\"""", """data-auto="'+Math.max(0,Math.round(px(auto))-10)+'\"""") # '8시' 글자가 머리줄에 가리지 않게
