"""Gera as peças da Fase 1: cartão, flyer, cards de Facebook e guia da marca.

Saída em fontes/impressos/saida/. Rodar:  python fontes/impressos/build.py
Usa o Microsoft Edge (ou Chrome) em modo headless para PDF e PNG.
"""
import os, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'logo'))
import brand  # noqa: E402

OUT = os.path.join(D, 'saida')
BROWSERS = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
            r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
            r'C:\Program Files\Google\Chrome\Application\chrome.exe']
EDGE = next(b for b in BROWSERS if os.path.exists(b))

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Barlow:wght@500;600&family=IBM+Plex+Mono:wght@500&display=swap">'
BASE = '''*{box-sizing:border-box;margin:0;padding:0}html,body{background:transparent}
:root{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{position:relative;overflow:hidden;break-after:page}
.pg:last-child{break-after:auto}
svg{display:block}
.D{font-family:"Barlow Condensed","Arial Narrow",sans-serif}'''
DISP = '"Barlow Condensed","Arial Narrow",sans-serif'
BODY = '"Barlow",Arial,sans-serif'
MONO = '"IBM Plex Mono",monospace'
ICONS = {
    'Reformas completas': '<path d="M6 22 24 8l18 14M12 18v24h24V18"/><path d="M20 42V30h8v12"/>',
    'Alvenaria e ampliação': '<path d="M4 12h18v8H4zM26 12h18v8H26zM14 24h20v8H14zM4 24h6v8H4zM38 24h6v8h-6zM4 36h18v8H4zM26 36h18v8H26z"/>',
    'Reboco e contrapiso': '<path d="M8 40 30 18M26 14l8 8 8-8-8-8zM6 42h10"/>',
    'Pisos e revestimentos': '<path d="M6 6h16v16H6zM26 6h16v16H26zM6 26h16v16H6zM26 26h16v16H26z"/>',
    'Telhado e laje': '<path d="M4 26 24 8l20 18M10 24l14-12 14 12M14 30l10-8 10 8"/>',
    'Acabamento e pintura': '<path d="M10 6h28v12H10zM24 18v8M20 26h8v16h-8z"/>',
}
NAVY = '--mk-roof:#F07F1A;--mk-n:#fff;--wm:#fff;--emp:#C4C8E2;--selo-frame:#F07F1A'


def doc(css, body):
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{FONTS}<style>{BASE}{css}</style></head><body>{brand.defs()}{body}</body></html>'


