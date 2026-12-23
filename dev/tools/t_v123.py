# v123: 타이머 잠깐 멈추기·다시 시작, 멈춘 동안 안 셈, 멈춘 채 끝내기, 2시간 넘게 멈추면 자동으로 끝냄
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
NOW=datetime.datetime(2026,10,28,10,0,0);T='2026-10-28'
R=Rig()
p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=NOW);close_dlg(p)
p.evaluate("(T)=>{const S=window.__store;S['days/m1_'+T]=Object.assign({},S['days/m1_'+T]||{},{goals:[],mins:{s2:10},manual:{}});window.__fire();}",T);p.wait_for_timeout(400)
click(p,'[data-act="tab"][data-tab="room"]',800)
p.evaluate("()=>{const S=window.__store;S['live/m1']={sid:'s2',start:Date.now()-600000,flushed:Date.now()-600000,cm:0};window.__fire();}");p.wait_for_timeout(500)
check('멈추기 단추',st(p,"!!document.querySelector('[data-act=timer-pause]')"))
click(p,'[data-act="timer-pause"]',500)
L=store(p,'live/m1');check('ps 저장',L and L.get('ps'),L)
check('멈춤 표시',st(p,"!!document.querySelector('.tf.tps')") and st(p,"document.querySelector('#c-timer').textContent").find('잠깐 멈춤')>=0)
# 멈춘 뒤 20분 지난 것처럼: ps를 20분 앞으로
m0=store(p,'days/m1_'+T)['mins'].get('s2')
p.evaluate("()=>{const L=window.__store['live/m1'];['start','flushed','ps'].forEach(k=>L[k]-=1200000);window.__fire();}");p.wait_for_timeout(1500)
t1=st(p,"document.querySelector('#c-timer [data-lv],#c-timer [data-lvf]').textContent")
check('멈춘 시간 표시 그대로(10분)',t1.find('10:0')>=0 or t1.find('0:10')>=0,t1)
check('멈춘 동안 기록 안 함',store(p,'days/m1_'+T)['mins'].get('s2')==m0,m0)
click(p,'[data-act="timer-resume"]',500)
L=store(p,'live/m1');check('다시 시작: ps 없고 20분 미뤄짐',L and not L.get('ps') and abs(L['pt']-1200000)<4000,L)
check('이어서 10분부터',abs((st(p,'Date.now()')-L['start'])-600000)<5000)
click(p,'[data-act="timer-pause"]',400)
click(p,'[data-act="timer-stop"]',700);close_dlg(p)
d=store(p,'days/m1_'+T);check('멈춘 채 끝내기 = 10분',d['mins'].get('s2')==20 and store(p,'live/m1') is None,d)
# 2시간 넘게 멈춤
p.evaluate("()=>{const S=window.__store,n=Date.now();S['live/m1']={sid:'s2',start:n-3*3600000,flushed:n-3*3600000,cm:0,ps:n-2*3600000-5000};window.__fire();}");p.wait_for_timeout(2500);close_dlg(p)
d=store(p,'days/m1_'+T);check('2시간 넘게 멈추면 끝내고 59분 55초 기록',store(p,'live/m1') is None and d['mins'].get('s2')==79 and 54<=d.get('sx',{}).get('s2',0)<=57,d)
# 다른 사람이 멈춘 경우 같이 공부하기 칸
p.evaluate("()=>{const S=window.__store,n=Date.now();S['live/m2']={sid:'s2',start:n-1800000,flushed:n-1800000,cm:0,ps:n-60000};window.__fire();}");p.wait_for_timeout(600)
check('같이 공부하기 멈춤 표시',st(p,"(document.querySelector('#c-tg')||{textContent:''}).textContent").find('잠깐 멈춤')>=0)
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
