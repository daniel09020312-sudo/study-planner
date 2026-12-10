# v116 메시지 사진 여러 장: 세 장 고르면 미리 보기 3장, 하나 빼기, 보내면 글+첫 장 메시지 하나와 사진만 메시지 하나
import sys,datetime,base64,os
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
SC='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/'
PNG=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAFklEQVQI12P4z8DAwMDAxMDAwMDAAAANHQEDK+mmyAAAAABJRU5ErkJggg==')
fs=[]
for i in range(3):
    f=SC+'p%d.png'%i;open(f,'wb').write(PNG);fs.append(f)
R=Rig();p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,10,15,0,0));close_dlg(p);p.wait_for_timeout(500)
p.evaluate("()=>document.querySelector('[data-act=tab][data-tab=chat]').click()");p.wait_for_timeout(800)
check('multiple attr',p.evaluate("()=>document.getElementById('filePick').multiple"))
with p.expect_file_chooser() as fc:
    p.evaluate("()=>document.getElementById('msgPhoto').click()")
fc.value.set_files(fs);p.wait_for_timeout(1500)
check('3 thumbs',p.evaluate("()=>document.querySelectorAll('.thumbs .thi').length")==3,p.evaluate("()=>document.querySelectorAll('.thumbs .thi').length"))
p.evaluate("()=>document.querySelector('[data-act=att-one][data-v=\"1\"]').click()");p.wait_for_timeout(300)
check('remove one',p.evaluate("()=>document.querySelectorAll('.thumbs .thi').length")==2)
p.screenshot(path=SC+'mpic.png')
p.fill('#msgInput','사진 두 장');p.evaluate("()=>document.querySelector('[data-act=msg-send]').click()");p.wait_for_timeout(1500)
ms=p.evaluate("()=>Object.keys(window.__store).filter(k=>k.startsWith('msgs/')).map(k=>window.__store[k]).filter(m=>m.pic&&m.at>Date.now()-60000).map(m=>m.text)")
check('two pic messages',sorted(ms)==['','사진 두 장'],ms)
check('pics stored',p.evaluate("()=>Object.keys(window.__store).filter(k=>k.startsWith('pics/')&&k!=='pics/x3d').length")==2)
check('cleared',p.evaluate("()=>!document.querySelector('.thumb')"))
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
