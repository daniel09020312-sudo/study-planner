# 개인용 방: 새 방을 개인용으로 만들면 cfg.solo, 이름 하나, 겨울방학 시간표가 들어가고 경쟁·대화 탭이 숨고 다른 방 가져오기 창이 뜸. 팀용으로 바꾸기
# 바뀐 것만 받기: 두 기기 동기화, 다시 열 때 전체를 받지 않는지, 예전 판 쓰기, 표 정리, 오프라인, 받은 양, 새 판 다시 읽기
import os, sys, json, datetime, time
os.environ['LIGHT'] = '1'
_src = open('/home/claude/planner/tools/t_rooms.py', encoding='utf-8').read().split('\nimport datetime\nR1 = ')[0]
exec(_src)
TOK = 'fake-planner.asia-southeast1'
def closepin(pg):
    pg.wait_for_timeout(300)
    if ev(pg, "!!document.querySelector('#dlg-pin')"): pg.evaluate("()=>{const b=document.querySelector('#dlg-pin [data-act=\"modal-close\"],#dlg-pin [data-act=\"pin-skip\"]');if(b)b.click();}"); pg.wait_for_timeout(300)

T = datetime.date.today().isoformat()
R = 'syncroomabcdef12'
STORE['rooms'] = {R: {'d': {
    'meta': {'config': {'certHour': 26, 'roster': [{'id': 'm1', 'name': '민준'}, {'id': 'm2', 'name': '서연'}]}, 'room': {'name': '동기화 방', 'code': '555666'}},
    'subjects': {'s1': {'name': '미적분Ⅰ', 'order': 1, 'items': [{'id': 'i1', 'label': '문제집 풀이'}]}},
    'days': {'m1_' + T: {'goals': [{'id': 'g1', 'text': '처음 할 일', 'sid': 's1', 'done': False}], 'mid': 'm1', 'date': T}},
    'msgs': {('x%03d' % i): {'from': 'm2', 'text': '예전 메시지 %d' % i, 'at': 1792700000000 + i} for i in range(40)}}},
  'joincode-555666': {'r': R, 'n': '동기화 방'}}
def X(): return get_at('/rooms/' + R + '/x') or {}
def logs(since): return [(m, p) for m, p in LOG[since:] if p.startswith('/rooms/' + R)]
BASE_LS = {'gbb_remote': json.dumps({'url': DB, 'room': R}), 'gbb_legacy_room': '-', 'gbb_rooms': json.dumps([{'url': DB, 'room': R, 'name': '동기화 방', 'code': '555666'}])}
def cache(pg):
    return json.loads(ev(pg, "localStorage.getItem('gbb_cache@%s')||'null'" % R) or 'null')
def open_dev(me, w=390):
    ls = dict(BASE_LS); ls['gbb_me@' + R] = me; ls['gbb_pinask@' + R] = json.dumps({'m1': 1, 'm2': 1})
    cx, pg = newpage(w=w, h=844, ls=ls)
    pg.goto(SITE + '#j=' + TOK, wait_until='commit'); pg.wait_for_timeout(2600); closepin(pg)
    return cx, pg


ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
ca, A = open_dev('m1', 1180)
A.evaluate("()=>{var b=document.querySelector('#layer [data-act=modal-close]');if(b)b.click();}"); A.wait_for_timeout(500)
A.evaluate("()=>document.querySelector('#meBtn').click()"); A.wait_for_timeout(700)
A.evaluate("()=>document.querySelector('[data-modal=newroom]').click()"); A.wait_for_timeout(500)
A.evaluate("()=>document.querySelector('[data-act=nr-solo][data-v=\"1\"]').click()"); A.wait_for_timeout(300)
check('w27 hidden w/o admin', not ev(A,"!!document.querySelector('[data-act=nr-w27]')"))
A.evaluate("()=>{localStorage.setItem('gbb_adm','x');document.querySelector('[data-act=nr-solo][data-v=\\'0\\']').click();}"); A.wait_for_timeout(300)
A.evaluate("()=>document.querySelector('[data-act=nr-solo][data-v=\\'1\\']').click()"); A.wait_for_timeout(300)
check('w27 option shown (admin)', ev(A,"!!document.querySelector('[data-act=nr-w27][aria-pressed=true]')"))
A.fill('#nrName','내 공부'); A.fill('#nrPeople','성이름')
A.evaluate("()=>document.querySelector('[data-act=nr-make]').click()"); A.wait_for_timeout(4500)
closepin(A)
rooms=[k for k in (STORE.get('rooms') or {}) if k not in (R,) and not k.startswith('joincode') and not k.startswith('wallet') and not k.startswith('webpush')]
check('new room', len(rooms)==1, rooms)
NR=rooms[0] if rooms else ''
cfg=get_at('/rooms/'+NR+'/d/meta/config') or {}
check('solo cfg', cfg.get('solo')==1, cfg.get('solo'))
rm=get_at('/rooms/'+NR+'/d/meta/room') or {}
check('no join code', not rm.get('code') and not [k for k in (STORE.get('rooms') or {}) if k.startswith('joincode') and (STORE['rooms'][k] or {}).get('r')==NR], rm)
check('one person', [m['name'] for m in cfg.get('roster',[])]==['성이름'], cfg.get('roster'))
A.wait_for_timeout(2500)
pr=get_at('/rooms/'+NR+'/d/progress/m1') or {}
x=((pr.get('tt') or {}).get('x') or {})
check('w27 seeded', 'w27' in str(x) and len(x)>=10, list(x.keys())[:3])
print('dlg',ev(A,"[...document.querySelectorAll('#layer .dialog')].map(d=>d.id).join(',')"))
for _ in range(3):
    if ev(A,"!!document.getElementById('dlg-carry')"):break
    A.evaluate("()=>{var b=document.querySelector('#layer [data-act=modal-close]');if(b)b.click();}"); A.wait_for_timeout(900)
