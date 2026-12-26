# v141: 고정 일정 하나씩 복사(다른 날, 같은 날 하나 더, 매주 일정에서), 다시 누르면 빠짐
import sys,json,os
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();T='2026-12-26';T2='2026-12-27';T3='2026-12-29'
p=R.open(1180,820,ls={'gbb_note':'9999999999999','gbb_ttspan':'7'},now='2026-12-26T09:10:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
def tt():return json.loads(ev("JSON.stringify(window.__store['progress/m1'].tt)"))
def X(d):return (tt().get('x') or {}).get(d) or []
ev("""(()=>{const S=window.__store,pr=S['progress/m1']=S['progress/m1']||{};pr.tt={b:[{id:'bw',k:'academy',t:'수학 학원',sid:'s2',sids:'s2,s3',d:'0000001',s:1080,e:1200}],x:{'%s':[{id:'w1',k:'self',t:'매그나',s:600,e:840}],'2026-12-28':[{id:'w2',k:'self',t:'매그나',s:600,e:840}]}};window.__fire();return 1})()"""%T)
p.wait_for_timeout(500);click(p,'[data-act="cal-mode"][data-id="tt"]',1200)
cp=lambda d:click(p,'[data-act="ttf-cp"][data-v="%s"]'%d,700)
on=lambda d:ev("document.querySelector('[data-act=\"ttf-cp\"][data-v=\"%s\"]').getAttribute('aria-pressed')"%d)=='true'
click(p,'#tb-w1-'+T,600)
cp(T2);a=X(T2);check('내일로 복사',len(a)==1 and a[0]['t']=='매그나' and a[0]['k']=='self' and a[0]['s']==600 and a[0]['e']==840 and len(X(T))==1,a)
check('창 그대로, 칩 켜짐',on(T2))
if os.environ.get('SHOT'):p.locator('#ttcp').scroll_into_view_if_needed();p.wait_for_timeout(300);p.screenshot(path=os.environ['SHOT'])
cp(T3);check('또 다른 날',len(X(T3))==1)
cp(T3);check('다시 누르면 빠짐',not X(T3),X(T3))
cp('2026-12-28');check('이미 있으면 안 겹치고 안 지움',[q['id'] for q in X('2026-12-28')]==['w2'],X('2026-12-28'))
cp(T);a=X(T);check('이 날에 하나 더(바로 뒤)',len(a)==2 and a[1]['s']==840 and a[1]['e']==1080,a)
close_dlg(p)
check('시간표에 보임',ev("document.querySelectorAll('#tc-%s .ttbg').length"%T2)==1)
click(p,'#tb-bw-'+T,600);cp(T2);a=[q for q in X(T2) if q['k']=='academy'];check('매주 학원을 하루로 복사(과목도)',len(a)==1 and a[0].get('sids')=='s2,s3' and a[0]['s']==1080,a)
check('매주 시간표는 그대로',tt()['b'][0]['d']=='0000001')
close_dlg(p)
click(p,'#banner [data-act="undo"]',800);check('되돌리기',len(X(T2))==1,X(T2))
p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(700);ev("(()=>{const e=document.querySelector('#tb-w1-%s');e.click();return 1})()"%T);p.wait_for_timeout(700)
check('휴대폰 넘침 없음',ev("!!document.querySelector('#ttcp')&&document.querySelector('.dialog').scrollWidth<=document.querySelector('.dialog').clientWidth+1"))
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
