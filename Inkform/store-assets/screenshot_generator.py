F='/home/user/Linkedin-post-generator-/Inkform/app/src/main/res/font'
INK='#17181C'; BG='#F4F2EC'; SF='#FFFFFF'; SF2='#EAE7DE'; MUT='#5E5F66'; LINE='#DAD6CB'; AC='#D7F25A'; AC2='#FF7A45'; HI='#4A6B00'
CSS=f'''
@font-face{{font-family:Bric;src:url(file://{F}/bricolage_800.ttf);font-weight:800}}
@font-face{{font-family:Man;src:url(file://{F}/manrope_500.ttf);font-weight:500}}
@font-face{{font-family:Man;src:url(file://{F}/manrope_600.ttf);font-weight:600}}
@font-face{{font-family:Man;src:url(file://{F}/manrope_700.ttf);font-weight:700}}
@font-face{{font-family:Man;src:url(file://{F}/manrope_800.ttf);font-weight:800}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Man}}
.head{{position:absolute;left:70px;right:70px;top:96px;z-index:3}}
.head h1{{font-family:Bric;font-weight:800;font-size:112px;line-height:.96;letter-spacing:-3.5px}}
.head p{{font-size:42px;font-weight:600;margin-top:24px;line-height:1.25}}
.phone{{position:absolute;left:50%;top:600px;width:390px;height:844px;margin-left:-195px;transform:scale(1.55);transform-origin:top center;z-index:2}}
.bezel{{position:absolute;inset:-10px;border-radius:52px;background:#0B0B0D;box-shadow:0 40px 90px -20px rgba(0,0,0,.45)}}
.scr{{position:absolute;inset:0;border-radius:44px;overflow:hidden;background:{BG};color:{INK}}}
.blob{{position:absolute;border-radius:50%;z-index:1}}
.row{{display:flex;align-items:center}}
.ib{{width:40px;height:40px;border-radius:50%;background:#fff;border:1px solid {LINE};display:grid;place-items:center;font-size:18px;font-weight:800}}
.title{{font-weight:800;font-size:14px}} .mut{{color:{MUT};font-weight:600;font-size:11px}}
.btn{{border-radius:16px;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center;gap:6px;height:46px}}
.dark{{background:{INK};color:{BG}}} .lime{{background:{AC};color:{INK}}} .ghost{{background:#fff;border:1px solid {LINE};color:{INK}}}
.page{{background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.12);border-radius:3px;position:relative;font-family:Arial,Helvetica,sans-serif;color:#222}}
.lbl{{position:absolute;font-size:7.5px;color:#333}}
.fld{{position:absolute;background:rgba(232,240,255,.88);border:1px solid #7D93C9;border-radius:2px;font-size:8.5px;color:#17181C;padding:0 3px;display:flex;align-items:center;white-space:nowrap;overflow:hidden}}
.act{{border:2px solid {HI};background:#F1F8DE;box-shadow:0 0 0 4px rgba(74,107,0,.18)}}
.tap{{position:absolute;width:46px;height:46px;border-radius:50%;background:rgba(23,24,28,.18);border:3px solid rgba(255,255,255,.9);box-shadow:0 4px 14px rgba(0,0,0,.3);z-index:9}}
.chips{{position:absolute;left:70px;right:40px;top:462px;display:flex;gap:16px;z-index:4;flex-wrap:nowrap}}
.call{{position:relative;z-index:4;background:#fff;border-radius:26px;padding:16px 26px 16px 16px;font-weight:800;font-size:32px;box-shadow:0 24px 60px -16px rgba(0,0,0,.45);display:flex;align-items:center;gap:16px;white-space:nowrap}}
.call .i{{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-size:26px}}
.key{{background:#fff;border-radius:5px;height:36px;display:grid;place-items:center;font-size:15px;font-weight:600;box-shadow:0 1px 0 rgba(0,0,0,.25);color:#222;font-family:Arial}}
'''
SIG='<svg viewBox="0 0 300 120" width="{w}" height="{h}" style="display:block"><path d="M20 82C34 40 52 26 58 52C62 72 44 92 34 80C26 70 56 58 74 62C86 64 84 82 92 78C100 74 98 56 106 58C114 60 108 84 118 80C128 76 126 50 138 48C150 46 140 82 152 80C164 78 170 40 182 30C190 24 188 70 186 82C200 60 214 58 214 74C214 84 226 82 236 70C244 60 252 62 254 74C256 84 268 80 282 66M40 100C110 94 200 96 286 90" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{da}"/></svg>'
def sig(w,h,c='#1F3FBF',sw=6,partial=False): return SIG.format(w=w,h=h,c=c,sw=sw,da='520 2000' if partial else 'none')