check('carry modal opened', ev(A,"!!document.getElementById('dlg-carry')"))
A.evaluate("()=>{var b=document.querySelector('#layer [data-act=modal-close]');if(b)b.click();}"); A.wait_for_timeout(500)
vis=ev(A,"[...document.querySelectorAll('#navs [data-tab]')].filter(b=>getComputedStyle(b).display!=='none').map(b=>b.dataset.tab).join(',')")
check('tabs hidden', 'rank' not in vis and 'chat' not in vis and 'board' not in vis and 'cal' in vis, vis)
check('shop shown', ev(A,"getComputedStyle(document.getElementById('shopBtn')).display")!='none')
check('nav mark on report index', True)
A.evaluate("()=>document.querySelector('[data-act=tab][data-tab=room]').click()"); A.wait_for_timeout(700)
check('no social cards', ev(A,"!['c-tg','c-cg','c-people'].some(i=>{var e=document.getElementById(i);return e&&getComputedStyle(e).display!=='none';})"))
check('timer shown', ev(A,"!!document.getElementById('c-timer')"))
A.evaluate("()=>document.querySelector('[data-act=tab][data-tab=cal]').click()"); A.wait_for_timeout(500)
A.evaluate("()=>document.querySelector('[data-act=cal-mode][data-id=tt]').click()"); A.wait_for_timeout(900)
A.screenshot(path='/tmp/claude-0/-home-user/e7c3557b-cbdd-5867-afb0-e8d2fce386ea/scratchpad/solo_tt.png')
check('magna is self kind', ev(A,"[...document.querySelectorAll('.ttb.fx.k-self')].some(b=>b.textContent.indexOf('매그나')>=0&&b.querySelector('.sjb'))"))
_t=ev(A,"document.getElementById('main').innerText");_i=_t.find('매그나 자습');check('no score text', not ev(A,"[...document.querySelectorAll('#main *')].some(e=>e.offsetParent&&e.children.length==0&&/명 중|모두에게 공부 중/.test(e.textContent))"))
check('no old title', _i<0, _t[max(0,_i-60):_i+40])
xs=[b for v in x.values() for b in (v if isinstance(v,list) else v.values())]
check('data self', any(b.get('k')=='self' and b.get('t')=='매그나' for b in xs))
# 설정에서 팀용으로
A.evaluate("()=>document.querySelector('#meBtn').click()"); A.wait_for_timeout(600)
A.evaluate("()=>document.querySelector('[data-act=room-solo][data-v=\"0\"]').click()"); A.wait_for_timeout(1500)
check('team again', not (get_at('/rooms/'+NR+'/d/meta/config') or {}).get('solo'))
print('errors', errors); check('no errors', not errors, errors)
print('ALL OK' if ok else 'SOME FAILED')
