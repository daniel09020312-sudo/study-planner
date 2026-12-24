# ---------------------------------------------------------------- v136: 칩을 고를 때('놓을 시간을 누르세요' 줄이 생기고 없어질 때) #ttScroll이 옮겨 붙으며 스크롤이 맨 앞(일주일 전)으로 튀던 것
# 그 줄의 자리(.ttpkw)를 늘 두어 #ttScroll이 움직이지 않게. 그래도 0으로 돌아가 있으면 제자리로
sub("  if(S.ttPick){var pg=dayOf(V,V.me,S.ttPick.d)", "  h+='<div class=\"ttpkw\">';\n  if(S.ttPick){var pg=dayOf(V,V.me,S.ttPick.d)")
sub("  h+='<div class=\"ttscroll\" id=\"ttScroll\"", "  h+='</div><div class=\"ttscroll\" id=\"ttScroll\"")
sub("  if(!S.ttXSet&&sc.__xok)return;\n", "  if(!S.ttXSet&&sc.__xok&&!(sc.scrollLeft===0&&sc.__lx>2&&!TTX.anim&&!TTS&&!DR))return;\n")
