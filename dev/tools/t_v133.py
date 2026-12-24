# v133: 지난 날 고정 일정(저녁) 시간 고치기
import sys,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig()
p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now='2026-12-24T10:39:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
ev("(()=>{const S=window.__store;const pr=S['progress/m1']=S['progress/m1']||{};pr.tt={b:[{id:'bd',k:'etc',t:'저녁',d:'1111111',s:1040,e:1110}],ov:{'2026-12-22':{bd:{s:1040,e:1050}}}};window.__fire();return 1})()")
p.wait_for_timeout(600)
click(p,'[data-act="cal-mode"][data-id="tt"]',900)
sel='#tb-bd-2026-12-22'
ev("document.querySelector('%s').scrollIntoView({block:'center'})"%sel)
click(p,sel,800)
dis=ev("[...document.querySelectorAll('.dialog input')].map(i=>i.disabled)")
check('지난 날 저녁 시간 칸이 열림',dis and not any(dis),dis)
check('원래 시간으로 단추',ev("!!document.querySelector('[data-act=\"ttf-reset\"]')"))
click(p,'[data-act="ttf-reset"]',700)
pr=json.loads(ev("JSON.stringify(window.__store['progress/m1'].tt)"))
check('화요일 바뀐 시간 지움',not (pr.get('ov') or {}).get('2026-12-22',{}).get('bd'),pr)
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