def topbar(title,sub,progress=None,right='<div class="btn lime" style="height:36px;padding:0 14px;font-size:13px">✓ Done</div>'):
    p=f'<div style="height:3px;background:{LINE}"><div style="width:{progress}%;height:100%;background:{HI}"></div></div>' if progress is not None else ''
    return f'''<div style="background:{BG};padding:34px 12px 8px"><div class="row" style="gap:8px"><div class="ib">‹</div><div style="flex:1"><div class="title">{title}</div><div class="mut">{sub}</div></div><div style="font-size:20px;color:{INK};padding:0 6px">⋮</div>{right}</div></div>{p}'''

# Realistic rental application page. values: dict of field->text ; active key
def form_page(w, values={}, active=None, extra='', checks=('','')):
    s=w/300
    def f(k,x,y,fw,fh=14,ph=''):
        v=values.get(k,'')
        cls='fld act' if k==active else 'fld'
        caret=f'<span style="color:{HI};font-weight:700">|</span>' if k==active else ''
        return f'<div class="{cls}" style="left:{x*s}px;top:{y*s}px;width:{fw*s}px;height:{fh*s}px;font-size:{8.5*s}px">{v}{caret}</div>'
    def l(t,x,y,size=7.5,b=False): return f'<div class="lbl" style="left:{x*s}px;top:{y*s}px;font-size:{size*s}px;{"font-weight:700" if b else ""}">{t}</div>'
    h=390*s
    body=(l('RENTAL APPLICATION',20,18,11,True)+l('Harbor View Apartments · Unit 4B',20,33,7)
      +f'<div style="position:absolute;left:{20*s}px;right:{20*s}px;top:{46*s}px;border-top:1px solid #999"></div>'
      +l('1. APPLICANT',20,54,8,True)
      +l('Full name',20,70)+f('name',90,66,190)
      +l('Email',20,90)+f('email',90,86,190)
      +l('Phone',20,110)+f('phone',90,106,100)
      +l('Date of birth',20,130)+f('dob',90,126,100)
      +l('Current address',20,150)+f('addr',90,146,190)
      +l('2. DETAILS',20,174,8,True)
      +l('Move-in date',20,190)+f('move',90,186,100)
      +l('Monthly income',20,210)+f('income',90,206,100)
      +l('Do you have pets?',20,232)
      +f'<div class="fld" style="left:{110*s}px;top:{229*s}px;width:{11*s}px;height:{11*s}px;justify-content:center;font-size:{10*s}px;font-weight:700">{checks[0]}</div>'+l('Yes',125,232)
      +f'<div class="fld" style="left:{150*s}px;top:{229*s}px;width:{11*s}px;height:{11*s}px;justify-content:center;font-size:{10*s}px;font-weight:700">{checks[1]}</div>'+l('No',165,232)
      +l('Lease term',20,254)+f'<div class="fld" style="left:{90*s}px;top:{250*s}px;width:{100*s}px;height:{14*s}px;font-size:{8.5*s}px">{values.get("term","")}<span style="margin-left:auto">▾</span></div>'
      +l('3. SIGNATURE',20,282,8,True)
      +l('I confirm the information above is true and complete.',20,297,6.5)
      +f'<div style="position:absolute;left:{20*s}px;width:{150*s}px;top:{350*s}px;border-top:1px solid #333"></div>'+l('Applicant signature',20,354,6.5)
      +f'<div style="position:absolute;left:{190*s}px;width:{90*s}px;top:{350*s}px;border-top:1px solid #333"></div>'+l('Date',190,354,6.5)
      +extra)
    return f'<div class="page" style="width:{w}px;height:{h}px">{body}</div>'

