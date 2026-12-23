# v125: 타이머 분은 실제로 흐른 날(새벽 5시 기준)에 적음. 앱을 늦게 열거나 새벽 5시를 넘겨 끝내도 전날 몫은 전날로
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
W,T='2026-12-23','2026-12-24'
def mins(p,d,s='s2'):return ((store(p,'days/m1_'+d) or {}).get('mins') or {}).get(s,0)
def run(now,start_h,start_m,stop=False):
    R=Rig()
    p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=now);close_dlg(p)
    p.evaluate("()=>{const S=window.__store;Object.keys(S).forEach(k=>{if(k.startsWith('days/m1_')||k.startsWith('flags/'))delete S[k];});window.__fire();}")
    p.evaluate("([h,m])=>{const S=window.__store,d=new Date(2026,11,23,h,m,0).getTime();S['live/m1']={sid:'s2',start:d,flushed:d,cm:0};window.__fire();}",[start_h,start_m]);p.wait_for_timeout(2500)
    if stop:click(p,'[data-act="tab"][data-tab="room"]',800);click(p,'[data-act="timer-stop"]',900);close_dlg(p)
    return R,p
# 1) 수 23:00에 켜고 앱을 닫았다가 목 08:30에 열면 5시간(23~04시)은 모두 수요일
R,p=run(datetime.datetime(2026,12,24,8,30),23,0)
check('5시간 자동 끝: 모두 수요일',mins(p,W)==300 and mins(p,T)==0 and store(p,'live/m1') is None,(mins(p,W),mins(p,T)))
fl=[v for k,v in st(p,"window.__store").items() if k.startswith('flags/')] if False else json.loads(st(p,"JSON.stringify(Object.entries(window.__store).filter(([k])=>k.startsWith('flags/')).map(e=>e[1]))"))
check('확인 필요 표시의 날짜도 수요일',fl and fl[0].get('cd',{}).get(W)==300,fl)
R.close()
# 2) 목 새벽 3시(수요일 몫)에 켜고 08:30에 열면 3~5시 120분은 수, 5~8시 180분은 목
R,p=run(datetime.datetime(2026,12,24,8,30),24*1+3,0)
check('새벽 5시로 나눔 120/180',mins(p,W)==120 and mins(p,T)==180,(mins(p,W),mins(p,T)))
R.close()
# 3) 목 새벽 4시에 켜고 6시에 끝내기: 60/60
R,p=run(datetime.datetime(2026,12,24,6,0),24+4,0,stop=True)
check('끝내기도 나눔 60/60',mins(p,W)==60 and mins(p,T)==60,(mins(p,W),mins(p,T)))
hh=(store(p,'days/m1_'+T) or {}).get('hh',{})
check('목요일 시간대는 5시대',hh.get('h5',{}).get('s2')==60,hh)
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
