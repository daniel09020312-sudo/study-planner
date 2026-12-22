# v121: 시간표 손가락 가로 넘기기 - 방향 잠금, 하루 칸 단위로 부드럽게 멈춤
import sys,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
R=Rig()
_nc=R.browser.new_context
R.browser.new_context=lambda **k:_nc(has_touch=True,**k)
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now='2026-12-23T08:22:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
click(p,'[data-act="cal-mode"][data-id="tt"]',900)
SW="""async ([dx,dy,steps,ms])=>{const sc=document.getElementById('ttScroll'),c=sc.querySelectorAll('.ttcol')[9],r=c.getBoundingClientRect();
const x0=r.left+r.width/2,y0=r.top+200;let prevented=0;
const mk=(x,y)=>new Touch({identifier:1,target:c,clientX:x,clientY:y});
c.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,cancelable:true,touches:[mk(x0,y0)],changedTouches:[mk(x0,y0)]}));
for(let i=1;i<=steps;i++){await new Promise(r=>setTimeout(r,ms/steps));const x=x0+dx*i/steps,y=y0+dy*i/steps;const ev=new TouchEvent('touchmove',{bubbles:true,cancelable:true,touches:[mk(x,y)],changedTouches:[mk(x,y)]});c.dispatchEvent(ev);if(ev.defaultPrevented)prevented++;}
c.dispatchEvent(new TouchEvent('touchend',{bubbles:true,cancelable:true,touches:[],changedTouches:[mk(x0+dx,y0+dy)]}));
return prevented;}"""
st=lambda: ev("(()=>{const s=document.getElementById('ttScroll'),c=s.querySelector('.ttcol');return {from:s.querySelector('.ttg').dataset.from,cw:c.getBoundingClientRect().width,sl:s.scrollLeft,st:s.scrollTop,title:document.querySelector('.wkt').textContent}})()")
a=st();print(a)
pv=p.evaluate(SW,[-300,40,15,1500]);mid=st()
check('가로로 밀면 세로 막음',pv==15,pv)
p.wait_for_timeout(1200);b=st();print(b)
check('하루 칸에 딱 멈춤',abs(b['sl']/b['cw']-round(b['sl']/b['cw']))<0.02,b)
check('천천히 300px = 2일',b['title'].startswith('12월 25일'),b['title'])
check('세로 그대로',b['st']==a['st'],(a['st'],b['st']))
pv=p.evaluate(SW,[-50,0,3,40]);p.wait_for_timeout(1200);c=st()
check('짧고 빠르게 튕기면 하루',c['title'].startswith('12월 26일'),c['title'])
pv=p.evaluate(SW,[60,-5,3,40]);p.wait_for_timeout(1200);d=st()
check('반대로 튕기면 하루 전',d['title'].startswith('12월 25일'),d['title'])
pv=p.evaluate(SW,[20,-200,10,400]);p.wait_for_timeout(800);e=st()
check('세로로 밀면 가로 안 움직임',pv==0 and e['sl']==d['sl'] and e['title']==d['title'],(pv,e))
pv=p.evaluate(SW,[-60,0,6,900]);p.wait_for_timeout(1200);f=st()
check('조금 천천히 밀면 제자리',f['title']==e['title'] and abs(f['sl']-e['sl'])<2,f)
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
