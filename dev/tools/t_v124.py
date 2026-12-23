# v124: 개인용 방에서도 확인 필요 칸(5시간 넘게 켜진 타이머 시간 줄이기)이 보이고 쓸 수 있음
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
NOW=datetime.datetime(2026,10,28,12,0,0);T='2026-10-28'
R=Rig()
p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=NOW);close_dlg(p)
p.evaluate("""(T)=>{const S=window.__store,n=Date.now();S['meta/config'].solo=1;
S['days/m1_'+T]=Object.assign({},S['days/m1_'+T]||{},{goals:[],mins:{s2:300}});
S['flags/f1']={mid:'m1',sid:'s2',start:n-6*3600000,end:n-3600000,why:['cap'],cd:{[T]:300}};window.__fire();}""",T);p.wait_for_timeout(700)
click(p,'[data-act="tab"][data-tab="room"]',900)
check('개인용 방 표시',st(p,"document.documentElement.classList.contains('solo')"))
vis=st(p,"(()=>{const e=document.querySelector('#fl-f1');if(!e)return false;const r=e.getBoundingClientRect();return r.height>0&&getComputedStyle(document.querySelector('#c-flags')).display!='none'})()")
check('확인 필요 칸 보임',vis)
check('개인용 문구',st(p,"document.querySelector('#c-flags').textContent").find('방장')<0)
click(p,'#fl-f1 [data-act="flag-open"]',400)
p.locator('#fl-f1 [data-k="n"][data-v="240"]').click();p.wait_for_timeout(250)
click(p,'#fl-f1 [data-act="flag-fix"]',700)
d=store(p,'days/m1_'+T);check('4시간 빼고 1시간 남음',d['mins']['s2']==60,d['mins'])
check('확인 뒤 칸 사라짐',not st(p,"!!document.querySelector('#fl-f1 [data-act=flag-open]')"))
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