def keyboard():
    rows=['qwertyuiop','asdfghjkl','zxcvbnm']
    k=lambda c:f'<div class="key" style="flex:1">{c}</div>'
    return f'''<div style="background:#D9DCE1;padding:8px 4px 18px;display:flex;flex-direction:column;gap:9px">
<div style="display:flex;gap:5px;justify-content:center;font-size:13px;color:#333;font-weight:600;padding:2px 0 4px"><span style="flex:1;text-align:center">Amira</span><span style="flex:1;text-align:center;font-weight:800">Amira Khan</span><span style="flex:1;text-align:center">Amir</span></div>
<div style="display:flex;gap:5px">{''.join(k(c) for c in rows[0])}</div>
<div style="display:flex;gap:5px;padding:0 16px">{''.join(k(c) for c in rows[1])}</div>
<div style="display:flex;gap:5px"><div class="key" style="flex:1.5">⇧</div>{''.join(k(c) for c in rows[2])}<div class="key" style="flex:1.5">⌫</div></div>
<div style="display:flex;gap:5px"><div class="key" style="flex:1.4;font-size:12px">?123</div><div class="key" style="flex:1">,</div><div class="key" style="flex:5"></div><div class="key" style="flex:1">.</div><div class="key" style="flex:1.4;background:{HI};color:#fff;font-size:12px">Next</div></div></div>'''

def tools(sel=None):
    t=[('▤','Next field'),('T','Text'),('▦','Date'),('✓','Tick'),('✕','Cross'),('✍','Sign')]
    out=''
    for ic,lab in t:
        st=f'background:{INK};color:{BG}' if lab==sel else (f'background:{AC}' if lab=='Sign' else f'background:#fff;border:1px solid {LINE}')
        out+=f'<div style="width:58px;border-radius:15px;padding:8px 0;text-align:center;{st}"><div style="font-size:17px;font-weight:800">{ic}</div><div style="font-size:9.5px;font-weight:800;margin-top:2px">{lab}</div></div>'
    return f'<div style="position:absolute;left:0;right:0;bottom:0;background:{BG};padding:10px 10px 22px;display:flex;gap:5px;overflow:hidden">{out}</div>'

def phone(inner): return f'<div class="phone"><div class="bezel"></div><div class="scr">{inner}</div></div>'
def head(t,sub,col=INK,subcol='#3E3F45'): return f'<div class="head"><h1 style="color:{col}">{t}</h1><p style="color:{subcol}">{sub}</p></div>'
def page(body,bg): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:{bg}">{body}</body></html>'
def callout(html,x,y,icon,ibg): return f'<div class="call"><div class="i" style="background:{ibg}">{icon}</div>{html}</div>'
def chips(*cs): return '<div class="chips">'+''.join(cs)+'</div>'
out={}

# 1 Typing into a field
vals={'name':'Amira Khan'}
scr=topbar('Rental application','1 of 9 fields · 2 pages',11)+f'''<div style="background:{SF2};padding:10px 14px;height:420px;overflow:hidden">{form_page(362,vals,'name')}</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{BG}">
<div style="padding:10px 14px 8px"><div class="row" style="justify-content:space-between"><b style="font-size:14px">Full name *</b><span class="mut">1 / 9</span></div>
<div style="margin-top:7px;border:2px solid {HI};border-radius:12px;background:#fff;padding:11px 12px;font-size:15px;font-weight:700">Amira Khan<span style="color:{HI}">|</span></div>
<div class="row" style="gap:8px;margin-top:8px"><div class="btn ghost" style="flex:1;height:40px">‹ Previous</div><div class="btn dark" style="flex:1;height:40px">Next ›</div></div></div>
{keyboard()}</div>'''
b=head('Tap a field.<br>Just type.','Fill any PDF form right on your phone — no printing, no scanning.')
b+='<div class="blob" style="width:760px;height:760px;right:-330px;top:900px;background:'+AC2+'"></div><div class="blob" style="width:380px;height:380px;left:-150px;top:1560px;background:'+AC+'"></div>'
b+=phone(scr)+chips(callout('Keyboard opens for you',470,700,'⌨',AC))
out['01_type_into_fields']=page(b,BG)

