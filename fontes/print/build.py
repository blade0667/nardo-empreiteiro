import sys,os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'..','logo'))
import brand
EDGE=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Barlow:wght@500;600&family=IBM+Plex+Mono:wght@500&display=swap">'
BASE='''*{box-sizing:border-box;margin:0;padding:0}html,body{background:#fff}
:root{--l:#F07F1A;--le:#C9620A;--m:#141C47;--c:#F6F3EE;--d:"Barlow Condensed","Arial Narrow",sans-serif;--b:"Barlow",Arial,sans-serif;--mo:"IBM Plex Mono",monospace;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{position:relative;overflow:hidden;break-after:page}
.pg:last-child{break-after:auto}
svg{display:block}'''
ICONS={'Reformas completas':'<path d="M6 22 24 8l18 14M12 18v24h24V18"/><path d="M20 42V30h8v12"/>',
'Alvenaria e ampliação':'<path d="M4 12h18v8H4zM26 12h18v8H26zM14 24h20v8H14zM4 24h6v8H4zM38 24h6v8h-6zM4 36h18v8H4zM26 36h18v8H26z"/>',
'Reboco e contrapiso':'<path d="M8 40 30 18M26 14l8 8 8-8-8-8zM6 42h10"/>',
'Pisos e revestimentos':'<path d="M6 6h16v16H6zM26 6h16v16H26zM6 26h16v16H6zM26 26h16v16H26z"/>',
'Telhado e laje':'<path d="M4 26 24 8l20 18M10 24l14-12 14 12M14 30l10-8 10 8"/>',
'Acabamento e pintura':'<path d="M10 6h28v12H10zM24 18v8M20 26h8v16h-8z"/>'}
def flyer_pages():
    fr=f'''<div class="pg fr">
  <svg class="lk" viewBox="0 0 760 256" style="--mk-roof:#F07F1A;--mk-n:#fff;--wm:#fff;--emp:#C4C8E2"><use href="#lock"/></svg>
  <svg class="roof" viewBox="0 0 256 140"><path fill="#F07F1A" d="M128,16L246,134H204L128,58L52,134H10Z"/></svg>
  <div class="hd"><span>Vai</span><span>reformar?</span></div>
  <p class="tg">Mãos pra toda obra.</p>
  <div class="band"><div><small>Orçamento sem compromisso</small><b><svg viewBox="0 0 24 24"><use href="#zap"/></svg>(22) 99727-7332</b><em>Atendendo toda a Região dos Lagos</em></div></div>
</div>'''
    svcs=''.join(f'<div class="sv"><svg viewBox="0 0 48 48">{p}</svg><b>{n}</b></div>' for n,p in ICONS.items())
    vs=f'''<div class="pg vs">
  <div class="top"><span class="cota">O que o Nardo faz</span><h2>Da fundação ao acabamento</h2></div>
  <div class="svs">{svcs}</div>
  <div class="steps"><div><i>1</i><b>Chama no WhatsApp</b></div><div><i>2</i><b>Visita e medição</b></div><div><i>3</i><b>Orçamento fechado</b></div></div>
  <p class="cid">Cabo Frio · Búzios · Arraial do Cabo · São Pedro da Aldeia · Iguaba · Araruama · Saquarema</p>
  <div class="ft">
    <div class="qr">{brand.qr()}</div>
    <div class="ct"><small>Aponte a câmera e fale com o Nardo</small><b>(22) 99727-7332</b><span>IG @nardo_empreiteiro</span><span>FB Edinardo Pereira</span></div>
    <svg class="selo" viewBox="0 0 256 256" style="--selo-frame:#F07F1A;--mk-roof:#F07F1A;--mk-n:#fff;--wm:#fff;--emp:#C4C8E2"><use href="#selo"/></svg>
  </div>
</div>'''
    css='''@page{size:106mm 156mm;margin:0}
.pg{width:106mm;height:156mm}
.fr{background:#141C47;color:#fff}
.fr .lk{position:absolute;left:9mm;top:10mm;width:46mm}
.fr .roof{position:absolute;left:9mm;top:27mm;width:88mm}
.fr .hd{position:absolute;left:9mm;top:77mm;font:800 21mm/.86 var(--d);text-transform:uppercase;display:grid}
.fr .hd span:last-child{color:#fff;font-size:17.2mm}
.fr .tg{position:absolute;left:9mm;top:113mm;font:800 8.4mm/1 var(--d);text-transform:uppercase;color:#F07F1A}
.fr ul{position:absolute;left:9mm;top:110mm;list-style:none;display:grid;gap:1.3mm;font:600 3.5mm/1.2 var(--b);color:#C4C8E2}
.fr li{padding-left:4.5mm;position:relative}.fr li::before{content:"";position:absolute;left:0;top:1.9mm;width:2.6mm;height:.6mm;background:#F07F1A}
.fr .band{position:absolute;left:0;right:0;bottom:0;height:30mm;background:#F07F1A;color:#141C47;padding:5mm 9mm 0}
.fr .band small{display:block;font:500 2.6mm/1 var(--mo);letter-spacing:.14em;text-transform:uppercase}
.fr .band b{display:flex;align-items:center;gap:2.5mm;font:800 11.5mm/1 var(--d);margin-top:2mm}
.fr .band b svg{width:9mm;height:9mm;fill:#141C47}
.fr .band em{display:block;font:600 3.2mm/1 var(--b);font-style:normal;margin-top:2mm}
.vs{background:#F6F3EE;color:#141C47}
.vs .top{position:absolute;left:9mm;top:10mm;right:9mm}
.cota{font:500 2.5mm/1 var(--mo);letter-spacing:.14em;text-transform:uppercase;color:#C9620A}
.vs h2{font:800 8mm/.9 var(--d);text-transform:uppercase;margin-top:2mm}
.vs .svs{position:absolute;left:9mm;right:9mm;top:36mm;display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}
.vs .sv{display:flex;align-items:center;gap:2.6mm;background:#fff;border-radius:1.2mm;padding:2.2mm 2.6mm}
.vs .sv svg{width:7.5mm;height:7.5mm;flex:none;stroke:#141C47;stroke-width:2.6;fill:none;stroke-linecap:square}
.vs .sv b{font:700 3.9mm/1 var(--d);text-transform:uppercase}
.vs .steps{position:absolute;left:9mm;right:9mm;top:79mm;display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}
.vs .steps div{display:grid;gap:1.5mm;justify-items:start}
.vs .steps i{width:7mm;height:7mm;border-radius:50%;border:.5mm solid #F07F1A;color:#C9620A;display:grid;place-items:center;font:800 4mm/1 var(--d);font-style:normal}
.vs .steps b{font:700 3.5mm/1.05 var(--d);text-transform:uppercase}
.vs .cid{position:absolute;left:9mm;right:9mm;top:98mm;font:600 2.9mm/1.45 var(--b);color:#5E6274;border-top:.3mm solid #DDD8CF;padding-top:2.5mm}
.vs .ft{position:absolute;left:0;right:0;bottom:0;height:42mm;background:#141C47;color:#fff;display:flex;align-items:center;gap:4mm;padding:0 9mm 3mm}
.vs .qr{background:#fff;padding:1.6mm;border-radius:1mm;width:24mm;flex:none}
.vs .ct{display:grid;gap:1mm;flex:1;min-width:0}
.vs .ct small{font:500 2.2mm/1.2 var(--mo);letter-spacing:.06em;text-transform:uppercase;color:#C4C8E2}
.vs .ct b{font:800 6.2mm/1 var(--d);color:#F07F1A;white-space:nowrap}
.vs .ct span{font:600 3mm/1.2 var(--b)}
.vs .selo{width:17mm;height:17mm;flex:none;transform:rotate(-6deg)}'''
    return css,[('frente',fr),('verso',vs)]
