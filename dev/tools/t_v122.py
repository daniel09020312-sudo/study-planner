# v122: 개인용 방 상점은 잉크 없이 모두 열림, 이모티콘·칭호 장식은 뺌. 팀 방은 그대로
import sys,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
R=Rig()
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now='2026-12-23T10:00:00+09:00');close_dlg(p)
def ev(js):return p.evaluate('()=>'+js)
def shop():
    ev("document.getElementById('shopBtn').click()");p.wait_for_timeout(600)
    return ev("(()=>{const d=document.querySelector('#dlg-shop');return d?{cats:[...d.querySelectorAll('[data-act=shop-cat]')].map(b=>b.dataset.v),buy:d.querySelectorAll('.shbuy').length,use:d.querySelectorAll('[data-act=shop-use]').length,hid:d.querySelectorAll('.shi.hid').length,wallet:!!d.querySelector('.wallet'),n:d.querySelectorAll('.shi').length}:null})()")
t=shop();print('team',t)
check('팀 방: 잉크와 이모티콘',t and t['wallet'] and 'stk' in t['cats'] and t['buy']>0,t)
close_dlg(p)
ev("(()=>{window.__store['meta/config'].solo=1;window.__fire();})()");p.wait_for_timeout(900)
s=shop();print('solo',s)
check('개인용: 잉크 없음, 이모티콘·칭호 없음',s and not s['wallet'] and s['cats']==['look','color','timer','ring'],s)
check('개인용: 사기·히든 잠금 없음',s['buy']==0 and s['hid']==0 and s['use']>0,s)
for c in ['look','color','timer','ring']:
    ev("document.querySelector('#dlg-shop [data-act=shop-cat][data-v=%s]').click()"%c);p.wait_for_timeout(300)
    r=ev("(()=>{const d=document.querySelector('#dlg-shop');return {buy:d.querySelectorAll('.shbuy').length,hid:d.querySelectorAll('.shi.hid').length,n:d.querySelectorAll('.shi').length}})()")
    check('개인용 '+c+' 모두 열림',r['buy']==0 and r['hid']==0 and r['n']>3,r)
# 히든 방 꾸미기 하나 써 보기
ev("document.querySelector('#dlg-shop [data-act=shop-cat][data-v=look]').click()");p.wait_for_timeout(300)
ev("document.querySelector('#dlg-shop [data-act=shop-use][data-id=\"c:aurora\"]').click()");p.wait_for_timeout(500)
check('히든 오로라 쓰기',ev("localStorage.getItem('gbb_concept')")=='aurora')
ev("document.querySelector('#dlg-shop [data-act=shop-cat][data-v=ring]').click()");p.wait_for_timeout(300)
ev("document.querySelector('#dlg-shop [data-act=shop-use][data-id=\"r:galaxy\"]').click()");p.wait_for_timeout(600)
check('히든 테두리 쓰기',ev("((window.__store['progress/m1']||{}).deco||{}).r")=='galaxy' and ev("!!document.querySelector('#meBtn .rg-galaxy')"))
spent=ev("JSON.stringify(((window.__store['progress/m1']||{}).shop||{}).own||{})");check('잉크 안 씀(산 기록 없음)',spent in ('{}',),spent)
p.screenshot(path='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/v122.png')
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
