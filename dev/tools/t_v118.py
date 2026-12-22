import sys,datetime,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
def st(p,e):return p.evaluate('()=>'+e)
def store(p,k):return json.loads(st(p,"JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
NOW=datetime.datetime(2026,10,28,10,0,0)
T='2026-10-28'
R=Rig()
p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=NOW);close_dlg(p)
p.evaluate("(T)=>{const S=window.__store;S['days/m1_'+T]=Object.assign({},S['days/m1_'+T]||{},{goals:[],mins:{s2:10}});window.__fire();}",T);p.wait_for_timeout(400)
click(p,'[data-act="tab"][data-tab="room"]',800)
def run(sec):
    p.evaluate("(n)=>{const S=window.__store;S['live/m1']={sid:'s2',start:Date.now()-n*1000,flushed:Date.now()-n*1000,cm:0};window.__fire();}",sec);p.wait_for_timeout(500)
    click(p,'[data-act="timer-stop"]',700);close_dlg(p)
run(125)
d=store(p,'days/m1_'+T)
check('2분 5초',d['mins'].get('s2')==12 and (d.get('sx') or {}).get('s2')==5,d)
check('오늘 기록 초',st(p,"(document.querySelector('#tm-s2')||{}).textContent||''").find('12분 5초')>=0,st(p,"(document.querySelector('#tm-s2')||{}).textContent"))
run(58)
d=store(p,'days/m1_'+T)
check('60초 넘으면 1분',d['mins'].get('s2')==13 and (d.get('sx') or {}).get('s2')==3,d)
check('머리 합계',st(p,"document.querySelector('#c-timer h2').textContent").find('43분 3초')>=0,st(p,"document.querySelector('#c-timer h2').textContent"))
# 목표 시간 분·초
click(p,'[data-act="tmode"][data-v="goal"]',400)
click(p,'[data-act="goal-custom"]',400)
p.fill('#goalM','1');p.fill('#goalS','30');p.wait_for_timeout(200)
click(p,'[data-act="goal-apply"]',400)
check('목표 표시',st(p,"document.querySelector('#tset-goal').textContent").find('1분 30초')>=0)
click(p,'[data-act="timer-start"]',600)
L=store(p,'live/m1')
check('live g=1.5',L and L.get('mode')=='goal' and abs(L.get('g')-1.5)<1e-9,L)
# 목표 채우면 1분 30초 기록
p.evaluate("()=>{const S=window.__store;const L=S['live/m1'];L.start=Date.now()-95000;L.flushed=L.start;window.__fire();}");p.wait_for_timeout(2500);close_dlg(p)
d=store(p,'days/m1_'+T)
check('목표 채움 기록',store(p,'live/m1') is None and d['mins'].get('s1')==1 and (d.get('sx') or {}).get('s1')==30,d)
p.reload();p.wait_for_timeout(1500)
check('저장된 목표',abs(st(p,"+localStorage.getItem('gbb_goal')")-1.5)<1e-9)
print('ERR',R.errors if hasattr(R,'errors') else '')
print('ALL OK' if ok else 'SOME FAIL')
