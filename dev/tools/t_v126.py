# v126: 공부방 오른쪽 노동요 칸은 맨 아래, 시간 빼기 날짜 칩에 날짜
import sys,datetime
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,20,0));close_dlg(p)
click(p,'[data-act="tab"][data-tab="room"]',800)
ids=p.evaluate("()=>{const s=[...document.querySelectorAll('.stack')].pop();return [...s.children].map(c=>c.id||c.className)}")
check('노동요 칸이 맨 아래',ids and 'song' in (ids[-1] or ''),ids)
p.evaluate("()=>{const b=[...document.querySelectorAll('[data-act=\"trim-open\"],button')].find(x=>x.textContent.includes('공부 시간 빼기'));b&&b.click()}");p.wait_for_timeout(700)
t=p.evaluate("()=>{const d=document.querySelector('.dialog');return d?d.textContent:''}")
check('날짜 칩에 12/24(목)','12/24(목)' in t,t[:120])
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
