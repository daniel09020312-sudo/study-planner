# v129: 시간대에 직접 넣기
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
S['days/m1_2026-12-23']={goals:[],mins:{s2:120},hh:{h9:{s2:60},h10:{s2:60}}};
S['days/m1_2026-12-24']={goals:[],mins:{s2:60},tl:{ka:{s:'s2',a:t(24,13,0),b:t(24,14,0)}}};
S['x/days|m1_2026-12-23']='c'+Math.random();S['x/days|m1_2026-12-24']='c'+Math.random();window.__fire();}""")
p.wait_for_timeout(800);click(p,'[data-act="tab"][data-tab="report"]',1200)
def add(d,sid,a,b):
    click(p,'[data-act="tl-addopen"][data-v="%s"]'%d,700)
    click(p,'[data-act="tla-set"][data-v="%s"]'%sid,300)
    p.fill('[data-draft="tlaA"]',a);p.fill('[data-draft="tlaB"]',b);p.wait_for_timeout(300)
# 겹침은 막힘
add('2026-12-24','s1','13:30','14:30')
check('겹치면 넣기 막힘',p.evaluate("()=>document.querySelector('[data-act=\"tla-go\"]').disabled") and '겹칩니다' in p.inner_text('.dialog'))
p.fill('[data-draft="tlaA"]','15:00');p.fill('[data-draft="tlaB"]','16:20');p.wait_for_timeout(300)
click(p,'[data-act="tla-go"]',800)
d=store(p,'days/m1_2026-12-24')
check('타이머 80분과 시각(v130)',d['mins'].get('s1')==80 and not d.get('manual',{}).get('s1') and d.get('hh',{}).get('h15',{}).get('s1')==60 and any(x.get('m')==2 and round((x['b']-x['a'])/60000)==80 for x in d['tl'].values()),d)
t=p.inner_text('[id^=c-rtl]')
check('리포트에 15:00 ~ 16:20 직접','15:00 ~ 16:20' in t and '직접' in t)
# 수요일(시간대만 있는 날)에 밤 23:00~01:30
add('2026-12-23','s2','23:00','01:30');click(p,'[data-act="tla-go"]',800)
d=store(p,'days/m1_2026-12-23')
check('자정 넘는 시각 150분',d['mins'].get('s2')==270 and d['hh'].get('h23',{}).get('s2')==60 and d['hh'].get('h1',{}).get('s2')==30,d)
t=p.inner_text('[id^=c-rtl]')
check('시간대 막대와 직접 시각 함께','23:00 ~ 1:30' in t and '흐린 칸' in t,t[:400])
# 직접 넣은 것 지우기
k=[k for k,x in store(p,'days/m1_2026-12-24')['tl'].items() if x.get('m')][0]
sel='[data-act="tl-del"][data-v="2026-12-24|%s"]'%k
click(p,sel,400);click(p,sel,700)
d=store(p,'days/m1_2026-12-24')
check('직접 넣은 것 지우면 빠지고 다른 것은 그대로',not d['mins'].get('s1') and 'h15' not in d.get('hh',{}) and d['mins'].get('s2')==60,d)
# 미래 시각 막힘
add('2026-12-24','s1','21:00','22:00')
check('아직 안 온 시각 막힘','아직' in p.inner_text('.dialog'))
check('no errors',not R.errors,R.errors)
close_dlg(p);p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(500)
p.query_selector('[id^=c-rtl]').screenshot(path='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/rtl3.png')
R.close()
# 예전(v129) 직접 입력 구간은 한 번 타이머 시간으로 옮김
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,20,30));close_dlg(p)
p.evaluate("""()=>{const S=window.__store;const a=new Date(2026,11,22,18,0).getTime();S['days/m1_2026-12-22']={goals:[],mins:{s2:30},manual:{s2:90},tl:{mx:{s:'s2',a:a,b:a+60*60000,m:1}}};S['x/days|m1_2026-12-22']='d'+Math.random();window.__fire();}""")
p.wait_for_timeout(1500);click(p,'[data-act="tab"][data-tab="report"]',1500)
d=store(p,'days/m1_2026-12-22')
check('m:1 -> mins 옮김',d['mins'].get('s2')==90 and d.get('manual',{}).get('s2')==30 and d['tl']['mx'].get('m')==2 and d.get('hh',{}).get('h18',{}).get('s2')==60,d)
check('no errors 2',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
