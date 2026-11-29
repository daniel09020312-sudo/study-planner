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
check('saved group 1',ev(p,"(window.__store['progress/m1'].gap||{})['%s']"%k)==1)
order=ev(p,"[...document.querySelectorAll('.garow')].map(r=>r.dataset.k).filter(x=>x.indexOf('%s')===0).join(',')"%T)
check('stays in place',order==T+'|a1,'+T+'|a2,'+k,order)
check('pinned style',ev(p,"!!document.querySelector('.garow.gapd[data-k=\"%s\"]')"%k))
# 묶음 2로 a1 표시
click(p,'[data-act="ga-pg"][data-v="2"]',300)
k1=T+'|a1'
click(p,'[data-act="ga-pin"][data-v="%s"]'%k1,500)
check('saved group 2',ev(p,"(window.__store['progress/m1'].gap||{})['%s']"%k1)==2)
order=ev(p,"[...document.querySelectorAll('.garow')].map(r=>r.dataset.k).filter(x=>x.indexOf('%s')===0).join(',')"%T)
check('group order unchanged',order==k1+','+T+'|a2,'+k,order)
check('pin label',ev(p,"document.querySelector('[data-act=ga-pin][data-v=\"%s\"]').textContent"%k1)=='할 것 2')
click(p,'[data-act="ga-f"][data-v="pin"]',400)
check('group columns',ev(p,"[...document.querySelectorAll('.gapcol .ibgrp b')].map(b=>b.textContent).join(',')")=='할 것 1,할 것 2')
check('group bar counts',ev(p,"document.querySelector('.gapgs').textContent").find('할 것 1 1')>=0)
p.wait_for_timeout(1000);p.query_selector('.dialog').screenshot(path=SC+'gap3.png')
# 묶음 2에서 a1 다시 누르면 풀림
click(p,'[data-act="ga-pin"][data-v="%s"]'%k1,500)
check('same group unpins',not ev(p,"(window.__store['progress/m1'].gap||{})['%s']"%k1))
check('pin filter',ev(p,"[...document.querySelectorAll('.garow')].map(r=>r.dataset.k).join(',')")==k)
click(p,'[data-act="ga-pg"][data-v="1"]',300)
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
# v112 묶음 이름 바꾸기
R=Rig();p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,11,29,15,0,0),pre=pre);close_dlg(p);p.wait_for_timeout(500)
click(p,'[data-act="tab"][data-tab="cal"]',700);click(p,'[data-act="open"][data-modal="gall"]',800)
click(p,'[data-act="ga-pg"][data-v="2"]',300);click(p,'[data-act="ga-pgren"]',400)
check('rename input focused',ev(p,"document.activeElement&&document.activeElement.id==='gaPgName'"))
p.fill('#gaPgName','오늘 밤');p.keyboard.press('Enter');p.wait_for_timeout(500)
check('name saved',ev(p,"(window.__store['progress/m1'].gapn||{}).p2")=='오늘 밤')
check('chip shows name',ev(p,"document.querySelector('[data-act=ga-pg][data-v=\"2\"]').textContent").startswith('오늘 밤'))
click(p,'[data-act="ga-pin"][data-v="%s"]'%k,500)
check('pin button shows name',ev(p,"document.querySelector('[data-act=ga-pin][data-v=\"%s\"]').textContent"%k)=='오늘 밤')
click(p,'[data-act="ga-f"][data-v="pin"]',400)
check('column shows name',ev(p,"[...document.querySelectorAll('.gapcol .ibgrp b')].map(b=>b.textContent).join(',')")=='오늘 밤')
p.wait_for_timeout(800);p.query_selector('.dialog').screenshot(path=SC+'gap4.png')
click(p,'[data-act="ga-pgren"]',300);p.fill('#gaPgName','');click(p,'[data-act="ga-pgsave"]',500)
check('empty resets',not (ev(p,"(window.__store['progress/m1'].gapn||{}).p2")))
print('errors',R.errors);check('no errors 2',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
# v113 이 묶음만 보기: 다른 줄은 연하게
R=Rig();p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,11,29,15,0,0),pre=pre);close_dlg(p);p.wait_for_timeout(500)
click(p,'[data-act="tab"][data-tab="cal"]',700);click(p,'[data-act="open"][data-modal="gall"]',800)
click(p,'[data-act="ga-pin"][data-v="%s"]'%k,500)
click(p,'[data-act="ga-fo"]',400)
dim=ev(p,"[...document.querySelectorAll('.garow')].filter(r=>!r.classList.contains('gadim')).map(r=>r.dataset.k).join(',')")
check('focus keeps only group 1 bright',dim==k,dim)
check('others dimmed',ev(p,"document.querySelectorAll('.garow.gadim').length")>=2)
p.wait_for_timeout(600);p.query_selector('.dialog').screenshot(path=SC+'gap5.png')
click(p,'[data-act="ga-pg"][data-v="2"]',400)
check('switch group: all dim',ev(p,"document.querySelectorAll('.garow:not(.gadim)').length")==0)
click(p,'[data-act="ga-fo"]',400)
check('focus off',ev(p,"document.querySelectorAll('.garow.gadim').length")==0)
print('errors',R.errors);check('no errors 3',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
