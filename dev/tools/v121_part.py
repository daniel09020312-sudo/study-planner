# ---------------------------------------------------------------- v121: 시간표 가로 넘기기 부드럽게 (src/v121.js)
sub("function ttEnter(){", open(BASE + '/src/v121.js', encoding='utf-8').read() + "\nfunction ttEnter(){")
sub(".ttscroll{container-type:inline-size;scroll-snap-type:x mandatory;scroll-padding-left:46px}", ".ttscroll{container-type:inline-size;touch-action:pan-y;overscroll-behavior:contain}")
sub(".ttg.ttw .tth{scroll-snap-align:start}\n", "")
