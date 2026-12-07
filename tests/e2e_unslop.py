# Tu dong chep tu bo test cua quan tro (chay tren GitHub Actions)
# unslop-anything: ten cho o nhap, ban phim bam duoc, tuong phan, cham online, co chu nguoi choi, nut Chat khong che thanh bieu quyet
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
try:
    import pw as _pw
    class pw:
        route = staticmethod(_pw.route)
except Exception:
    class pw:
        @staticmethod
        def route(r): r.continue_()
from playwright.sync_api import sync_playwright
WS='ws://localhost:8787'
p=sync_playwright().start(); b=p.chromium.launch(); errs=[]
ok=lambda c,m: print(('  ✅ ' if c else '  ❌ ')+m)
def ctx(w=390,h=844):
    c=b.new_context(viewport={'width':w,'height':h}); pg=c.new_page(); pg.route('**/*', pw.route); pg.on('dialog', lambda d: d.accept()); pg.on('pageerror', lambda e: errs.append(str(e)[:200])); return pg
CR="""(a,b)=>{ const P=s=>{const m=s.match(/[\\d.]+/g).map(Number); return m.slice(0,3)}; const L=c=>{c/=255; return c<=.03928?c/12.92:Math.pow((c+.055)/1.055,2.4)}; const Y=c=>.2126*L(c[0])+.7152*L(c[1])+.0722*L(c[2]); const x=Y(P(a)),y=Y(P(b)); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05) }"""
EMOJI_CTL="""(root)=>{ const re=/^\\s*\\p{Extended_Pictographic}/u, keep=/^\\s*(😊|✕|✓|▶|➤)/u; return [...document.querySelectorAll((root||'body')+' :is(button,summary,h1,h2,h3,h4,label,[role=tab])')].filter(e=>e.offsetParent).map(e=>(e.innerText||'').trim()).filter(t=>re.test(t)&&!keep.test(t)).slice(0,6) }"""
FAOK="""(sel)=>[...document.querySelectorAll(sel)].filter(e=>e.offsetParent).map(e=>Math.round(e.getBoundingClientRect().width))"""
NONAME="""()=>[...document.querySelectorAll('input:not([type=hidden]),textarea,select')].filter(e=>e.offsetParent).filter(e=>!(e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||(e.labels&&e.labels.length))).map(e=>e.id||e.className)"""
gm=ctx(1300,860)
gm.goto('file://'+ROOT+f'/index.html?ws={WS}', wait_until='load', timeout=180000); gm.wait_for_timeout(900)
ok(gm.evaluate(NONAME)==[], 'GM trang dau: moi o nhap deu co ten cho VoiceOver')
# avatar: chu viet tat doc duoc tren moi mau
w=gm.evaluate("""()=>{ let worst=99; for(let h=0;h<360;h++){ const ink=avInk(h); const L=.4,S=.55,a=S*Math.min(L,1-L); const f=n=>{const k=(n+h/30)%12; return L-a*Math.max(-1,Math.min(k-3,9-k,1))};
  const lin=c=>c<=.03928?c/12.92:Math.pow((c+.055)/1.055,2.4); const Y=.2126*lin(f(0))+.7152*lin(f(8))+.0722*lin(f(4)); const Yi=ink==='#fff'?1:0; worst=Math.min(worst,(Math.max(Y,Yi)+.05)/(Math.min(Y,Yi)+.05)); } return worst }""")
ok(w>=4.5, f'avatar quan tro: chu viet tat >= 4.5:1 tren moi mau (thap nhat {w:.2f}, truoc ~2.0 tren vang)')
gm.locator('#btn-online-home').click(); gm.wait_for_timeout(1500)
link=gm.locator('.ol-link span').inner_text(); link='file://'+ROOT+'/play.html?'+link.split('?',1)[1]+'&ws='+WS
names=['An','Bình','Cúc','Dũng','Em','Giang']; P={}
for n in names:
    pg=ctx(); pg.goto(link); pg.wait_for_timeout(300)
    if n==names[0]: ok(pg.evaluate(NONAME)==[], 'nguoi choi, man vao phong: o nhap co ten')
    pg.fill('#in-name',n); pg.locator('#btn-join').click(); pg.wait_for_timeout(250); P[n]=pg
