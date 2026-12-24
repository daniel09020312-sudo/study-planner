# v131: 시간표에서 다른 탭에 갔다 오면 보던 날 그대로, 칸에 딱 맞음
import sys
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig()
p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now='2026-12-23T08:22:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
click(p,'[data-act="cal-mode"][data-id="tt"]',900)
st=lambda: ev("(()=>{const s=document.getElementById('ttScroll'),g=s.querySelector('.ttg'),c=s.querySelector('.ttcol');return {from:g.dataset.from,cw:parseFloat(getComputedStyle(c).width),sl:s.scrollLeft}})()")
cw=st()['cw']
ev("(()=>{const s=document.getElementById('ttScroll');s.scrollLeft=s.scrollLeft+3*%f;})()"%cw);p.wait_for_timeout(900)
a=st()
for tab in ['room','report','cal']:click(p,'[data-act="tab"][data-tab="%s"]'%tab,900)
b=st();vis=lambda s:round(s['sl']/s['cw'])
import datetime
day=lambda s:(datetime.date.fromisoformat(s['from'])+datetime.timedelta(days=vis(s))).isoformat()
check('돌아와도 같은 날',day(a)==day(b)=='2026-12-26',(a,b))
for i in range(4):
    click(p,'[data-act="tt-nav"][data-d="%d"]'%(1 if i%2==0 else 1),250)
p.wait_for_timeout(1200)
c=st();check('화살표 여러 번 뒤에도 칸에 맞음',abs(c['sl']-vis(c)*c['cw'])<=2,c)
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
