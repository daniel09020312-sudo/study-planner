# ---------------------------------------------------------------- v122: 개인용 방 상점은 잉크 없이 모두 열림 (src/v122.js)
sub("var hidExtraMark0=hidExtraMark;", open(BASE + '/src/v122.js', encoding='utf-8').read() + "\nvar hidExtraMark0=hidExtraMark;")
