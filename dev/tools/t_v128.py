# v128: 리포트 '날마다 공부한 시각'에서 구간 지우기, 어느 날이든 시간 빼기, 되돌리기
import sys,datetime,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
def store(p,k):return json.loads(p.evaluate("()=>JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,20,30));close_dlg(p)
p.evaluate("""()=>{const S=window.__store;Object.keys(S).forEach(k=>{if(k.startsWith('days/m1_'))delete S[k];});
const t=(d,h,m)=>new Date(2026,11,d,h,m).getTime();
S['days/m1_2026-12-24']={goals:[],mins:{s2:140,s1:30},hh:{h6:{s2:60},h7:{s2:60},h8:{s2:20},h19:{s1:30}},tl:{ka:{s:'s2',a:t(24,6,0),b:t(24,8,20)},kb:{s:'s1',a:t(24,19,0),b:t(24,19,30)}}};
S['days/m1_2026-12-22']={goals:[],mins:{s2:459}};
S['x/days|m1_2026-12-24']='a'+Math.random();S['x/days|m1_2026-12-22']='a'+Math.random();window.__fire();}""")
p.wait_for_timeout(800)
click(p,'[data-act="tab"][data-tab="report"]',1200)
sel='[data-act="tl-del"][data-v="2026-12-24|ka"]'
click(p,sel,400)
check('첫 누름은 확인만',(store(p,'days/m1_2026-12-24')['mins'].get('s2'))==140)
check('정말 지우기 표시','정말' in p.inner_text(sel))
click(p,sel,700)
d=store(p,'days/m1_2026-12-24')
check('지우면 분·시간대·구간 빠짐',d['mins'].get('s2') is None and 'h6' not in (d.get('hh') or {}) and 'ka' not in d.get('tl',{}) and d['mins'].get('s1')==30,d)
click(p,'[data-act="undo"]',700)
d=store(p,'days/m1_2026-12-24')
check('되돌리기',d['mins'].get('s2')==140 and 'ka' in d.get('tl',{}),d.get('mins'))
# 화요일(마감 지남) 시간 빼기
click(p,'[data-act="tl-trim"][data-v="2026-12-22"]',700)
t=p.evaluate("()=>document.querySelector('.dialog').textContent")
check('창에 12/22(화)','12/22(화)' in t,t[:80])
p.fill('[data-draft="trimN"]','180');p.wait_for_timeout(300)
click(p,'[data-act="trim-go"]',800)
check('화요일에서 180분 빠짐',store(p,'days/m1_2026-12-22')['mins'].get('s2')==279,store(p,'days/m1_2026-12-22'))
check('no errors',not R.errors,R.errors)
p.query_selector('[id^=c-rtl]').screenshot(path='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/rtl2.png')
R.close();print('ALL OK' if ok else 'SOME FAILED')
# 옮기기: 목요일 미적분 70분을 수요일 17:00로
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,9,55));close_dlg(p)
p.evaluate("""()=>{const S=window.__store;Object.keys(S).forEach(k=>{if(k.startsWith('days/m1_'))delete S[k];});
S['days/m1_2026-12-24']={goals:[],mins:{s2:140},hh:{h5:{s2:60},h6:{s2:60},h7:{s2:20}}};S['days/m1_2026-12-23']={goals:[],mins:{s2:300}};
S['x/days|m1_2026-12-24']='b'+Math.random();S['x/days|m1_2026-12-23']='b'+Math.random();window.__fire();}""")
p.wait_for_timeout(800);click(p,'[data-act="tab"][data-tab="report"]',1200)
click(p,'[data-act="tl-trim"][data-v="2026-12-24"]',700)
click(p,'[data-act="trim-set"][data-k="to"][data-v="2026-12-23"]',500)
p.fill('[data-draft="trimN"]','70');p.fill('[data-draft="trimAt"]','17:00');p.wait_for_timeout(300)
click(p,'[data-act="trim-go"]',900)
a=store(p,'days/m1_2026-12-24');b=store(p,'days/m1_2026-12-23')
check('목 70분 빠짐',a['mins'].get('s2')==70,a)
check('수 70분 더해지고 17:00~18:10',b['mins'].get('s2')==370 and b.get('hh',{}).get('h17',{}).get('s2')==60 and b.get('hh',{}).get('h18',{}).get('s2')==10 and any(round((x['b']-x['a'])/60000)==70 for x in b.get('tl',{}).values()),b)
t=p.evaluate("()=>document.querySelector('[id^=c-rtl]').textContent")
check('리포트에 17:00 ~ 18:10','17:00 ~ 18:10' in t)
click(p,'[data-act="undo"]',700)
check('되돌리기 둘 다',store(p,'days/m1_2026-12-24')['mins'].get('s2')==140 and store(p,'days/m1_2026-12-23')['mins'].get('s2')==300)
check('no errors 2',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
