# v111 전체 할 일 창 '할 것' 표시: 누르면 progress.gap에 저장, 칸 맨 위로, '할 것' 거르기, 끝내면 할 것에서 빠짐
import sys,datetime
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
def ev(p,js):return p.evaluate('()=>'+js)
SC='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/'
T='2026-11-29'
pre="(function(){var t=setInterval(function(){var S=window.__store;if(!S)return;S['days/m1_%s']={goals:[{id:'a1',text:'개념 정리',sid:'s2',done:false},{id:'a2',text:'문제 풀이',sid:'s2',done:false},{id:'a3',text:'오답 노트',sid:'s2',done:false}]};clearInterval(t);},2);})();"%T
R=Rig();p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,11,29,15,0,0),pre=pre);close_dlg(p);p.wait_for_timeout(500)
click(p,'[data-act="tab"][data-tab="cal"]',700);click(p,'[data-act="open"][data-modal="gall"]',800)
k=T+'|a3'
check('pin button',ev(p,"!!document.querySelector('[data-act=ga-pin][data-v=\"%s\"]')"%k))
click(p,'[data-act="ga-pin"][data-v="%s"]'%k,500)
check('saved',ev(p,"!!(window.__store['progress/m1'].gap||{})['%s']"%k))
order=ev(p,"[...document.querySelectorAll('.garow')].map(r=>r.dataset.k).filter(x=>x.indexOf('%s')===0).join(',')"%T)
check('pinned on top',order.startswith(k),order)
check('pinned style',ev(p,"!!document.querySelector('.garow.gapd[data-k=\"%s\"]')"%k))
click(p,'[data-act="ga-f"][data-v="pin"]',400)
check('pin filter',ev(p,"[...document.querySelectorAll('.garow')].map(r=>r.dataset.k).join(',')")==k)
check('header count',ev(p,"document.querySelector('.gahead').textContent").find('할 것 1개')>=0)
p.wait_for_timeout(1500);p.query_selector('.dialog').screenshot(path=SC+'gap1.png');click(p,'[data-act="ga-f"][data-v="all"]',1500);p.query_selector('.dialog').screenshot(path=SC+'gap2.png');click(p,'[data-act="ga-f"][data-v="pin"]',400)
click(p,'.garow[data-k="%s"] .gack'%k,600)
check('done leaves pin filter',ev(p,"!document.querySelector('.garow')"))
click(p,'[data-act="ga-f"][data-v="all"]',400)
click(p,'.garow[data-k="%s"] .gack'%k,600)
click(p,'[data-act="ga-pin"][data-v="%s"]'%k,500)
check('unpin',ev(p,"!(window.__store['progress/m1'].gap||{})['%s']"%k))
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
