# v127: 과목별 공부 시각 구간(day.tl)과 리포트 '날마다 공부한 시각'
import sys,datetime,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
def store(p,k):return json.loads(p.evaluate("()=>JSON.stringify(window.__store[%s]||null)"%json.dumps(k)))
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
T='2026-12-24'
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,20,30));close_dlg(p)
p.evaluate("()=>{const S=window.__store;Object.keys(S).forEach(k=>{if(k.startsWith('days/m1_'))delete S[k];});const d=new Date(2026,11,24,19,0,0).getTime();S['live/m1']={sid:'s2',start:d,flushed:d,cm:0};window.__fire();}")
p.wait_for_timeout(2500)
click(p,'[data-act="tab"][data-tab="room"]',800);click(p,'[data-act="timer-stop"]',900);close_dlg(p)
tl=(store(p,'days/m1_'+T) or {}).get('tl') or {}
v=list(tl.values())
check('구간 하나 19:00~20:30',len(v)==1 and v[0]['s']=='s2' and round((v[0]['b']-v[0]['a'])/60000)==90,v)
# 같은 과목이 이어서 (flush 두 번) 합쳐지는지: 직접 tlAdd
p.evaluate("()=>{}")
# 다른 과목 구간을 기록에 넣고 리포트 확인
p.evaluate("()=>{const S=window.__store,k='days/m1_2026-12-24',d=S[k];const a=new Date(2026,11,24,21,10).getTime();d.tl.kz={s:'s1',a:a,b:a+45*60000};d.mins.s1=45;S['x/days|m1_2026-12-24']='zz'+Math.random();window.__fire();}")
p.wait_for_timeout(800)
click(p,'[data-act="tab"][data-tab="report"]',1200)
t=p.evaluate("()=>{const c=document.querySelector('[id^=c-rtl]');return c?c.textContent:''}")
check('리포트 칸에 시각','19:00 ~ 20:30' in t and '21:10 ~ 21:55' in t,t[:300])
check('막대 2개',p.evaluate("()=>document.querySelectorAll('[id^=c-rtl] .tlbar em').length")==2)
# 시간 빼기 30분: s2 구간이 20:00까지로
click(p,'[data-act="tab"][data-tab="room"]',800)
p.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.includes('공부 시간 빼기'));b.click()}");p.wait_for_timeout(600)
click(p,'[data-act="trim-set"][data-k="sid"][data-v="s2"]',300) if p.query_selector('[data-act="trim-set"][data-k="sid"][data-v="s2"]') else None
click(p,'[data-act="trim-set"][data-v="30"]',300);click(p,'[data-act="trim-go"]',600)
click(p,'[data-act="tab"][data-tab="report"]',1000)
p.wait_for_timeout(600)
v=[x for x in ((store(p,'days/m1_'+T) or {}).get('tl') or {}).values() if x['s']=='s2']
check('빼면 구간도 줄어듦 60분',len(v)==1 and round((v[0]['b']-v[0]['a'])/60000)==60,v)
p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(600)
ov=p.evaluate("()=>{const c=document.querySelector('[id^=c-rtl]');return c?c.scrollWidth>c.clientWidth+2:true}")
check('휴대폰 폭에서 넘치지 않음',not ov)
p.query_selector('[id^=c-rtl]').screenshot(path='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/rtl.png')
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
