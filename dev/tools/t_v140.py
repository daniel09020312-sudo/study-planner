# v140: 자습 칸 아무 데나 눌러 고르기, 끌어 옮기기(같은 날·다른 날), 지우기, 칩 놓기, 할 일에 덮였을 때
import sys,json,os
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();T='2026-12-26';T2='2026-12-27'
p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now='2026-12-26T09:10:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
def store(k):return json.loads(ev("JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
def X(d):return ((store('progress/m1')['tt'].get('x') or {}).get(d) or [])
ev("""(()=>{const S=window.__store,k='days/m1_%s',d=S[k]=S[k]||{};d.goals=[{id:'gx',text:'덮는 할 일',sid:'s2',done:false,ts:1140,te:1200},{id:'gy',text:'영어 단어',sid:'s3',done:false}];
const pr=S['progress/m1']=S['progress/m1']||{};pr.tt={b:[{id:'bw',k:'self',t:'매주 자습',d:'1111111',s:1140,e:1200}],x:{'%s':[{id:'w1',k:'self',t:'매그나',s:600,e:840}]}};window.__fire();return 1})()"""%(T,T))
p.wait_for_timeout(500);click(p,'[data-act="cal-mode"][data-id="tt"]',1200)
sb='#tb-w1-'+T
def pt(sel,fy=.7,fx=.6):
    r=p.locator(sel).bounding_box();return r['x']+r['width']*fx,r['y']+r['height']*fy
def drag(sel,dx,dy,fy=.7):
    x,y=pt(sel,fy);p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx/4,y+dy/4+7,steps=3);p.mouse.move(x+dx,y+dy,steps=8);p.wait_for_timeout(80);p.mouse.up();p.wait_for_timeout(900)
txt=lambda:ev("(document.querySelector('.dialog')||{}).innerText||''")
x,y=pt(sb);p.mouse.click(x,y);p.wait_for_timeout(600)
check('빈 곳 눌러 고름',txt().find('매그나')>=0 and txt().find('지우기')>=0 and ev("!!document.querySelector('[data-act=\"ttf-slot\"]')"))
if os.environ.get('SHOT'):p.screenshot(path=os.environ['SHOT'])
close_dlg(p)
drag(sb,0,46);a=X(T);check('같은 날 끌어 옮김',len(a)==1 and a[0]['s']==660 and a[0]['e']==900,a)
cw=ev("parseFloat(getComputedStyle(document.querySelector('.ttcol')).width)")
drag(sb,cw,0);a=X(T2);check('다른 날로 끌어 옮김',not X(T) and len(a)==1 and a[0]['t']=='매그나' and a[0]['e']-a[0]['s']==240,(X(T),a))
click(p,'#banner [data-act="undo"]',800);check('되돌리기',len(X(T))==1 and not X(T2),(X(T),X(T2)))
# 아래 끝 끌어 길이
x,y=pt(sb+' .tbr',.5,.5);p.mouse.move(x,y);p.mouse.down();p.mouse.move(x,y+10,steps=3);p.mouse.move(x,y+46,steps=6);p.mouse.up();p.wait_for_timeout(800)
check('길이 늘림',X(T)[0]['e']>=950,X(T))
# 칩 고르고 자습 위에 놓기
click(p,'#tqc-gy',500);x,y=pt(sb,.6);p.mouse.click(x,y);p.wait_for_timeout(800)
g=[q for q in store('days/m1_'+T)['goals'] if q['id']=='gy'][0];check('칩을 자습 위에 놓음',X(T)[0]['s']<=g.get('ts',0)<X(T)[0]['e'] and not ev("!!document.querySelector('.dialog')"),g)
# 매주 자습은 다른 날로 안 감
# 할 일에 다 덮인 자습
ev("(document.getElementById('ttScroll').scrollTop=500,1)");p.wait_for_timeout(300)
click(p,'#tb-gx',600);click(p,'.dialog [data-act="tt-open"][data-k="f"]',600);check('덮인 자습 열기',txt().find('매주 자습')>=0)
close_dlg(p)
drag('#tb-bw-'+T2,cw,0,.5);check('매주 자습은 다른 날로 안 감',not (store('progress/m1')['tt'].get('ov') or {}).get('2026-12-28'),store('progress/m1')['tt'].get('ov'))
ev("(document.getElementById('ttScroll').scrollTop=140,1)");p.wait_for_timeout(300)
x,y=pt(sb,.12);p.mouse.click(x,y);p.wait_for_timeout(600);click(p,'[data-act="ttf-off"]',800);check('지우기',not X(T),X(T))
# 손가락: 꾹 눌러 끌기는 rig의 마우스로 못 하므로 pointer 이벤트 흉내
r=ev("""new Promise(res=>{const e=document.getElementById('tb-bw-%s');const sc=document.getElementById('ttScroll');sc.scrollTop=560;const b=e.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,o=(X,Y)=>({bubbles:true,cancelable:true,pointerId:7,isPrimary:true,pointerType:'touch',clientX:X,clientY:Y});
e.dispatchEvent(new PointerEvent('pointerdown',o(x,y)));setTimeout(()=>{const g=!!document.querySelector('.ttghost');document.dispatchEvent(new PointerEvent('pointermove',o(x,y-30)));document.dispatchEvent(new PointerEvent('pointermove',o(x,y-46)));document.dispatchEvent(new PointerEvent('pointerup',o(x,y-46)));setTimeout(()=>res(g),500);},420);})"""%T2)
check('손가락으로 꾹 눌러 옮김',r and ((store('progress/m1')['tt'].get('ov') or {}).get(T2) or {}).get('bw',{}).get('s')==1080,store('progress/m1')['tt'].get('ov'))
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
