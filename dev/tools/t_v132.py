# v132: 시각 구간이 있는 날에도 그 전 시간대 기록(hh에만 있는 분)이 흐리게 보임
import sys,datetime,json
sys.path.insert(0,'/home/claude/planner/tools')
from rig import *
ok=True
def check(n,c,x=''):
    global ok
    print(('OK  ' if c else 'FAIL'),n,x)
    if not c: ok=False
R=Rig();p=R.open(1180,860,ls={'gbb_note':'9999999999999'},now=datetime.datetime(2026,12,24,10,35));close_dlg(p)
p.evaluate("""()=>{const S=window.__store;Object.keys(S).forEach(k=>{if(k.startsWith('days/m1_'))delete S[k];});
const t=(h,m)=>new Date(2026,11,24,h,m).getTime();
S['days/m1_2026-12-24']={goals:[],mins:{s1:59,s2:10},hh:{h9:{s1:50},h10:{s1:9,s2:10}},tl:{ka:{s:'s1',a:t(10,6),b:t(10,15)},kb:{s:'s2',a:t(10,18),b:t(10,28)}}};
S['x/days|m1_2026-12-24']='e'+Math.random();window.__fire();}""")
p.wait_for_timeout(800);click(p,'[data-act="tab"][data-tab="report"]',1200)
r=p.evaluate("()=>{const bar=[...document.querySelectorAll('[id^=c-rtl] .tlr')].pop();return {n:bar.querySelectorAll('.tlbar em').length,faint:[...bar.querySelectorAll('.tlbar em')].filter(e=>e.style.opacity).length,t:bar.textContent}}")
check('구간 2개 + 9시대 흐린 칸 1개',r['n']==3 and r['faint']==1,r)
check('안내 문구','흐린 칸' in r['t'])
check('no errors',not R.errors,R.errors)
R.close();print('ALL OK' if ok else 'SOME FAILED')
