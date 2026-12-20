import cairosvg, os
A='public/assets/apps/'
# --- CorruGo icon: real launcher vector (ic_logo_mark.xml) on real icon_bg #1A1208
mark='''<path fill="#FF8A3D" d="M54,54 L78,40 L78,68 L54,82 Z"/><path fill="#2A1A0E" d="M30,40 L54,54 L54,82 L30,68 Z"/>
<path fill="#FFF1DC" d="M54,26 L78,40 L54,54 L30,40 Z"/>
<path fill="none" stroke="#FFB067" stroke-width="1.8" stroke-linecap="round" d="M33,46 L51,56.5 M33,52 L51,62.5 M33,58 L51,68.5"/>
<path fill="none" stroke="#E0C9A6" stroke-width="1.2" stroke-linecap="round" d="M42,33 L66,47 M48,29.5 L72,43.5"/>'''
icon=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><rect width="108" height="108" fill="#1A1208"/><g transform="translate(54 54) scale(1.25) translate(-54 -54)">{mark}</g></svg>'
open(A+'corrugo/icon.svg','w').write(icon)
cairosvg.svg2png(bytestring=icon.encode(),write_to=A+'corrugo/icon.png',output_width=512,output_height=512)

W,H=360,740
def phone(bg,body,fam='sans-serif'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{fam}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'
def t(x,y,s,size=14,fill='#000',w=400,anchor='start',ls=0,fam=None):
    f=f' font-family="{fam}"' if fam else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{anchor}" letter-spacing="{ls}"{f}>{s}</text>'
def status(ink): return t(20,26,'9:41',12,ink,600)+f'<rect x="300" y="17" width="22" height="10" rx="2" fill="none" stroke="{ink}"/><rect x="302" y="19" width="14" height="6" fill="{ink}"/>'

# ---------- CorruGo HOME (Kraft palette from ui/Theme.kt, strings from HomeScreens.kt) ----------
bg,sf,ink,ac='#F2EBDD','#FBF7EF','#14110E','#C73B07'; mut='#5E5850'; mono='monospace'
b=status(ink)
b+=t(20,66,'Good morning',22,ink,700)+t(20,84,'CorruGo',11,mut,400,ls=1.5,fam=mono)
b+=f'<rect x="304" y="48" width="36" height="36" fill="{sf}" stroke="{ink}" stroke-width="1.5"/><circle cx="322" cy="66" r="6" fill="none" stroke="{ink}" stroke-width="1.5"/>'
b+=f'<rect x="20" y="102" width="320" height="46" fill="{sf}" stroke="{ink}" stroke-width="1.5"/>'+t(34,130,'Ask Meera or type a box size',13,mut)
b+=f'<rect x="296" y="108" width="36" height="34" fill="{ac}"/><rect x="310" y="116" width="8" height="14" rx="4" fill="#fff"/><path d="M306 128a8 8 0 0 0 16 0" fill="none" stroke="#fff" stroke-width="1.6"/>'
# hero panel with cut corner
b+=f'<path d="M20 164 H316 L340 188 V318 H20 Z" fill="{ac}" stroke="{ink}" stroke-width="1.5"/>'
b+=t(36,192,'01  NEW COSTING',11,'#fff',500,ls=1.5,fam=mono)+t(36,232,'Size in,',38,'#fff',800)+t(36,268,'price out.',38,'#fff',800)
b+=f'<rect x="206" y="272" width="122" height="34" fill="{bg}" stroke="{ink}" stroke-width="1.5"/>'+t(222,294,'Start costing  →',12.5,ink,700)
# setup
b+=f'<rect x="20" y="334" width="320" height="118" fill="{sf}" stroke="{ink}" stroke-width="1.5"/>'+t(34,356,'GET SET UP',11,ink,500,ls=1.5,fam=mono)+t(326,356,'0/3',11,ac,500,'end',fam=mono)
for i,s in enumerate(['Save your paper rates','Add your business details','Add your first customer']):
    y=382+i*26; b+=f'<rect x="34" y="{y-12}" width="18" height="18" fill="none" stroke="{ink}" stroke-width="1.3"/>'+t(43,y+2,str(i+1),10,ink,500,'middle',fam=mono)+t(62,y+2,s,13,ink,500)
# today
b+=t(20,486,'02',11,ac,500,ls=1.5,fam=mono)+t(44,486,'TODAY',11,ink,700,ls=1.5,fam=mono)+f'<line x1="86" y1="482" x2="340" y2="482" stroke="{ink}" stroke-width="1.5"/>'
cells=[('0','Open quotes'),('0','Open orders'),('0','Customers'),('OK','Stock')]
for i,(v,l) in enumerate(cells):
    x=20+(i%2)*162; y=498+(i//2)*74
    b+=f'<rect x="{x}" y="{y}" width="158" height="66" fill="{sf}" stroke="{ink}" stroke-width="1.5"/><rect x="{x+10}" y="{y+10}" width="8" height="8" fill="{ac if i<3 else "#0B6B4F"}"/>'+t(x+24,y+18,l.upper(),9.5,mut,500,ls=1,fam=mono)+t(x+12,y+52,v,26,ink,700,fam=mono)
b+=t(20,664,'03',11,ac,500,ls=1.5,fam=mono)+t(44,664,'PRICE AND DESIGN',11,ink,700,ls=1.5,fam=mono)+f'<line x1="170" y1="660" x2="340" y2="660" stroke="{ink}" stroke-width="1.5"/>'
for i,(a,s) in enumerate([('Costing','Price any box'),('Saved','Past costings')]):
    x=20+i*162; b+=f'<rect x="{x}" y="676" width="158" height="64" fill="{sf}" stroke="{ink}" stroke-width="1.5"/>'+t(x+12,702,a,14,ink,700)+t(x+12,720,s,11,mut)
open(A+'corrugo/preview-home.svg','w').write(phone(bg,b))

# ---------- CorruGo MORE tab ----------
b=status(ink)+t(20,66,'More',26,ink,800)
b+=f'<path d="M20 90 H316 L340 114 V228 H20 Z" fill="{ac}" stroke="{ink}" stroke-width="1.5"/>'+t(36,116,'GO PRO',11,'#fff',500,ls=1.5,fam=mono)+t(36,146,'Work without limits.',20,'#fff',700)
b+=t(36,168,'Box Design Studio, what-if pricing, plant planning',11.5,'#fff')+t(36,184,'tools, job cards, customer ledger, unlimited Meera',11.5,'#fff')+t(36,200,'and no ads.',11.5,'#fff')
y=262
for n,title,rows in [('01','DESIGN AND PRICE',[('Box Design Studio','Sliders, live 3D, saved designs'),('Saved costings','Open a price you saved'),('Paper rates and factory costs','The rates every price starts from')]),('02','BUSINESS',[('Customers and ledger','Contacts, quotes, orders and payments'),('Orders and job cards','Track orders, print factory job cards'),('Stock','Reels and materials, low stock alerts')])]:
    b+=t(20,y,n,11,ac,500,ls=1.5,fam=mono)+t(44,y,title,11,ink,700,ls=1.5,fam=mono)+f'<line x1="{44+len(title)*8.6}" y1="{y-4}" x2="340" y2="{y-4}" stroke="{ink}" stroke-width="1.5"/>'
    b+=f'<rect x="20" y="{y+12}" width="320" height="{len(rows)*58}" fill="{sf}" stroke="{ink}" stroke-width="1.5"/>'
    for i,(a,s) in enumerate(rows):
        ry=y+12+i*58
        if i: b+=f'<line x1="20" y1="{ry}" x2="340" y2="{ry}" stroke="{ink}" stroke-opacity=".25"/>'
        b+=f'<rect x="32" y="{ry+15}" width="28" height="28" fill="{ac}" fill-opacity=".15" stroke="{ink}" stroke-width="1"/>'+t(72,ry+27,a,13.5,ink,700)+t(72,ry+44,s,11,mut)+t(326,ry+34,'›',18,ink,400,'end')
    y+=len(rows)*58+52
open(A+'corrugo/preview-more.svg','w').write(phone(bg,b))

# ---------- StealthText HOME (dark palette from Theme.kt, strings from AppScreens.kt) ----------
bg,sf,ink,sub,ac,jade,bd='#0B0A0C','#1A171C','#F4F4F6','#CFCED3','#D3152F','#67C2A6','#55525A'
b=status(ink)+t(20,66,'StealthText',13,sub,600,ls=1)
b+=f'<rect x="20" y="84" width="320" height="236" rx="22" fill="{sf}" stroke="{bd}"/>'
b+=t(38,134,'Your Secrets.',32,ink,800)+t(38,172,'Your Control.',32,ac,800)
b+=t(38,200,'Hide encrypted messages, files and voice',12.5,sub)+t(38,217,'inside photos.',12.5,sub)
b+=f'<rect x="38" y="232" width="236" height="24" rx="12" fill="#1D312C"/><circle cx="52" cy="244" r="4" fill="{jade}"/>'+t(62,248,'Offline and private, AES-256-GCM',11,jade,600)
b+=f'<rect x="38" y="266" width="196" height="40" rx="12" fill="{ac}"/>'+t(136,291,'Encode Text',14,'#fff',700,'middle')+f'<rect x="242" y="266" width="82" height="40" rx="12" fill="none" stroke="{bd}"/>'+t(283,291,'Decode',14,ink,600,'middle')
for i,(a,s) in enumerate([('Encode Text','Hide a message'),('Decode','Reveal anything'),('Hide Files','PDF or TXT'),('Voice Studio','Record and hide')]):
    x=20+(i%2)*164; y=336+(i//2)*98
    b+=f'<rect x="{x}" y="{y}" width="156" height="90" rx="18" fill="{sf}" stroke="{bd}"/><rect x="{x+14}" y="{y+14}" width="32" height="32" rx="10" fill="#3A1520"/><circle cx="{x+30}" cy="{y+30}" r="6" fill="none" stroke="{ac}" stroke-width="2"/>'+t(x+14,y+66,a,14,ink,700)+t(x+14,y+82,s,11,sub)
for i,(a,s) in enumerate([('Invisible Text','Hide a message inside normal-looking text'),('Storm Mode','Survives JPEG compression. Short text only.')]):
    y=544+i*66; b+=f'<rect x="20" y="{y}" width="320" height="58" rx="16" fill="{sf}" stroke="{bd}"/><rect x="34" y="{y+14}" width="30" height="30" rx="9" fill="#3A1520"/>'+t(76,y+27,a,13.5,ink,700)+t(76,y+44,s,10.5,sub)
open(A+'stealthtext/preview-home.svg','w').write(phone(bg,b))

# ---------- StealthText SPY TOOLS ----------
b=status(ink)+t(20,70,'Spy Tools',26,ink,800)+t(20,90,'Specialized cryptographic &amp; steganography utilities',11,sub)
y=122
for grp,rows in [('SHARING',[('Split Secret','Hide one secret across two images'),('Shamir Split','Hide a secret in 3 to 5 images, any chosen number opens it'),('Hanko','Your signing seal and trusted contacts')]),('STEGO',[('Invisible Text','Hide a message inside normal-looking text'),('Storm Mode','Survives JPEG compression. Short text only.'),('Stealth Watermark','Hide a copyright tag in a photo')]),('HYGIENE',[('Cover Scout','Rank photos by how well they hide secrets'),('Clean Photo','Remove location &amp; camera EXIF (single or batch)')])]:
    b+=t(20,y,grp,10.5,ac,700,ls=2)
    for a,s in rows:
        y+=12; b+=f'<rect x="20" y="{y}" width="320" height="50" rx="14" fill="{sf}" stroke="{bd}"/><rect x="32" y="{y+10}" width="30" height="30" rx="9" fill="#3A1520"/>'+t(74,y+22,a,13,ink,700)+t(74,y+39,s if len(s)<52 else s[:50]+'…',10,sub)
        y+=50
    y+=30
open(A+'stealthtext/preview-tools.svg','w').write(phone(bg,b))

for app,names in [('corrugo',['preview-home','preview-more']),('stealthtext',['preview-home','preview-tools'])]:
    for n in names:
        p=A+f'{app}/{n}'
        cairosvg.svg2png(url=p+'.svg',write_to=p+'.png',output_width=720)
print('done')