def card_pages():
    fr='''<div class="pg cf"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg><svg class="w" viewBox="0 0 414 100" style="--wm:url(#goldg)"><use href="#wm"/></svg><p>Mãos pra toda obra</p></div>'''
    vs=f'''<div class="pg cv"><i class="strip"></i><div class="who"><b>Edinardo Pereira</b><span>Nardo Empreiteiro</span><em>Reformas · Alvenaria · Reboco<br>Pisos e revestimentos · Telhado</em></div>
<div class="ct"><b>(22) 99727-7332</b><span>IG @nardo_empreiteiro</span><span>FB Edinardo Pereira</span><span>Região dos Lagos – RJ</span></div><div class="qr">{brand.qr()}</div></div>'''
    foil='''<div class="pg mask"><svg class="w" viewBox="0 0 414 100" style="--wm:#000"><use href="#wm"/></svg><p class="lb">FACA HOT STAMPING DOURADO · 100% preto = dourado</p></div>'''
    resin='''<div class="pg mask"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#000;--mk-n:#000"><use href="#mk"/></svg><p class="lb">FACA RESINA / VERNIZ 3D · 100% preto = resina</p></div>'''
    css='''@page{size:96mm 56mm;margin:0}
.pg{width:96mm;height:56mm}
.cf{background:#141C47}
.mk{position:absolute;left:37mm;top:9mm;width:22mm;height:22mm}
.w{position:absolute;left:31mm;top:33mm;width:34mm}
.cf p{position:absolute;left:0;right:0;top:45mm;text-align:center;font:600 2.3mm/1 var(--d);letter-spacing:.32em;text-transform:uppercase;color:#C4C8E2}
.cv{background:#F6F3EE;color:#141C47}
.cv .strip{position:absolute;left:0;top:0;bottom:0;width:7mm;background:#F07F1A}
.cv .who{position:absolute;left:11mm;top:8mm}
.cv .who b{display:block;font:800 5.4mm/1 var(--d);text-transform:uppercase}
.cv .who span{display:block;font:600 2.4mm/1 var(--d);letter-spacing:.24em;text-transform:uppercase;color:#C9620A;margin-top:1.2mm}
.cv .who em{display:block;font:500 2.1mm/1.45 var(--b);font-style:normal;color:#3B4166;margin-top:2.4mm}
.cv .ct{position:absolute;left:11mm;bottom:7mm;display:grid;gap:.5mm}
.cv .ct b{font:800 5.2mm/1 var(--d);margin-bottom:.8mm}
.cv .ct span{font:500 2mm/1.2 var(--mo);color:#3B4166}
.cv .qr{position:absolute;right:8mm;bottom:7mm;width:17mm}
.mask{background:#fff}
.mask .lb{position:absolute;left:4mm;bottom:3mm;font:500 1.6mm/1 var(--mo);color:#999}'''
    return css,[('frente',fr),('verso',vs),('faca-dourado',foil),('faca-resina',resin)]
