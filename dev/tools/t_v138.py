# v138: 시간표 열면 7일 중 오늘이 세 번째, 세로는 8시부터
import sys,os
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
JS="""()=>{const s=document.getElementById('ttScroll'),r=s.getBoundingClientRect(),cs=[...s.querySelectorAll('.ttcol')],w=parseFloat(getComputedStyle(cs[0]).width);
const t=s.querySelector('.ttcol.today'),h=[...s.querySelectorAll('.ttax span')].find(e=>e.textContent==='8시').getBoundingClientRect(),hd=s.querySelector('.tth').getBoundingClientRect();
return {i:t?Math.round((t.offsetLeft-46-s.scrollLeft)/w):null,y:Math.round(h.top+h.height/2-hd.bottom),title:document.querySelector('.wkt').textContent}}"""
for now in ['2026-12-24T08:22:00+09:00','2026-12-24T22:10:00+09:00']:
    R=Rig();p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now=now);close_dlg(p)
    st=lambda:p.evaluate(JS)
    good=lambda a:a['i']==2 and 8<=a['y']<=14
    click(p,'[data-act="cal-mode"][data-id="tt"]',1100);a=st();check('처음 '+now[11:16],good(a),a)
    if os.environ.get('SHOT'):p.screenshot(path=os.environ['SHOT'])
    for t in ['room','cal']:click(p,'[data-act="tab"][data-tab="%s"]'%t,1000)
    a=st();check('다른 탭에 갔다 와도',good(a),a)
    click(p,'[data-act="tt-nav"][data-d="1"]',900);a=st();check('다음 주',a['i'] in(None,-5) and '29' in a['title'],a)
    click(p,'[data-act="tt-nav"][data-d="0"]',1000);a=st();check('오늘 단추',good(a),a)
    click(p,'[data-act="tt-span"][data-v="1"]',900);a=st();check('1일은 오늘',a['i']==0,a)
    click(p,'[data-act="tt-span"][data-v="7"]',1000);a=st();check('다시 7일',a['i']==2,a)
    p.reload();p.wait_for_timeout(2500);close_dlg(p);a=st();check('시간표로 앱을 새로 열 때',good(a),a)
    check('no errors',not R.errors,R.errors);R.close()
print('ALL OK' if ok else 'SOME FAILED')