def run(*a):
    subprocess.run([EDGE, '--headless', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=8000', *a],
                   check=True, capture_output=True)


def url(p):
    return 'file:///' + p.replace('\\', '/')


def pdf(name, css, pages):
    p = os.path.join(OUT, 'tmp', name + '.html')
    open(p, 'w', encoding='utf-8').write(doc(css, ''.join(pages)))
    run('--no-pdf-header-footer', f'--print-to-pdf={os.path.join(OUT, name + ".pdf")}', url(p))


def png(name, css, page, w_px, h_px, scale=1):
    p = os.path.join(OUT, 'tmp', name + '.html')
    open(p, 'w', encoding='utf-8').write(doc(css, page))
    run(f'--force-device-scale-factor={scale}', f'--window-size={w_px},{h_px}',
        f'--screenshot={os.path.join(OUT, name + ".png")}', url(p))


MM = 96 / 25.4  # px por mm em 1x

# ---------------------------------------------------------------- cartão 90×50 (+3 mm de sangria)
CARD_CSS = f'''@page{{size:96mm 56mm;margin:0}}
.pg{{width:96mm;height:56mm}}
.cf{{background:#141C47}}
.cf .mk{{position:absolute;left:37mm;top:9mm;width:22mm;height:22mm}}
.w{{position:absolute;left:31mm;top:33mm;width:34mm}}
.cf p{{position:absolute;left:0;right:0;top:45mm;text-align:center;font:600 2.4mm/1 {DISP};letter-spacing:.32em;text-transform:uppercase;color:#C4C8E2}}
.cv{{background:#F6F3EE;color:#141C47}}
.cv .strip{{position:absolute;left:0;top:0;bottom:0;width:7.5mm;background:#F07F1A}}
.cv .who{{position:absolute;left:12mm;top:8mm}}
.cv .who b{{display:block;font:800 5.4mm/1 {DISP};text-transform:uppercase}}
.cv .who span{{display:block;font:600 2.4mm/1 {DISP};letter-spacing:.24em;text-transform:uppercase;color:#C9620A;margin-top:1.2mm}}
.cv .who em{{display:block;font:500 2.2mm/1.45 {BODY};font-style:normal;color:#3B4166;margin-top:2.2mm}}
.cv .ct{{position:absolute;left:12mm;bottom:8.5mm;display:grid;gap:.5mm}}
.cv .ct b{{font:800 5.2mm/1 {DISP};margin-bottom:.8mm}}
.cv .ct span{{font:500 2.2mm/1.2 {MONO};color:#3B4166}}
.cv .qr{{position:absolute;right:8.5mm;bottom:8.5mm;width:16mm}}
.mask{{background:#fff}}'''
CARD_FRONT_FOIL = f'<div class="pg cf"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg><p>Mãos pra toda obra</p></div>'
CARD_FRONT_FLAT = f'<div class="pg cf"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg><svg class="w" viewBox="0 0 414 100" style="--wm:#C9A452"><use href="#wm"/></svg><p>Mãos pra toda obra</p></div>'
CARD_FRONT_MOCK = f'<div class="pg cf"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg><svg class="w" viewBox="0 0 414 100" style="--wm:url(#goldg)"><use href="#wm"/></svg><p>Mãos pra toda obra</p></div>'
CARD_BACK = f'''<div class="pg cv"><i class="strip"></i><div class="who"><b>Edinardo Pereira</b><span>Nardo Empreiteiro</span><em>Reformas · Alvenaria · Reboco<br>Pisos e revestimentos · Telhado</em></div>
<div class="ct"><b>(22) 99727-7332</b><span>IG @nardo_empreiteiro</span><span>FB Edinardo Pereira</span><span>Região dos Lagos – RJ</span></div><div class="qr">{brand.qr()}</div></div>'''
CARD_FOIL = '<div class="pg mask"><svg class="w" viewBox="0 0 414 100" style="--wm:#000"><use href="#wm"/></svg></div>'
CARD_RESIN = '<div class="pg mask"><svg class="mk" viewBox="0 0 256 256" style="--mk-roof:#000;--mk-n:#000;position:absolute;left:37mm;top:9mm;width:22mm;height:22mm"><use href="#mk"/></svg></div>'

# ---------------------------------------------------------------- flyer 100×150 (+3 mm)
FLY_CSS = f'''@page{{size:106mm 156mm;margin:0}}
.pg{{width:106mm;height:156mm}}
.fr{{background:#141C47;color:#fff}}
.fr .lk{{position:absolute;left:9mm;top:10mm;width:46mm}}
.fr .roof{{position:absolute;left:9mm;top:27mm;width:80mm}}
.fr .hd{{position:absolute;left:9mm;top:72mm;font:800 21mm/.86 {DISP};text-transform:uppercase;display:grid}}
.fr .hd span:last-child{{font-size:17.2mm}}
.fr .tg{{position:absolute;left:9mm;top:107mm;font:800 8.4mm/1 {DISP};text-transform:uppercase;color:#F07F1A}}
.fr .band{{position:absolute;left:0;right:0;bottom:0;height:37mm;background:#F07F1A;color:#141C47;padding:6.5mm 9mm 0}}
.fr .band small{{display:block;font:500 2.6mm/1 {MONO};letter-spacing:.14em;text-transform:uppercase}}
.fr .band b{{display:flex;align-items:center;gap:2.5mm;font:800 11.5mm/1 {DISP};margin-top:2mm}}
.fr .band b svg{{width:9mm;height:9mm;fill:#141C47}}
.fr .band em{{display:block;font:600 3.2mm/1 {BODY};font-style:normal;margin-top:2.2mm}}
.vs{{background:#F6F3EE;color:#141C47}}
.vs .top{{position:absolute;left:9mm;top:10mm;right:9mm}}
.cota{{font:500 2.5mm/1 {MONO};letter-spacing:.14em;text-transform:uppercase;color:#C9620A}}
.vs h2{{font:800 8mm/.9 {DISP};text-transform:uppercase;margin-top:2mm}}
.vs .svs{{position:absolute;left:9mm;right:9mm;top:35mm;display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}}
.vs .sv{{display:flex;align-items:center;gap:2.6mm;background:#fff;border-radius:1.2mm;padding:2.2mm 2.6mm}}
.vs .sv svg{{width:7.5mm;height:7.5mm;flex:none;stroke:#141C47;stroke-width:2.6;fill:none;stroke-linecap:square}}
.vs .sv b{{font:700 3.9mm/1 {DISP};text-transform:uppercase}}
.vs .steps{{position:absolute;left:9mm;right:9mm;top:80.5mm;display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}}
.vs .steps div{{display:grid;gap:1.5mm;justify-items:start}}
.vs .steps i{{width:7mm;height:7mm;border-radius:50%;border:.5mm solid #F07F1A;color:#C9620A;display:grid;place-items:center;font:800 4mm/1 {DISP};font-style:normal}}
.vs .steps b{{font:700 3.5mm/1.05 {DISP};text-transform:uppercase}}
.vs .cid{{position:absolute;left:9mm;right:9mm;top:97.5mm;font:600 2.9mm/1.45 {BODY};color:#5E6274;border-top:.3mm solid #DDD8CF;padding-top:2.5mm}}
.vs .ft{{position:absolute;left:0;right:0;bottom:0;height:46mm;background:#141C47;color:#fff;display:flex;align-items:center;gap:4mm;padding:0 9mm 6mm}}
.vs .qr{{background:#fff;padding:1.6mm;border-radius:1mm;width:24mm;flex:none}}
.vs .ct{{display:grid;gap:1mm;flex:1;min-width:0}}
.vs .ct small{{font:500 2.2mm/1.2 {MONO};letter-spacing:.06em;text-transform:uppercase;color:#C4C8E2}}
.vs .ct b{{font:800 6.2mm/1 {DISP};color:#F07F1A;white-space:nowrap}}
.vs .ct span{{font:600 3mm/1.2 {BODY}}}
.vs .selo{{width:17mm;height:17mm;flex:none;transform:rotate(-6deg)}}'''
FLY_FRONT = f'''<div class="pg fr">
  <svg class="lk" viewBox="0 0 760 256" style="{NAVY}"><use href="#lock"/></svg>
  <svg class="roof" viewBox="0 0 256 140"><path fill="#F07F1A" d="M128,16L246,134H204L128,58L52,134H10Z"/></svg>
  <div class="hd"><span>Vai</span><span>reformar?</span></div>
  <p class="tg">Mãos pra toda obra.</p>
  <div class="band"><small>Orçamento sem compromisso</small><b><svg viewBox="0 0 24 24"><use href="#zap"/></svg>(22) 99727-7332</b><em>Atendendo toda a Região dos Lagos</em></div>
</div>'''
_svcs = ''.join(f'<div class="sv"><svg viewBox="0 0 48 48">{p}</svg><b>{n}</b></div>' for n, p in ICONS.items())
FLY_BACK = f'''<div class="pg vs">
  <div class="top"><span class="cota">O que o Nardo faz</span><h2>Da fundação ao acabamento</h2></div>
  <div class="svs">{_svcs}</div>
  <div class="steps"><div><i>1</i><b>Chama no WhatsApp</b></div><div><i>2</i><b>Visita e medição</b></div><div><i>3</i><b>Orçamento fechado</b></div></div>
  <p class="cid">Cabo Frio · Búzios · Arraial do Cabo · São Pedro da Aldeia · Iguaba · Araruama · Saquarema</p>
  <div class="ft">
    <div class="qr">{brand.qr()}</div>
    <div class="ct"><small>Aponte a câmera e fale com o Nardo</small><b>(22) 99727-7332</b><span>IG @nardo_empreiteiro</span><span>FB Edinardo Pereira</span></div>
    <svg class="selo" viewBox="0 0 256 256" style="{NAVY}"><use href="#selo"/></svg>
  </div>
</div>'''

# ---------------------------------------------------------------- cards de Facebook 1080×1080
FB_CSS = f'''.pg{{width:1080px;height:1080px}}
.grid::before{{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:72px 72px}}
.post{{background:#141C47;color:#fff}}
.post .big{{position:absolute;right:-120px;top:120px;width:720px;height:720px;opacity:.14}}
.post .lk{{position:absolute;left:80px;top:80px;width:330px}}
.post h1{{position:absolute;left:80px;top:250px;width:900px;font:800 120px/.86 {DISP};text-transform:uppercase}}
.post h1 em{{display:block;font-style:normal;color:#F07F1A;font-size:76px;margin-top:14px}}
.post .sv{{position:absolute;left:80px;top:600px;display:grid;grid-template-columns:1fr 1fr;gap:18px 40px;width:900px}}
.post .sv span{{display:flex;align-items:center;gap:18px;white-space:nowrap;font:700 42px/1 {DISP};text-transform:uppercase;color:#E6E8F4}}
.post .sv span::before{{content:"";width:34px;height:9px;background:#F07F1A;flex:none}}
.post .ft{{position:absolute;left:0;right:0;bottom:0;height:200px;background:#F07F1A;color:#141C47;display:flex;align-items:center;justify-content:space-between;padding:0 80px}}
.post .ft b{{display:flex;align-items:center;gap:20px;font:800 84px/1 {DISP}}}
.post .ft b svg{{width:70px;height:70px;fill:#141C47}}
.post .ft span{{font:600 30px/1.3 {BODY};text-align:right}}
.ad{{background:#F07F1A;color:#141C47}}
.ad .tp{{position:absolute;left:0;right:0;top:0;height:640px;background:#141C47;color:#fff}}
.ad .tag{{position:absolute;left:80px;top:80px;font:500 30px/1 {MONO};letter-spacing:.14em;text-transform:uppercase;color:#F07F1A}}
.ad .roof{{position:absolute;left:80px;top:124px;width:420px}}
.ad h1{{position:absolute;left:80px;top:360px;font:800 170px/.84 {DISP};text-transform:uppercase}}
.ad h1 span{{display:block;font-size:134px}}
.ad .selo{{position:absolute;right:80px;top:84px;width:220px;height:220px;transform:rotate(-6deg)}}
.ad .ofs{{position:absolute;left:80px;right:80px;top:684px;display:flex;gap:14px;flex-wrap:wrap}}
.ad .ofs span{{font:700 34px/1 {DISP};text-transform:uppercase;border:4px solid #141C47;border-radius:6px;padding:12px 18px}}
.ad .ofs span:first-child{{background:#141C47;color:#fff}}
.ad .cta{{position:absolute;left:80px;right:80px;bottom:62px;display:flex;align-items:flex-end;justify-content:space-between}}
.ad .cta small{{display:block;font:500 28px/1 {MONO};letter-spacing:.12em;text-transform:uppercase}}
.ad .cta b{{display:flex;align-items:center;gap:20px;font:800 104px/1 {DISP};margin-top:14px}}
.ad .cta b svg{{width:84px;height:84px;fill:#141C47}}'''
FB_POST = f'''<div class="pg post grid">
  <svg class="big" viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg>
  <svg class="lk" viewBox="0 0 760 256" style="{NAVY}"><use href="#lock"/></svg>
  <h1>Reforma e<br>construção<em>na Região dos Lagos</em></h1>
  <div class="sv"><span>Reformas completas</span><span>Alvenaria</span><span>Reboco e contrapiso</span><span>Pisos e revestimentos</span><span>Telhado e laje</span><span>Acabamento</span></div>
  <div class="ft"><b><svg viewBox="0 0 24 24"><use href="#zap"/></svg>(22) 99727-7332</b><span>Mãos pra toda obra<br>@nardo_empreiteiro</span></div>
</div>'''
FB_AD = f'''<div class="pg ad">
  <div class="tp grid">
    <span class="tag">Cabo Frio e região</span>
    <svg class="roof" viewBox="0 0 256 140"><path fill="#F07F1A" d="M128,16L246,134H204L128,58L52,134H10Z"/></svg>
    <h1>Vai<span>reformar?</span></h1>
    <svg class="selo" viewBox="0 0 256 256" style="{NAVY}"><use href="#selo"/></svg>
  </div>
  <div class="ofs"><span>Orçamento sem compromisso</span><span>Agenda de janeiro aberta</span><span>Reforma · Piso · Telhado</span></div>
  <div class="cta"><div><small>Chama no WhatsApp</small><b><svg viewBox="0 0 24 24"><use href="#zap"/></svg>(22) 99727-7332</b></div></div>
</div>'''

# ---------------------------------------------------------------- guia da marca (A4 paisagem)
GUIA_CSS = f'''@page{{size:297mm 210mm;margin:0}}
.pg{{width:297mm;height:210mm;background:#F6F3EE;color:#141C47;padding:14mm 16mm;display:grid;grid-template-columns:1.25fr 1fr;gap:10mm}}
h1{{font:800 13mm/.9 {DISP};text-transform:uppercase}}
h2{{font:700 4.4mm/1 {DISP};text-transform:uppercase;letter-spacing:.04em;margin-bottom:3mm}}
p,li{{font:500 3.1mm/1.45 {BODY};color:#3B4166}}
.cota{{font:500 2.4mm/1 {MONO};letter-spacing:.14em;text-transform:uppercase;color:#C9620A;display:block;margin-bottom:3mm}}
.col{{display:grid;gap:6mm;align-content:start}}
.tiles{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm}}
.tile{{border-radius:2mm;height:30mm;display:grid;place-items:center;padding:4mm}}
.tile svg{{width:100%;max-height:22mm}}
.cs{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}
.c{{border-radius:2mm;overflow:hidden;border:.3mm solid #DDD8CF;background:#fff}}
.c i{{display:block;height:14mm}}
.c div{{padding:2mm 3mm;font:500 2.3mm/1.5 {MONO}}}
.c b{{display:block;font:700 3.4mm/1.2 {DISP};text-transform:uppercase}}
.ty{{display:grid;gap:1mm}}
.ty .a{{font:800 10mm/1 {DISP};text-transform:uppercase}}
.ty .b{{font:500 4mm/1.3 {BODY}}}
.rules{{display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.clear{{position:relative;border:.3mm dashed #C9620A;padding:6mm;background:#fff;border-radius:1mm}}
.clear svg{{width:100%}}
ul{{padding-left:4mm;display:grid;gap:1mm}}
.no{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}
.no div{{background:#fff;border-radius:2mm;padding:3mm;display:grid;gap:2mm;justify-items:center;text-align:center;font:600 2.4mm/1.3 {BODY};color:#C0392B}}
.no svg{{width:20mm;height:12mm}}'''
GUIA = f'''<div class="pg">
 <div class="col">
  <div><span class="cota">Guia da marca · Nardo Empreiteiro</span><h1>Casa-N</h1>
  <p style="margin-top:3mm;max-width:150mm">O N do Nardo forma a casa: a perna direita sobe e vira a chaminé. Telhado e chaminé sempre na cor de destaque; o N acompanha o texto. O selo é a versão de apoio para uniforme, carro e carimbo.</p></div>
  <div class="tiles">
   <div class="tile" style="background:#141C47"><svg viewBox="0 0 760 256" style="{NAVY}"><use href="#lock"/></svg></div>
   <div class="tile" style="background:#F07F1A"><svg viewBox="0 0 760 256" style="--mk-roof:#fff;--mk-n:#141C47;--wm:#141C47;--emp:#141C47"><use href="#lock"/></svg></div>
   <div class="tile" style="background:#fff;border:.3mm solid #DDD8CF"><svg viewBox="0 0 760 256" style="--mk-roof:#F07F1A;--mk-n:#141C47;--wm:#141C47;--emp:#C9620A"><use href="#lock"/></svg></div>
   <div class="tile" style="background:#141C47"><svg viewBox="0 0 256 256" style="{NAVY}"><use href="#selo"/></svg></div>
   <div class="tile" style="background:#fff;border:.3mm solid #DDD8CF"><svg viewBox="0 0 760 256" style="--mk-roof:#000;--mk-n:#000;--wm:#000;--emp:#000"><use href="#lock"/></svg></div>
   <div class="tile" style="background:#141C47"><svg viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#fff"><use href="#mk"/></svg></div>
  </div>
  <div class="rules">
   <div><h2>Área de proteção</h2><div class="clear"><svg viewBox="0 0 760 256" style="--mk-roof:#F07F1A;--mk-n:#141C47;--wm:#141C47;--emp:#C9620A"><use href="#lock"/></svg></div><p style="margin-top:2mm">Deixe em volta da logo um espaço livre igual à largura da chaminé × 2.</p></div>
   <div><h2>Tamanho mínimo</h2><ul><li>Logo horizontal: 30 mm de largura impresso, 120 px na tela</li><li>Símbolo sozinho: 8 mm ou 24 px (abaixo disso, use <i>simbolo-pequeno</i>)</li><li>Selo: 18 mm</li></ul></div>
  </div>
 </div>
 <div class="col">
  <div><h2>Cores</h2><div class="cs">
   <div class="c"><i style="background:#F07F1A"></i><div><b>Laranja obra</b>#F07F1A<br>RGB 240 127 26<br>CMYK 0 60 95 0</div></div>
   <div class="c"><i style="background:#141C47"></i><div><b>Marinho</b>#141C47<br>RGB 20 28 71<br>CMYK 100 90 30 40</div></div>
   <div class="c"><i style="background:#F6F3EE"></i><div><b>Cal</b>#F6F3EE<br>RGB 246 243 238<br>CMYK 2 3 5 0</div></div>
  </div><p style="margin-top:2mm">Dourado só em hot stamping (cartão). Para impressão comum, use #C9A452.</p></div>
  <div><h2>Tipografia</h2><div class="ty"><span class="a">Barlow Condensed</span><span class="b">Barlow para textos, orçamentos e legendas</span><span style="font:500 3mm/1 'IBM Plex Mono',monospace">IBM Plex Mono · medidas, telefones, rótulos</span></div><p style="margin-top:2mm">Todas gratuitas no Google Fonts. NARDO e EMPREITEIRO da logo são desenho próprio: não redigitar com fonte.</p></div>
  <div><h2>Não fazer</h2><div class="no">
   <div><svg viewBox="0 0 256 256" style="--mk-roof:#3BA55C;--mk-n:#C0392B"><use href="#mk"/></svg>Trocar as cores</div>
   <div><svg viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#141C47;transform:scaleX(1.6)"><use href="#mk"/></svg>Esticar ou achatar</div>
   <div><svg viewBox="0 0 256 256" style="--mk-roof:#F07F1A;--mk-n:#141C47;filter:drop-shadow(3px 3px 0 #999)"><use href="#mk"/></svg>Sombra, contorno ou degradê</div>
  </div></div>
 </div>
</div>'''


# ---------------------------------------------------------------- PNGs da logo para o cliente (fundo transparente)
CLARO = '--mk-roof:#F07F1A;--mk-n:#141C47;--wm:#141C47;--emp:#C9620A;--selo-frame:#141C47'
BRANCO = '--mk-roof:#fff;--mk-n:#fff;--wm:#fff;--emp:#fff;--selo-frame:#fff'
STACK = '<svg viewBox="0 0 414 430" style="width:100%;height:100%;{st}"><use href="#mk" x="79" y="0" width="256" height="256"/><use href="#wm" x="0" y="282" width="414" height="100"/><use href="#emp" x="0" y="404" width="414" height="26"/></svg>'
LOGOS = [  # nome, w, h, fundo, svg
    ('logo-horizontal-fundo-claro', 760, 256, 'transparent', '<svg viewBox="0 0 760 256" style="width:100%;height:100%;' + CLARO + '"><use href="#lock"/></svg>'),
    ('logo-horizontal-fundo-azul', 880, 340, '#141C47', '<svg viewBox="-60 -42 880 340" style="width:100%;height:100%;' + NAVY + '"><use href="#lock" width="760" height="256"/></svg>'),
    ('logo-horizontal-branca', 760, 256, 'transparent', '<svg viewBox="0 0 760 256" style="width:100%;height:100%;' + BRANCO + '"><use href="#lock"/></svg>'),
    ('logo-empilhada-fundo-claro', 414, 430, 'transparent', STACK.format(st=CLARO)),
    ('logo-empilhada-branca', 414, 430, 'transparent', STACK.format(st=BRANCO)),
    ('selo', 256, 256, 'transparent', '<svg viewBox="0 0 256 256" style="width:100%;height:100%;' + CLARO + '"><use href="#selo"/></svg>'),
    ('selo-fundo-azul', 320, 320, '#141C47', '<svg viewBox="-32 -32 320 320" style="width:100%;height:100%;' + NAVY + '"><use href="#selo" width="256" height="256"/></svg>'),
    ('simbolo', 256, 256, 'transparent', '<svg viewBox="0 0 256 256" style="width:100%;height:100%;' + CLARO + '"><use href="#mk"/></svg>'),
    ('foto-de-perfil-whatsapp-instagram', 360, 360, '#141C47', '<svg viewBox="-70 -62 396 396" style="width:100%;height:100%;' + NAVY + '"><use href="#mk" width="256" height="256"/></svg>'),
]


def logos():
    for name, w, h, bg, svg in LOGOS:
        css = f'html,body{{background:{bg}}}.pg{{width:{w}px;height:{h}px;background:{bg}}}'
        p = os.path.join(OUT, 'tmp', name + '.html')
        open(p, 'w', encoding='utf-8').write(doc(css, f'<div class="pg">{svg}</div>'))
        scale = 3 if name != 'foto-de-perfil-whatsapp-instagram' else 3
        run('--default-background-color=00000000', f'--force-device-scale-factor={scale}', f'--window-size={w},{h}',
            f'--screenshot={os.path.join(OUT, "logos", name + ".png")}', url(p))


def main():
    os.makedirs(os.path.join(OUT, 'tmp'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'logos'), exist_ok=True)
    logos()
    # cartão
    pdf('cartao-frente', CARD_CSS, [CARD_FRONT_FOIL])
    pdf('cartao-frente-sem-hot-stamping', CARD_CSS, [CARD_FRONT_FLAT])
    pdf('cartao-verso', CARD_CSS, [CARD_BACK])
    pdf('cartao-faca-hot-stamping-dourado', CARD_CSS, [CARD_FOIL])
    pdf('cartao-faca-resina', CARD_CSS, [CARD_RESIN])
    W, H = round(96 * MM), round(56 * MM)
    for n, pg in [('previa-cartao-frente', CARD_FRONT_MOCK), ('previa-cartao-verso', CARD_BACK),
                  ('previa-cartao-faca-dourado', CARD_FOIL), ('previa-cartao-faca-resina', CARD_RESIN)]:
        png(n, CARD_CSS, pg, W, H, 3)
    # flyer
    pdf('flyer-10x15-frente-e-verso', FLY_CSS, [FLY_FRONT, FLY_BACK])
    W, H = round(106 * MM), round(156 * MM)
    png('previa-flyer-frente', FLY_CSS, FLY_FRONT, W, H, 3)
    png('previa-flyer-verso', FLY_CSS, FLY_BACK, W, H, 3)
    # facebook
    png('facebook-post-1080', FB_CSS, FB_POST, 1080, 1080)
    png('facebook-anuncio-grupos-1080', FB_CSS, FB_AD, 1080, 1080)
    # guia
    pdf('guia-da-marca', GUIA_CSS, [GUIA])
    png('previa-guia-da-marca', GUIA_CSS, GUIA, round(297 * MM), round(210 * MM), 2)
    print('ok ->', OUT)


if __name__ == '__main__':
    main()
