# v120: 시간표 옆으로 이어지는 스크롤
import sys,json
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
st=lambda: ev("(()=>{const s=document.getElementById('ttScroll'),g=s.querySelector('.ttg'),c=s.querySelector('.ttcol');return {from:g.dataset.from,cols:s.querySelectorAll('.ttcol').length,cw:c.getBoundingClientRect().width,sl:s.scrollLeft,title:document.querySelector('.wkt').textContent,vis:s.clientWidth}})()")
a=st();print(a)
check('21칸',a['cols']==21)
check('첫 화면은 그제부터(오늘이 셋째)',a['from']=='2026-12-14' and abs(a['sl']-7*a['cw'])<2 and '21' in a['title'],a)
check('7칸이 화면에 맞음',abs((a['vis']-46)/7-a['cw'])<2,a)
ev("(()=>{const s=document.getElementById('ttScroll');s.scrollLeft=s.scrollLeft+3*%f;})()"%a['cw']);p.wait_for_timeout(900)
b=st();print(b)
check('3일 넘기면 제목 24일부터',b['title'].startswith('12월 24일') and b['from']=='2026-12-14',b['title'])
ev("(()=>{const s=document.getElementById('ttScroll');s.scrollLeft=s.scrollLeft+4*%f;})()"%a['cw']);p.wait_for_timeout(900)
c=st();print(c)
check('끝 가까이면 다시 잡음',c['from']=='2026-12-21' and c['title'].startswith('12월 28일') and abs(c['sl']-7*c['cw'])<2,c)
click(p,'[data-act="tt-nav"][data-d="-1"]',900)
d=st();check('화살표 이전',d['title'].startswith('12월 21일') and abs(d['sl']-7*d['cw'])<2,d)
click(p,'[data-act="tt-nav"][data-d="-1"]',900)
d=st();check('화살표 한 번 더',d['title'].startswith('12월 14일'),d['title'])
click(p,'[data-act="tt-nav"][data-d="0"]',900)
d=st();check('오늘로',d['title'].startswith('12월 21일') and abs(d['sl']-7*d['cw'])<2,d)
click(p,'[data-act="tt-span"][data-v="1"]',900)
d=st();check('1일 보기 한 칸 폭',abs(d['vis']-46-d['cw'])<2 and d['cols']==15 and abs(d['sl']-7*d['cw'])<2,d)
ev("(()=>{const s=document.getElementById('ttScroll');s.scrollLeft=s.scrollLeft-%f;})()"%d['cw']);p.wait_for_timeout(900)
e=st();check('1일 보기 넘기면 어제',('22' in e['title']) and e['title'].find('23')<0,e['title'])
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
