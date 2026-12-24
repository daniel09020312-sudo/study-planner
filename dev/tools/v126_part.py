# ---------------------------------------------------------------- v126: 공부방 오른쪽 노동요 칸은 맨 아래로, 공부 시간 빼기 날짜 칩에 날짜·요일
sub("'</div><div class=\"stack\">'+songsCard(V,1)+(isSolo(V)?goalsCard(V,t,2):'')+peopleCard(V,t,2)+flagCard(V,3)+quietCard(V,4)+'</div></div></div>';",
    "'</div><div class=\"stack\">'+(isSolo(V)?goalsCard(V,t,1):'')+peopleCard(V,t,2)+flagCard(V,3)+quietCard(V,4)+songsCard(V,5)+'</div></div></div>';")
sub("chipBtn('trim-set','date',today(),'오늘',T.date===today());",
    "chipBtn('trim-set','date',today(),'오늘 '+trimDL(today()),T.date===today());")
sub("chipBtn('trim-set','date',yd,'어제',T.date===yd);", "chipBtn('trim-set','date',yd,'어제 '+trimDL(yd),T.date===yd);")
sub("function trimGo(){", "function trimDL(d){var x=pd(d);return (x.getMonth()+1)+'/'+x.getDate()+'('+'일월화수목금토'[x.getDay()]+')';}\nfunction trimGo(){")
sub("flash(subLabel(V,sid)+'에서 '+fmtMins(n)+'을 뺐습니다.');", "flash(trimDL(date)+' '+subLabel(V,sid)+'에서 '+fmtMins(n)+'을 뺐습니다.');")