gm.wait_for_timeout(900)
k=gm.evaluate("()=>[...document.querySelectorAll('.ol-kick')].map(b=>b.getAttribute('aria-label'))")
ok(len(k)==6 and len(set(k))==6 and 'Mời An ra khỏi phòng' in k, f'nut "Moi ra" co ten rieng tung nguoi: {k[:2]}…')
P['Giang'].close(); gm.wait_for_timeout(1500)
d=gm.evaluate("()=>[...document.querySelectorAll('.ol-dot')].map(e=>[e.getAttribute('aria-label'), getComputedStyle(e).backgroundColor, getComputedStyle(e).boxShadow])")
off=[x for x in d if x[0]=='Mất kết nối']; on=[x for x in d if x[0]=='Đang trực tuyến']
ok(len(on)==5 and len(off)==1 and 'inset' in off[0][2] and off[0][1] in ('rgba(0, 0, 0, 0)','transparent'), f'cham online: 5 "Đang trực tuyến" (tron), 1 "Mất kết nối" (vong rong) — khong chi khac mau')
c=gm.evaluate(f"()=>{{const e=document.querySelector('.ol-share'); return ({CR})(getComputedStyle(e).color,getComputedStyle(e).backgroundColor)}}")
ok(c>=4.5, f'nut Chia se (Zalo…): tuong phan {c:.1f}:1 (truoc 3.3)')
pl=P['An']; lc=pl.evaluate(f"()=>[...document.querySelectorAll('.lb-pill i')].map(i=>({CR})(getComputedStyle(i).color,getComputedStyle(i).backgroundColor))")
ok(lc and min(lc)>=4.5, f'nguoi choi, pill sanh cho: chu viet tat >= 4.5:1 (thap nhat {min(lc) if lc else 0:.1f}, truoc 1.5)')
ok(pl.evaluate(NONAME)==[], 'nguoi choi, sanh cho: o chat co ten')
em=pl.evaluate(EMOJI_CTL,'body'); ok(em==[], f'nguoi choi, sanh cho: nut/tieu de khong con emoji lam icon ({em})')
fw=pl.evaluate(FAOK,'#rules-btn i.fa-solid, .ch-tab i.fa-solid'); ok(len(fw)>=2 and min(fw)>0, f'nguoi choi: icon Font Awesome hien that ({fw}px)')
gm.locator('#online-foot .ol-btn.main').click(); gm.wait_for_timeout(900)
gm.evaluate("()=>{ROLES_DB.forEach(r=>state.deck[r.id]=0); Object.assign(state.deck,{wolf:1,seer:1,guard:1,villager:3}); renderDeck();}")
c=gm.evaluate(f"()=>{{const e=document.querySelector('.deal-mode-toggle button.active'); return ({CR})(getComputedStyle(e).color,getComputedStyle(e).backgroundColor)}}")
ok(c>=4.5, f'"Chia bai bang app" dang chon: {c:.1f}:1 (truoc 4.24)')
r=gm.evaluate("()=>{const e=document.querySelector('#view-deck .deck-role [role=button]'); return [e.getAttribute('aria-label'), e.tabIndex]}")
ok(r[0].startswith('Xem thông tin ') and r[1]==0, f'ten vai trong bo bai bam duoc bang ban phim: "{r[0]}"')
em=gm.evaluate(EMOJI_CTL,'#view-deck'); ok(em==[], f'bo bai: khong con emoji lam icon tren nut ({em})')
fw=gm.evaluate(FAOK,'#view-deck .deck-row .deck-tool i.fa-solid'); ok(len(fw)>=3 and min(fw)>0, f'icon Font Awesome tren 🎲/🔗/💾 cu hien that ({fw}px)')
gm.locator('#view-deck .bottom-safe button').last.click(); gm.wait_for_timeout(1000)
if gm.locator('#deck-warn-modal:not(.hidden)').count(): gm.locator('#deck-warn-modal button').last.click(); gm.wait_for_timeout(500)
gm.wait_for_timeout(900)
dc=gm.evaluate("()=>[...document.querySelectorAll('#deal-grid .od-card')].map(c=>[c.getAttribute('role'),c.tabIndex])")
ok(dc and all(x==['button',0] for x in dc), f'the chia bai ({len(dc)}) la nut, Tab toi duoc')
nb=gm.evaluate("()=>[...document.querySelectorAll('#deal-grid .od-act button')].map(b=>b.getAttribute('aria-label'))")
ok(len(nb)==len(set(nb))>=8 and 'Nhắc An xem bài' in nb and 'Đánh dấu An đã xem' in nb, f'nut 🔔 / ✓ co ten rieng: {nb[:2]}')
st=gm.evaluate(f"()=>{{const e=document.querySelector('#deal-grid .od-card:not(.viewed) .deal-status'); const cs=getComputedStyle(e); let n=e,bg; while(n){{bg=getComputedStyle(n).backgroundColor; if(!/rgba\\(0, 0, 0, 0\\)/.test(bg)) break; n=n.parentElement}} return [cs.fontSize, ({CR})(cs.color,bg)]}}")
ok(st[0]=='12px' and st[1]>=4.5, f'"Chua xem": {st[0]}, {st[1]:.1f}:1 (truoc 10px 3.4:1)')
gm.evaluate("()=>{Object.keys(state.dealAssignment).forEach(n=>state.dealViewed[n]=1); onlineSaveDeal(); renderDealView();}")
gm.locator('#btn-deal-start').click(); gm.wait_for_timeout(800)
if gm.locator('#deal-warn-overlay').count(): gm.locator('#deal-warn-overlay button', has_text='Vẫn bắt đầu').click(); gm.wait_for_timeout(400)
gm.wait_for_timeout(1500)
if gm.evaluate("()=>state.nightSequence.length")==0: gm.evaluate("()=>{ document.querySelectorAll('#deal-warn-overlay').forEach(x=>x.remove()); startNightPhase(); }"); gm.wait_for_timeout(1500)
[x.click() for x in gm.locator('.tk-ov .tk-close').all()]
asg=gm.evaluate("()=>state.dealAssignment")
gm.evaluate("()=>{state.currentStepIndex=state.nightSequence.findIndex(s=>s.role&&s.role.id==='guard');renderNightStep();}"); gm.wait_for_timeout(2500)
G=[n for n in names if asg.get(n)=='guard'][0]; pg=P[G]
pg.evaluate("()=>document.querySelectorAll('.sky-ov,.death-ov').forEach(x=>x.remove())"); pg.wait_for_timeout(300)
seats=pg.evaluate("()=>[...document.querySelectorAll('#ring .seat')].map(s=>[s.dataset.n,s.getAttribute('role'),s.tabIndex])")
ok(seats and all(x[1]=='button' for x in seats), f'nguoi choi ({G}, Bao Ve): {len(seats)} ghe tren vong lang la nut')
rh=pg.evaluate("()=>{const h=document.getElementById('ring-hint'); return [h.textContent.trim(), getComputedStyle(h).visibility]}")
q=pg.evaluate("()=>document.body.innerText.split('Bảo vệ ai đêm nay?').length-1")
ok(rh[0]=='' and q==1, f'nguoi choi Bao Ve: cau "Bao ve ai dem nay?" chi con 1 lan (o chon), tren vong lang khong lap lai ({q} lan)')
T=[n for n in names if n!=G and asg.get(n)=='villager'][0]
pg.locator(f'#ring .seat[data-n="{T}"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
txt=pg.locator('.pf').first.inner_text(timeout=3000)
ok(T in txt, f'Bao Ve chon "{T}" chi bang ban phim (Tab + Enter): o chon hien "{txt.strip()[:40]}"')
# co chu nguoi choi
pg.locator('#rules-btn').click(); pg.wait_for_timeout(400)
pg.locator('.ts-row button[data-ts="1.3"]').click(); pg.wait_for_timeout(300)
z=pg.evaluate("()=>[document.documentElement.style.zoom, document.querySelector('.ts-row button[data-ts=\"1.3\"]').getAttribute('aria-pressed')]")
rx=pg.evaluate("()=>{const r=document.getElementById('rules-x').getBoundingClientRect(), c=document.querySelector('.rules-card').getBoundingClientRect(); return [Math.round(r.top), Math.round(c.top), Math.round(c.bottom)]}")
ok(rx[0]>=0 and rx[1]>=0, f'co chu "Rat lon": so tay Luat & vai nam tron trong man hinh, thay nut dong (dinh {rx[1]}px, truoc -146px)')
pg.locator('#rules-x').click(); pg.wait_for_timeout(300)
ov=pg.evaluate("()=>document.documentElement.scrollWidth-document.documentElement.clientWidth")
ok(z==['1.3','true'] and ov<=0, f'nguoi choi: co chu "Rat lon" (zoom {z[0]}), khong tran ngang ({ov}px)')
pg.reload(); pg.wait_for_timeout(1500)
ok(pg.evaluate("()=>document.documentElement.style.zoom")=='1.3', 'co chu nguoi choi duoc nho sau khi tai lai')
pg.evaluate("()=>{try{localStorage.removeItem('lxn_pl_textscale')}catch(e){}}")
sm=pl.evaluate("()=>[...document.querySelectorAll('details.roster > summary, .ch-deck > summary')].filter(e=>e.offsetParent).map(e=>Math.round(e.getBoundingClientRect().height))")
ok(sm and min(sm)>=44, f'nguoi choi: dong mo/dong "Nguoi choi", "Vai trong van" cao {sm}px (truoc 18-19)')
ct=pl.evaluate(f"()=>{{const e=document.querySelector('.cm .ct'); if(!e) return 9; let n=e,bg; while(n){{bg=getComputedStyle(n).backgroundColor; if(!/rgba\\(0, 0, 0, 0\\)/.test(bg)) break; n=n.parentElement}} return ({CR})(getComputedStyle(e).color,bg)}}")
ok(ct>=4.5, f'nguoi choi: gio tin nhan {ct:.1f}:1 (truoc 3.4)')
# Nut Chat noi khong che thanh bieu quyet (quan tro tren dien thoai, choi online)
gm.set_viewport_size({'width':390,'height':844}); gm.wait_for_timeout(600)
gm.evaluate("()=>{ state.dayCount=2; goToExecution(); }"); gm.wait_for_timeout(1200)
g=gm.evaluate("""()=>{ const pill=document.getElementById('gc-pill'); const p=pill&&pill.getBoundingClientRect(); const b=[...document.querySelectorAll('#view-day-execute .exec-bar button')].filter(x=>x.offsetParent).map(x=>x.getBoundingClientRect());
   return {docked:document.body.classList.contains('gm-docked'), pill:p&&[Math.round(p.left),Math.round(p.right),Math.round(p.top),Math.round(p.bottom)], btn:b.map(r=>[Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)])} }""")
hit=[x for x in g['btn'] if g['pill'] and x[0]<g['pill'][1] and x[1]>g['pill'][0] and x[2]<g['pill'][3] and x[3]>g['pill'][2]]
ok(g['docked'] and g['pill'] and g['btn'] and not hit, f'dien thoai, online: nut Chat noi {g["pill"]} khong de len nut "Di ngu"/"Chon nguoi de treo" {g["btn"]}')
g2=ctx(390,844); g2.goto('file://'+ROOT+'/index.html', wait_until='load', timeout=180000); g2.wait_for_timeout(900)
g2.evaluate("()=>switchView('view-count')"); g2.wait_for_timeout(500)
h=g2.evaluate(f"()=>{{const e=document.querySelector('.home-seat.empty .hs-empty'); return ({CR})(getComputedStyle(e).color,'rgb(25,33,52)')}}")
ok(h>=4.5, f'so ghe trong o trang dau: {h:.1f}:1 (truoc 3.4)')
nb=g2.evaluate("()=>{ const b=document.getElementById('btn-count-next'); const cs=getComputedStyle(b); return [document.getElementById('btn-count-next-text').textContent, cs.color, cs.backgroundColor, cs.opacity] }")
c=g2.evaluate(f"()=>({CR})('{nb[1]}','{nb[2]}')")
ok(c>=4.5 and nb[3]=='1', f'nut "{nb[0]}" doc duoc: {c:.1f}:1 (truoc 2.4:1, mo 60%)')
g2.evaluate("""()=>{ const S=[['An','villager'],['Binh','wolf'],['Cuc','seer'],['Dung','guard'],['Em','witch'],['Gia','villager'],['Hoa','wolf']];
 state.players=S.map(([n,r],i)=>({id:'p_'+i,name:n,roleId:r,initialRoleId:r,isAlive:true})); state.seatOrder=S.map(x=>x[0]); state.selectedPlayers=state.seatOrder.slice(); state.totalPlayers=7; state.seatMode='on'; state.dealMode='app';
 ROLES_DB.forEach(r=>state.deck[r.id]=0); S.forEach(([n,r])=>state.deck[r]=(state.deck[r]||0)+1); state.dayCount=2; state.nightResume=null; state.eventLog=[]; state.dealAssignment={}; S.forEach(([n,r])=>state.dealAssignment[n]=r); startNightPhase(); }"""); g2.wait_for_timeout(800)
def gstep(rid):
    i=g2.evaluate(f"()=>state.nightSequence.findIndex(s=>(s.role&&s.role.id==='{rid}')||s.type==='{rid}')"); g2.evaluate(f"()=>{{state.currentStepIndex={i};renderNightStep();}}"); g2.wait_for_timeout(700)
    return g2.evaluate("()=>{ const V=document.getElementById('view-night'); const a=V.querySelector('.night-act'); return {act: a&&a.offsetParent?a.textContent:'', centre: V.querySelector('.ring-center').innerText.trim(), title: V.querySelector('.vb-title').innerText.trim()} }")
r=gstep('guard')
ok(r['act']=='' and r['centre']=='' and r['title']=='Vòng làng · 7 còn sống', f'quan tro, Bao Ve: bo dong huong dan lap + giua vong lang khong lap "Dem 2 / Bao Ve"; tieu de "{r["title"]}"')
r=gstep('witch'); ok(r['act'].startswith('Quyết định dùng bình'), f'quan tro, Phu Thuy (2 viec): van giu dong huong dan "{r["act"][:30]}…"')
em=g2.evaluate(EMOJI_CTL,'#view-night'); ok(em==[], f'man dem quan tro: nut/tieu de khong emoji ({em})')
g2.evaluate("()=>switchView('view-count')"); g2.wait_for_timeout(300)
g2.evaluate("()=>{ gmOpts.textScale=1.3; applyTextScale(); setModalVisible('lf-rules-modal', true); }"); g2.wait_for_timeout(500)
r=g2.evaluate("()=>{ const c=document.querySelector('#lf-rules-modal > div').getBoundingClientRect(); return [Math.round(c.top), Math.round(c.bottom), innerHeight] }")
ok(r[0]>=0 and r[1]<=r[2], f'quan tro, co chu "Rat lon": hop Luat noi bo nam tron trong man hinh ({r[0]}–{r[1]}px / {r[2]}, truoc -44)')
g2.evaluate("()=>{ setModalVisible('lf-rules-modal', false); gmOpts.textScale=1; applyTextScale(); }")
ok(not errs, 'khong loi JS: '+'; '.join(errs[:3]))
b.close(); p.stop()
