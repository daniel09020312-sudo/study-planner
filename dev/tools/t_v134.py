# v134: 지난 날 시간표 끌어서 고치기, 할 일 여러 날에 나눠 넣기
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
def st(k):return json.loads(ev("JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
ev("""(()=>{const S=window.__store;const pr=S['progress/m1']=S['progress/m1']||{};pr.tt={b:[{id:'bd',k:'etc',t:'저녁',d:'1111111',s:1040,e:1110}],ov:{'2026-12-22':{bd:{s:1040,e:1050}}}};
S['days/m1_2026-12-22']={goals:[{id:'gp',text:'지난 일',sid:'s2',ts:840,te:900,done:true}],mins:{}};
S['days/m1_2026-12-24']={goals:[{id:'gq',text:'정석 09 예제',sid:'s2',ts:600,te:720}],mins:{}};
S['x/days|m1_2026-12-22']='a'+Math.random();S['x/days|m1_2026-12-24']='a'+Math.random();window.__fire();return 1})()""")
p.wait_for_timeout(700)
click(p,'[data-act="cal-mode"][data-id="tt"]',900)
click(p,'[data-act="tt-nav"][data-d="-1"]',1000)
check('지난 날 블록도 끌기 가능',ev("!!document.querySelector('#tb-bd-2026-12-22[data-tdrag]')&&!!document.querySelector('#tb-gp[data-tdrag]')"))
# 지난 날 저녁 끝을 끌어 늘리기
ev("(()=>{const sc=document.getElementById('ttScroll'),t=document.getElementById('tb-bd-2026-12-22');sc.scrollTop=t.offsetTop-200;return 1})()");p.wait_for_timeout(300)
b=p.locator('#tb-bd-2026-12-22 .tbr').bounding_box()
p.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2);p.mouse.down();p.mouse.move(b['x']+b['width']/2,b['y']+10,steps=3);p.mouse.move(b['x']+b['width']/2,b['y']+60,steps=8);p.mouse.up();p.wait_for_timeout(800)
ov=(st('progress/m1')['tt'].get('ov') or {}).get('2026-12-22',{}).get('bd',{})
check('지난 날 저녁 길이 늘어남',ov.get('e',0)>1050,ov)
# 지난 날 할 일 끌어 옮기기(같은 날)
ev("(()=>{const sc=document.getElementById('ttScroll'),t=document.getElementById('tb-gp');sc.scrollTop=t.offsetTop-150;return 1})()");p.wait_for_timeout(300)
b=p.locator('#tb-gp').bounding_box()
p.mouse.move(b['x']+30,b['y']+12);p.mouse.down();p.wait_for_timeout(600);p.mouse.move(b['x']+32,b['y']+20,steps=2);p.mouse.move(b['x']+30,b['y']+80,steps=8);p.mouse.up();p.wait_for_timeout(800)
g=[x for x in st('days/m1_2026-12-22')['goals'] if x['id']=='gp'][0]
check('지난 날 할 일 시간 옮김(완료는 그대로)',g['ts']>840 and g.get('done') and not g.get('mv'),g)
close_dlg(p)
click(p,'[data-act="tt-nav"][data-d="0"]',1000)
# 나눠 넣기
ev("(()=>{const sc=document.getElementById('ttScroll'),t=document.getElementById('tb-gq');sc.scrollTop=t.offsetTop-150;return 1})()");p.wait_for_timeout(300)
click(p,'#tb-gq',800)
check('나눠 넣기 칸',ev("!!document.querySelector('[data-act=\"tt-split\"]')"))
click(p,'[data-act="tt-spd"][data-v="2026-12-26"]',300)
p.fill('[data-draft="ttSpA"]','14:00');p.fill('[data-draft="ttSpB"]','15:30');p.wait_for_timeout(300)
click(p,'[data-act="tt-split"]',800)
d26=st('days/m1_2026-12-26') or {};gs=[x for x in d26.get('goals',[]) if x.get('sp')=='gq']
check('26일에 조각',len(gs)==1 and gs[0]['ts']==840 and gs[0]['te']==930 and gs[0]['text']=='정석 09 예제',d26)
src=[x for x in st('days/m1_2026-12-24')['goals'] if x['id']=='gq'][0]
check('원래 할 일에 묶음 표시',src.get('sp')=='gq')
check('창에 나눠 둔 곳 목록',ev("document.querySelectorAll('.sppl li').length")==2)
check('나눔 표시',ev("!!document.querySelector('#tb-gq.ttspl')"))
click(p,'[data-act="tt-spd"][data-v="2026-12-22"]',300)
p.fill('[data-draft="ttSpA"]','18:30');p.fill('[data-draft="ttSpB"]','20:00');p.wait_for_timeout(300)
click(p,'[data-act="tt-split"]',800)
check('지난 화요일에도 조각',[x for x in st('days/m1_2026-12-22')['goals'] if x.get('sp')=='gq' and x['ts']==1110])
w=ev("(()=>{const b=document.querySelector('#tb-gq'),t=b.querySelector('small');return [getComputedStyle(b).alignContent,getComputedStyle(b).aspectRatio,t.getBoundingClientRect().left-b.getBoundingClientRect().left]})()")
check('칸 모양이 다른 스타일과 안 겹침',w[1]=='auto' and w[2]<14,w)
# 시간 없이 바로: 오늘(당일)과 지난 날
click(p,'[data-act="tt-spd"][data-v="2026-12-24"]',300);click(p,'[data-act="tt-split"]',800)
n=[x for x in st('days/m1_2026-12-24')['goals'] if x.get('sp')=='gq' and x['id']!='gq']
check('시간 없이 오늘에 넣음',len(n)==1 and n[0].get('ts') is None and n[0].get('te') is None,n)
click(p,'[data-act="tt-spd"][data-v="2026-12-22"]',300);click(p,'[data-act="tt-split"]',800)
q=[x for x in st('days/m1_2026-12-22')['goals'] if x.get('sp')=='gq' and x.get('ts') is None]
check('시간 없이 지난 날에 넣음',len(q)==1,q)
p.fill('[data-draft="ttSpA"]','14:00');p.wait_for_timeout(200);click(p,'[data-act="tt-split"]',600)
check('시작만 적으면 안 넣음',len(st('days/m1_2026-12-22')['goals'])==3)
p.fill('[data-draft="ttSpA"]','');close_dlg(p)
check('두 날 위에 칩',ev("!!document.querySelector('#tqc-%s')&&!!document.querySelector('#tqc-%s')"%(n[0]['id'],q[0]['id'])))
click(p,'[data-act="tt-nav"][data-d="-1"]',1000)
ev("(document.getElementById('ttScroll').scrollTop=300,1)");p.wait_for_timeout(300);x0=ev("[document.getElementById('ttScroll').scrollLeft,document.getElementById('ttScroll').scrollTop]")
click(p,'#tqc-'+q[0]['id'],500)
x1=ev("[document.getElementById('ttScroll').scrollLeft,document.getElementById('ttScroll').scrollTop]")
check('칩을 골라도 스크롤 그대로',x0[0]>100 and x0==x1,[x0,x1])
r=ev("(()=>{const sc=document.getElementById('ttScroll');sc.scrollTop=0;document.getElementById('c-tt').scrollIntoView({block:'start'});const c=document.getElementById('tc-2026-12-22').getBoundingClientRect(),s=sc.getBoundingClientRect();return [c.left+c.width/2,s.top+s.height/3]})()")
p.wait_for_timeout(300);p.mouse.click(r[0],r[1]);p.wait_for_timeout(800)
q2=[x for x in st('days/m1_2026-12-22')['goals'] if x['id']==q[0]['id']][0]
check('지난 날 칩을 시간표에 놓음',q2.get('ts') is not None,q2)
click(p,'[data-act="tt-nav"][data-d="0"]',1000);ev("(()=>{const sc=document.getElementById('ttScroll'),t=document.getElementById('tb-gq');sc.scrollTop=t.offsetTop-150;return 1})()");p.wait_for_timeout(300);click(p,'#tb-gq',800)
click(p,'[data-act="tt-spdel"][data-v="2026-12-26|%s"]'%gs[0]['id'],700)
check('조각 빼기',not [x for x in (st('days/m1_2026-12-26') or {}).get('goals',[]) if x.get('sp')=='gq'])
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