def doc(css,pages,guides=False):
    g='.pg::after{content:"";position:absolute;inset:3mm;outline:.2mm dashed rgba(255,0,0,.6);pointer-events:none}' if guides else ''
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{FONTS}<style>{BASE}{css}{g}</style></head><body>{brand.defs()}{"".join(p for _,p in pages)}</body></html>'
def run(*a): subprocess.run([EDGE,'--headless','--disable-gpu','--hide-scrollbars','--virtual-time-budget=6000',*a],check=True,capture_output=True)
os.makedirs(os.path.join(D,'out'),exist_ok=True); os.makedirs(os.path.join(D,'preview'),exist_ok=True)
for name,(css,pages),(w,h) in [('flyer-10x15',flyer_pages(),(106,156)),('cartao-9x5',card_pages(),(96,56))]:
    p=os.path.join(D,name+'.html'); open(p,'w',encoding='utf-8').write(doc(css,pages))
    run('--no-pdf-header-footer',f'--print-to-pdf={os.path.join(D,"out",name+".pdf")}','file:///'+p.replace('\\','/'))
    for pn,pg in pages:
        pp=os.path.join(D,'preview',f'{name}-{pn}.html'); open(pp,'w',encoding='utf-8').write(doc(css,[(pn,pg)]))
        W=round(w/25.4*96); H=round(h/25.4*96)
        run('--force-device-scale-factor=3',f'--window-size={W},{H}',f'--screenshot={os.path.join(D,"preview",f"{name}-{pn}.png")}','file:///'+pp.replace('\\','/'))
print('ok')
