# ---------------------------------------------------------------- v132: 시각 기록 전 시간(hh에만 있는 분)도 막대에 흐리게, 시각 구간과 함께
sub("if(+g.m!==2)return;", "if(+g.m===1)return;")
sub("if(T.length)T.forEach(ex);\n    else Object.keys(hh)", "T.forEach(ex);\n    Object.keys(hh)")
sub("if(r.ap)h+='<p class=\"tle\">타이머 시간은 시간대만 기록된 날이라 몇 시쯤 했는지만 보입니다.", "if(r.ap)h+='<p class=\"tle\">흐린 칸은 시각까지 기록되기 전(오늘 아침 전)의 타이머 시간이라 몇 시쯤 했는지만 보입니다.")
