# v139: 아날로그 초침 = 숫자의 초 (스톱워치, 목표 시간, 뽀모도로, 멈춤), 초마다 하나씩
import sys,os
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_tstyle':'analog'},now='2026-12-24T19:35:00+09:00');close_dlg(p)
click(p,'[data-act="tab"][data-tab="room"]',900)
SAMPLE="""()=>new Promise(r=>{const out=[];const t0=performance.now();const iv=setInterval(()=>{const f=document.querySelector('#c-timer .tf.analog');if(f){const t=f.querySelector('.tt').textContent,a=+f.querySelector('.ansec').getAttribute('transform').match(/rotate\\(([\\d.]+)/)[1];out.push([t,a]);}if(performance.now()-t0>5200){clearInterval(iv);r(out);}},40);})"""
for name,L in [('스톱워치',"{start:Date.now()-1230900}"),('목표',"{mode:'goal',g:50,start:Date.now()-1230900}"),('뽀모도로',"{mode:'pomo',f:25,b:5,start:Date.now()-1230900}"),('멈춤',"{start:Date.now()-1230900,ps:Date.now()-400}")]:
    p.evaluate("()=>{const L=%s;L.sid='s2';L.flushed=L.start+1200000;L.cm=20;window.__store['live/m1']=L;window.__fire();}"%L);p.wait_for_timeout(1300)
    if name=='스톱워치' and not p.query_selector('#c-timer .tf.analog'):print(p.evaluate("()=>document.querySelector('#c-timer .tf').className"),p.evaluate("()=>Object.keys(localStorage).join()"))
    a=p.evaluate(SAMPLE);bad=[x for x in a if int(x[0].split(':')[-1])*6!=round(x[1],2)]
    secs=[];[secs.append(x[0]) for x in a if not secs or secs[-1]!=x[0]]
    v=[int(s.split(':')[-1]) for s in secs];step=all((v[i+1]-v[i])%60 in(1,59) for i in range(len(v)-1))
    check(name+' 초침=숫자',len(a)>50 and not bad,(len(a),bad[:3]))
    check(name+' 한 초씩',(len(secs)==1) if name=='멈춤' else (len(secs)>=5 and step),secs)
    if name=='스톱워치' and os.environ.get('SHOT'):p.locator('#c-timer').screenshot(path=os.environ['SHOT'])
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