# 2 Fields detected
vals={'name':'Amira Khan','email':'amira@mail.com','phone':'+1 555 0142'}
scr=topbar('Rental application','3 of 9 fields · 2 pages',33)+f'''<div style="background:{SF2};padding:12px 14px;height:640px;overflow:hidden">{form_page(362,vals,'dob',checks=("","" ))}</div>{tools()}'''
b=head('Fields found<br>automatically','Text boxes, checkboxes and dropdowns light up — tap and fill.',col='#F4F2EC',subcol='#C9C7BE')
b+='<div class="blob" style="width:700px;height:700px;left:-300px;top:1100px;background:#2A2B31"></div><div class="blob" style="width:320px;height:320px;right:-100px;top:780px;background:'+AC2+'"></div>'
b+=phone(scr)+chips(callout('9 fields detected',90,1120,'✓',AC),callout('Progress as you go',520,670,'▰',AC2))
out['02_fields_detected']=page(b,INK)

# 3 Auto-fill
vals={'name':'Amira Khan','email':'amira@mail.com','phone':'+1 555 0142','dob':'14/03/1994','addr':'221 Harbor Lane, Apt 4'}
menu=f'''<div style="position:absolute;right:12px;top:78px;width:230px;background:#fff;border-radius:14px;box-shadow:0 14px 40px rgba(0,0,0,.25);padding:6px 0;z-index:5">
<div style="padding:12px 14px;font-weight:800;font-size:13px;background:#F1F8DE">✨ Auto-fill from my details</div>
<div style="padding:12px 14px;font-weight:700;font-size:13px">🔍 Zoom in</div><div style="padding:12px 14px;font-weight:700;font-size:13px">↺ Revert to original</div></div>'''
snack=f'<div style="position:absolute;left:14px;right:14px;bottom:96px;background:{INK};color:#fff;border-radius:12px;padding:14px 16px;font-weight:700;font-size:13px;z-index:6">✓ Filled 5 fields from your details</div>'
scr=topbar('Rental application','5 of 9 fields · 2 pages',56)+f'''<div style="background:{SF2};padding:12px 14px;height:640px;overflow:hidden">{form_page(362,vals)}</div>{tools()}{menu}{snack}'''
b=head('Auto-fill<br>in one tap','Save your details once. Inkform fills name, email, phone and address for you.')
b+='<div class="blob" style="width:820px;height:820px;right:-380px;top:880px;background:'+AC+'"></div>'
b+=phone(scr)+chips(callout('5 fields filled instantly',70,1660,'⚡',AC))
out['03_auto_fill']=page(b,'#FFF6F0')

