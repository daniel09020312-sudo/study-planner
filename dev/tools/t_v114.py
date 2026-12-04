# v114 한글 조합 중 엔터(Safari: isComposing 엔터 한 번 + compositionend)도 보내지고, 크롬처럼 조합 엔터 뒤 보통 엔터가 또 와도 한 번만
import sys,datetime
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
pre="(function(){var t=setInterval(function(){var S=window.__store;if(!S)return;S['quiz/q1']={mid:'m2',kind:'quiz',q:'문제 하나',a:'답',at:Date.now()-60000};clearInterval(t);},2);})();"
R=Rig();p=R.open(390,844,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,4,15,0,0),pre=pre);close_dlg(p);p.wait_for_timeout(500)
p.evaluate("()=>document.querySelector('[data-act=tab][data-tab=board]').click()");p.wait_for_timeout(800)
def n():return p.evaluate("()=>Object.keys(window.__store).filter(k=>k.startsWith('replies/')).length")
def typ(t):
    p.evaluate("""t=>{var i=document.querySelector('[data-draft^="rep:"]');i.focus();i.value=t;i.dispatchEvent(new Event('input',{bubbles:true}));}""",t)
# Safari 방식
typ('사파리 댓글')
p.evaluate("""()=>{var i=document.querySelector('[data-draft^="rep:"]');i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,bubbles:true,cancelable:true}));i.dispatchEvent(new CompositionEvent('compositionend',{bubbles:true,data:'글'}));}""")
p.wait_for_timeout(500)
check('safari composing enter sends',n()==1,n())
# 크롬 방식: 조합 엔터 + compositionend + 보통 엔터 -> 한 번
typ('크롬 댓글')
p.evaluate("""()=>{var i=document.querySelector('[data-draft^="rep:"]');i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,bubbles:true,cancelable:true}));i.dispatchEvent(new CompositionEvent('compositionend',{bubbles:true,data:'글'}));i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}));}""")
p.wait_for_timeout(500)
check('chrome sends once',n()==2,n())
# 아이패드: 조합 엔터만 오고 compositionend 없음 -> 300ms 안에 보내짐
typ('아이패드 댓글')
p.evaluate("""()=>{var i=document.querySelector('[data-draft^="rep:"]');i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,bubbles:true,cancelable:true}));}""")
p.wait_for_timeout(600)
check('ipad composing enter only',n()==3,n())
# keyup 방식
typ('키업 댓글')
p.evaluate("""()=>{var i=document.querySelector('[data-draft^="rep:"]');i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',isComposing:true,bubbles:true,cancelable:true}));i.dispatchEvent(new KeyboardEvent('keyup',{key:'Enter',bubbles:true}));}""")
p.wait_for_timeout(600)
check('keyup once',n()==4,n())
# 보통 엔터
typ('그냥 엔터');p.keyboard.press('Enter');p.wait_for_timeout(400)
check('plain enter',n()==5,n())
check('texts',sorted(p.evaluate("()=>Object.keys(window.__store).filter(k=>k.startsWith('replies/')).map(k=>window.__store[k].text)"))==sorted(['사파리 댓글','크롬 댓글','아이패드 댓글','키업 댓글','그냥 엔터']))
check('enterkeyhint send',p.evaluate("()=>document.querySelector('[data-draft^=\"rep:\"]').getAttribute('enterkeyhint')")=='send')
print('errors',R.errors);check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
# v115: S.draft가 비어도 입력 칸 글로 보냄, 비면 안내, 끌기 표시가 남아도 풀림
R=Rig();p=R.open(1180,900,ls={'gbb_note':'9999999999999','gbb_test':'1'},now=datetime.datetime(2026,12,4,15,0,0),pre=pre);close_dlg(p);p.wait_for_timeout(500)
p.evaluate("()=>document.querySelector('[data-act=tab][data-tab=board]').click()");p.wait_for_timeout(800)
p.evaluate("""()=>{var i=document.querySelector('[data-draft^="rep:"]');i.value='입력 칸에서 읽기';}""")
p.evaluate("()=>document.querySelector('[data-act=reply]').click()");p.wait_for_timeout(500)
check('reads input value',n()==1,n())
p.evaluate("()=>document.querySelector('[data-act=reply]').click()");p.wait_for_timeout(300)
check('empty shows notice',p.evaluate("()=>(document.getElementById('banner')||{}).textContent").find('적어 주세요')>=0)
print('errors',R.errors);check('no errors v115',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
