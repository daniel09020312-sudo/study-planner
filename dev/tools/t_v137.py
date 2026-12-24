# v137: 노동요 지우기(웹, 개인용 방): 줄에 바로, 방장은 남의 곡도, 되돌리기, 듣는 중 지움. 방장 아니면 남의 곡 단추 없음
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

NOW=int(time.time()*1000)
STORE['rooms'][R]['d']['songs']={'a1':{'mid':'m1','title':'내 곡','url':'https://youtu.be/abcdef12345','at':NOW-9000},'a2':{'mid':'m1','title':'글만','url':'','at':NOW-8000},'b1':{'mid':'m9','title':'남의 곡','url':'','at':NOW-7000}}
STORE['rooms'][R]['d']['meta']['config']['solo']=1
STORE['rooms'][R]['d']['progress']={'m1':{'now':{'id':'a1','at':NOW}}}
ca,A=open_dev('m1',1180)
A.evaluate("()=>{var b=document.querySelector('#layer [data-act=modal-close]');if(b)b.click();}");A.wait_for_timeout(400)
A.click('[data-tab="room"]');A.wait_for_timeout(900)
songs=lambda:sorted((get_at('/rooms/'+R+'/d/songs') or {}).keys())
A.click('#sg-a1 [data-act=song-play]');A.wait_for_timeout(600)
for sid in ['a1','b1']:
    A.click('#sg-%s [data-act=song-del]'%sid);A.wait_for_timeout(500)
    check(sid+' 한 번은 확인만','지울까요' in ev(A,"document.querySelector('#sg-%s [data-act=song-del]').textContent"%sid) and sid in songs())
    if sid=='a1' and os.environ.get('SHOT'):A.screenshot(path=os.environ['SHOT'])
    A.click('#sg-%s [data-act=song-del]'%sid);A.wait_for_timeout(1300)
    check(sid+' 지워짐',sid not in songs() and not ev(A,"!!document.querySelector('#sg-%s')"%sid),songs())
    if sid=='a1':
        check('플레이어 닫힘·듣는 중 지움',not ev(A,"!!document.querySelector('#songDock iframe')") and not ((get_at('/rooms/'+R+'/d/progress/m1') or {}).get('now')))
A.evaluate("()=>document.querySelector('#banner [data-act=undo]').click()");A.wait_for_timeout(1300)
check('되돌리기','b1' in songs(),songs())
STORE['rooms'][R]['d']['meta']['config']['solo']=0
STORE['rooms'][R].pop('x',None)
cb,B=open_dev('m2',390)
B.evaluate("()=>{var b=document.querySelector('#layer [data-act=modal-close]');if(b)b.click();}");B.wait_for_timeout(400)
B.evaluate("()=>document.querySelector('[data-tab=room]').click()");B.wait_for_timeout(900)
check('방장 아니면 남의 곡 지우기 없음',ev(B,"!!document.querySelector('#sg-a2')&&!document.querySelector('[data-act=song-del]')"))
check('휴대폰 폭 넘침 없음',ev(B,"document.documentElement.scrollWidth<=innerWidth"))
print('ALL OK' if ok else 'SOME FAILED')