# 4 Draw signature
scr=f'''<div style="padding:34px 14px 0"><div class="row" style="gap:10px"><div class="ib">✕</div><div><div class="title" style="font-size:16px">Add your signature</div><div class="mut">Saved only on this phone</div></div></div>
<div style="display:flex;background:{SF2};border-radius:14px;padding:4px;margin-top:14px">{''.join(f'<div style="flex:1;text-align:center;padding:9px;border-radius:11px;font-weight:800;font-size:13px;{"background:#fff" if i==0 else "color:#5E5F66"}">{t}</div>' for i,t in enumerate(['Signature','Initials']))}</div>
<div style="display:flex;background:{SF2};border-radius:14px;padding:4px;margin-top:8px">{''.join(f'<div style="flex:1;text-align:center;padding:9px;border-radius:11px;font-weight:800;font-size:13px;{"background:#fff" if i==0 else "color:#5E5F66"}">{t}</div>' for i,t in enumerate(['Draw','Type','Image']))}</div>
<div style="margin-top:12px;height:250px;border-radius:24px;background:#FFFDF8;border:1px solid {LINE};position:relative;overflow:hidden">
<div style="position:absolute;left:22px;right:22px;bottom:62px;border-top:2px dashed #CFCBC0"></div><div style="position:absolute;left:22px;bottom:66px;color:#CFCBC0;font-size:20px">×</div>
<div style="position:absolute;left:18px;top:58px">{sig(326,130,partial=True)}</div>
<div class="tap" style="left:170px;top:100px"></div></div>
<div class="row" style="gap:6px;margin-top:12px">{''.join(f'<div style="width:42px;height:42px;border-radius:50%;border:2px solid {"#17181C" if i==0 else "transparent"};padding:6px"><div style="width:100%;height:100%;border-radius:50%;background:{c}"></div></div>' for i,c in enumerate(['#1F3FBF','#17181C','#8C1D3A']))}<div style="flex:1"></div><div class="ib">↶</div><div class="ib" style="margin-left:6px">🗑</div></div>
<div class="row" style="gap:8px;margin-top:10px">{''.join(f'<div style="flex:1;height:42px;border-radius:13px;background:{INK if i==1 else "#fff"};border:1px solid {LINE};display:grid;place-items:center"><div style="width:30px;height:{h}px;border-radius:3px;background:{BG if i==1 else INK}"></div></div>' for i,h in enumerate([3,5,8]))}</div></div>
<div style="position:absolute;left:14px;right:14px;bottom:26px" class="btn dark">✓ Save &amp; place on document</div>'''
b=head('Sign with<br>your finger','Draw, type in a handwriting style, or import a photo of your signature.')
b+='<div class="blob" style="width:760px;height:760px;left:-330px;top:960px;background:#5B3DF5"></div><div class="blob" style="width:300px;height:300px;right:-80px;top:1560px;background:#FFB547"></div>'
b+=phone(scr)+chips(callout('Smooth ink · 3 colours',520,1260,'✍','#E7E3FF'))
out['04_draw_signature']=page(b,'#F4F2FF')

# 5 Place & resize signature
vals={'name':'Amira Khan','email':'amira@mail.com','phone':'+1 555 0142','dob':'14/03/1994','addr':'221 Harbor Lane, Apt 4','move':'01/11/2026','income':'$4,200','term':'12 months'}
s=362/300
sigov=f'''<div style="position:absolute;left:{22*s}px;top:{304*s}px;width:{130*s}px;height:{46*s}px;border:1.5px solid {HI};border-radius:3px">{sig(int(130*s),int(46*s))}
<div style="position:absolute;right:-12px;bottom:-12px;width:24px;height:24px;border-radius:50%;background:{HI};border:2px solid #fff"></div></div>
<div style="position:absolute;left:{192*s}px;top:{337*s}px;font-size:{8.5*s}px;color:#17181C">18 Nov 2026</div>'''
pg=form_page(362,vals,checks=('','✓'),extra=sigov)
P2='<div style="height:5px;background:#ECEAE3;border-radius:2px;margin-top:12px"></div>'*10
scr=topbar('Rental application','9 of 9 fields · 2 pages',100)+f'''<div style="background:{SF2};padding:0 14px;height:640px;overflow:hidden;position:relative"><div style="margin-top:-110px">{pg}</div>
<div class="page" style="width:362px;height:300px;margin-top:14px;padding:22px 20px"><div style="height:9px;width:45%;background:#D9D6CD;border-radius:3px"></div>{P2}</div>
<div class="tap" style="left:110px;top:262px"></div></div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{BG};padding:10px 14px 24px"><div class="mut" style="font-size:11px">Drag to move · use the round handle to resize</div>
<div class="row" style="gap:7px;margin-top:8px"><div class="ib">−</div><div class="ib">+</div><div class="ib">🗑</div><div style="flex:1"></div><div class="btn dark" style="width:90px;height:40px">Done</div></div></div>'''
b=head('Drop it on<br>the right line','Drag your signature into place and pinch the handle to resize.')
b+='<div class="blob" style="width:820px;height:820px;right:-360px;top:900px;background:'+AC2+'"></div><div class="blob" style="width:340px;height:340px;left:-130px;top:1580px;background:'+AC+'"></div>'
b+=phone(scr)+chips(callout('Drag &amp; resize',600,1180,'↔',AC))
out['05_place_signature']=page(b,BG)

