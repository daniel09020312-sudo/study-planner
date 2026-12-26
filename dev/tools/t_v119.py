# v119: 자습 칸은 연하게 깔리고 그 위에 할 일을 놓음
import sys,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();T='2026-10-21'
p=R.open(390,844,ls={'gbb_note':'9999999999999'},now='2026-10-21T13:00:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
def store(k):return json.loads(ev("JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
ev("""(()=>{const S=window.__store,k='days/m1_%s',d=S[k];d.goals=d.goals.concat([{id:'gx',text:'수학 문제집',sid:'s2',done:false,ts:900,te:960},{id:'gy',text:'영어 단어',sid:'s3',done:false}]);
const pr=S['progress/m1']=S['progress/m1']||{};pr.tt={b:[{id:'bs',k:'self',t:'매그나',d:'1111111',s:840,e:1080}]};window.__fire();return 1})()"""%T)
p.wait_for_timeout(500)
click(p,'[data-act="cal-mode"][data-id="tt"]',900)
click(p,'[data-act="tt-span"][data-v="1"]',700)
sb='#tb-bs-'+T
info=ev("(()=>{const s=document.querySelector('%s'),g=document.getElementById('tb-gx'),c=document.getElementById('tc-%s');const cs=getComputedStyle(s);return {bg:s.classList.contains('ttbg'),op:+((cs.filter.match(/opacity\(([\d.]+)/)||[0,1])[1]),pe:cs.pointerEvents,sw:s.getBoundingClientRect().width,gw:g.getBoundingClientRect().width,cw:c.getBoundingClientRect().width,gz:getComputedStyle(g).zIndex}})()"%(sb,T))
check('자습 칸 연하게',info['bg'] and info['op']<0.7,info)
check('자습과 할 일 모두 칸 전체 폭',abs(info['sw']-info['cw'])<4 and abs(info['gw']-info['cw'])<4,info)
# 자습 위 빈 곳(17시쯤) 누르면 할 일 고르는 창
ev("(()=>{const sc=document.getElementById('ttScroll'),t=document.querySelector('%s');document.getElementById('c-tt').scrollIntoView({block:'start'});sc.scrollTop=t.offsetTop-60;return 1})()"%sb);p.wait_for_timeout(200)
r=p.locator(sb).bounding_box()
x,y=r['x']+r['width']*0.7,r['y']+r['height']*0.85
hit=p.evaluate("([x,y])=>{const e=document.elementFromPoint(x,y);return e.id||e.className}",[x,y])
check('빈 곳도 자습 칸이 받음(v140)',hit==sb[1:],hit)
p.evaluate("([x,y])=>{const e=document.elementFromPoint(x,y);e.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:x,clientY:y}));}",[x,y]);p.wait_for_timeout(600)
click(p,'[data-act="ttf-slot"]',600)
check('할 일 고르는 창',ev("!!document.querySelector('[data-act=\"tt-put\"][data-id=\"gy\"]')"))
click(p,'[data-act="tt-put"][data-id="gy"]',800)
g=[x for x in store('days/m1_'+T)['goals'] if x['id']=='gy'][0]
check('자습 시간 위에 놓임',840<=g.get('ts',0)<1080,g)
# 이름표 누르면 자습 일정 창
close_dlg(p)
p.locator(sb+' .tbt').click();p.wait_for_timeout(600)
check('이름표로 자습 일정 열림',ev("(document.querySelector('.dialog')||{}).innerText||''").find('매그나')>=0)
close_dlg(p)
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