# 6 Text, dates, ticks on any PDF (non-form)
plain=f'''<div class="page" style="width:362px;height:470px;padding:22px 20px;font-size:9px;line-height:1.55">
<div style="font-weight:700;font-size:12px">PARENTAL CONSENT FORM</div><div style="color:#555;font-size:8px;margin-bottom:10px">Greenfield School · Science museum trip</div>
<div>I give permission for my child to attend the school trip on <span style="display:inline-block;width:80px;border-bottom:1px solid #333"></span>.</div>
<div style="margin-top:10px">Child's name: <span style="display:inline-block;width:180px;border-bottom:1px solid #333"></span></div>
<div style="margin-top:10px">☐ My child has allergies &nbsp;&nbsp; ☐ No allergies</div>
<div style="margin-top:10px">Emergency contact: <span style="display:inline-block;width:150px;border-bottom:1px solid #333"></span></div>
<div style="margin-top:48px;display:flex;gap:20px"><div style="flex:1;border-top:1px solid #333;font-size:7px;padding-top:2px">Parent signature</div><div style="width:90px;border-top:1px solid #333;font-size:7px;padding-top:2px">Date</div></div>
<div style="position:absolute;left:236px;top:62px;font-size:11px;color:#1F3FBF;font-family:Arial">05 Dec 2026</div>
<div style="position:absolute;left:98px;top:90px;font-size:11px;color:#17181C;font-family:Arial">Zara Khan</div>
<div style="position:absolute;left:131px;top:111px;font-size:14px;color:#17181C;font-weight:900">✓</div>
<div style="position:absolute;left:124px;top:139px;font-size:11px;color:#17181C;font-family:Arial;border:1.5px solid {HI};padding:0 3px">+1 555 0142</div>
<div style="position:absolute;left:246px;top:216px;font-size:10px;color:#17181C;font-family:Arial;opacity:.35">tap to place</div>
<div class="tap" style="left:250px;top:205px"></div></div>'''
hint=f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:92px;background:{INK};color:{BG};border-radius:99px;padding:9px 16px;font-weight:700;font-size:12px;white-space:nowrap;z-index:5">Tap on the page to place the date ✕</div>'
scr=topbar('Consent form','1 page · add text &amp; signatures')+f'''<div style="background:{SF2};padding:14px;height:640px;overflow:hidden">{plain}</div>{hint}{tools("Date")}'''
b=head('Works on<br>any PDF','No form fields? Tap anywhere to add text, dates, ticks and crosses.',col='#F4F2EC',subcol='#9AB0AC')
b+='<div class="blob" style="width:760px;height:760px;left:-330px;top:1000px;background:#15343A"></div><div class="blob" style="width:300px;height:300px;right:-90px;top:1560px;background:#F5B54A"></div>'
b+=phone(scr)+chips(callout('Text · Date · ✓ · ✕',540,1640,'T','#3FD0B6'))
out['06_any_pdf']=page(b,'#0D171B')

# 7 Scan
TL='<div style="height:4px;background:#ECEAE3;border-radius:2px;margin-top:6px"></div>'*9
thumbs=''.join(f'<div style="width:96px;height:128px;border-radius:12px;background:#fff;box-shadow:0 4px 12px rgba(0,0,0,.15);padding:10px 8px;transform:rotate({r}deg)"><div style="height:7px;width:60%;background:#D9D6CD;border-radius:3px"></div>{TL}</div>' for r in (-3,2,-1))
CL='<div style="height:7px;background:#DAD6CB;border-radius:3px;margin-top:14px"></div>'*12
cam=f'''<div style="position:absolute;inset:0;background:#2B2D33"><div style="position:absolute;left:40px;right:40px;top:90px;height:420px;background:#F3F1EA;transform:rotate(-4deg);border-radius:4px;padding:28px 22px"><div style="height:12px;width:55%;background:#C9C5BA;border-radius:4px"></div>{CL}</div>
<div style="position:absolute;left:30px;right:30px;top:80px;height:440px;border:3px solid {AC};border-radius:8px"></div></div>'''
sheet=f'''<div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:26px 26px 0 0;padding:12px 18px 26px;z-index:3">
<div style="width:40px;height:4px;border-radius:2px;background:{LINE};margin:0 auto 12px"></div>
<div class="title" style="font-size:19px;font-family:Bric">Scanned pages (3)</div><div class="mut" style="font-size:12px;margin-top:2px">Add more pages or turn them into one PDF.</div>
<div class="row" style="gap:12px;margin-top:14px">{thumbs}</div>
<div class="row" style="gap:8px;margin-top:16px"><div class="btn ghost" style="flex:1">📷 Add page</div><div class="btn dark" style="flex:1">✓ Create PDF</div></div></div>'''
scr=cam+sheet
b=head('Scan paper<br>to PDF','Snap pages with your camera or turn photos into one tidy PDF.')
b+='<div class="blob" style="width:800px;height:800px;right:-360px;top:900px;background:#5B3DF5"></div><div class="blob" style="width:300px;height:300px;left:-100px;top:1580px;background:#FFB547"></div>'
b+=phone(scr)+chips(callout('Auto-rotated &amp; fitted to A4',80,1700,'📄','#FFB547'))
out['07_scan_to_pdf']=page(b,'#E7E3FF')

# 8 Export with password
tg=lambda on:f'<div style="width:44px;height:26px;border-radius:99px;background:{HI if on else SF2};position:relative"><div style="position:absolute;top:3px;{"right" if on else "left"}:3px;width:20px;height:20px;border-radius:50%;background:#fff"></div></div>'
scr=f'''<div style="padding:34px 16px 0"><div class="row"><div class="ib">‹</div><div style="flex:1"></div><div style="background:{SF2};border-radius:99px;padding:6px 12px;font-size:11px;font-weight:800">🔒 0 bytes uploaded</div></div>
<div style="text-align:center;margin-top:8px"><div style="width:84px;height:84px;border-radius:50%;background:{AC};display:grid;place-items:center;margin:0 auto;font-size:40px;font-weight:900">✓</div>
<div style="font-family:Bric;font-size:26px;margin-top:8px">Signed &amp; ready</div></div>
<div style="margin-top:10px;border:1px solid {LINE};background:#fff;border-radius:14px;padding:9px 12px;font-size:13px;font-weight:700"><span class="mut" style="font-size:10px;display:block">File name</span>Rental application (signed).pdf</div>
<div style="margin-top:10px;border:1px solid {LINE};background:#fff;border-radius:18px;padding:4px 14px">
<div class="row" style="padding:9px 0"><div style="flex:1"><b style="font-size:13px">Flatten form fields</b><div class="mut">Lock values in place</div></div>{tg(True)}</div>
<div class="row" style="padding:9px 0;border-top:1px solid {SF2}"><div style="flex:1"><b style="font-size:13px">Remove hidden metadata</b><div class="mut">Strip author &amp; device info</div></div>{tg(True)}</div>
<div class="row" style="padding:9px 0;border-top:1px solid {SF2}"><div style="flex:1"><b style="font-size:13px">Password protect</b><div class="mut">AES-256 encryption</div></div>{tg(True)}</div>
<div style="border:2px solid {HI};border-radius:12px;padding:9px 12px;font-size:15px;letter-spacing:3px;margin-bottom:8px">••••••••</div>
<div style="border:1px solid {LINE};border-radius:12px;padding:9px 12px;font-size:15px;letter-spacing:3px;margin-bottom:10px">••••••••</div></div>
<div class="btn dark" style="margin-top:10px">⤓ Save to device</div>
<div class="row" style="gap:8px;margin-top:8px"><div class="btn ghost" style="flex:1">Share</div><div class="btn ghost" style="flex:1">Print</div></div></div>'''
b=head('Lock it.<br>Send it.','Flatten, add an AES-256 password, then save, share or print.')
b+='<div class="blob" style="width:820px;height:820px;left:-380px;top:920px;background:'+AC+'"></div><div class="blob" style="width:300px;height:300px;right:-90px;top:1580px;background:'+AC2+'"></div>'
b+=phone(scr)+chips(callout('100% offline',620,1000,'🛡',AC))
out['08_lock_and_share']=page(b,'#FFF6F0')

for k,v in out.items(): open(f'html/{k}.html','w').write(v)
print(len(out))
