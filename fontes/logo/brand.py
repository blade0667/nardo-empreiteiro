import re,os
_here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(_here,'final.py')).read().split("os.makedirs")[0]
exec(src.replace('import os',''))
def st(s,var): return s.replace('fill="VAR"',f'style="fill:var({var},currentColor)"')
def defs():
    mkV=sym('ROOFV','NV').replace('fill="NV"','style="fill:var(--mk-n,currentColor)"').replace('fill="ROOFV"','style="fill:var(--mk-roof,currentColor)"')
    return f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="goldg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="414" y2="100"><stop offset="0" stop-color="#9C7A32"/><stop offset=".35" stop-color="#E9D08C"/><stop offset=".6" stop-color="#B58D3E"/><stop offset=".8" stop-color="#F3DE9F"/><stop offset="1" stop-color="#A8843A"/></linearGradient>
<symbol id="mk" viewBox="0 0 256 256" overflow="visible">{mkV}</symbol>
<symbol id="wm" viewBox="0 0 414 100" overflow="visible">{st(wm('VAR'),'--wm')}</symbol>
<symbol id="emp" viewBox="0 0 414 26" overflow="visible">{st(sub('EMPREITEIRO','VAR',414),'--emp')}</symbol>
<symbol id="lock" viewBox="0 0 760 256" overflow="visible"><use href="#mk" width="256" height="256"/><use href="#wm" x="292" y="52" width="447" height="108"/><use href="#emp" x="292" y="186" width="447" height="28"/></symbol>
<symbol id="selo" viewBox="0 0 256 256" overflow="visible"><path style="fill:var(--selo-frame,currentColor)" fill-rule="evenodd" d="M128,4L252,112V252H4V112Z M128,30L232,121V232H24V121Z"/><use href="#mk" x="83" y="58" width="90" height="90"/><use href="#wm" x="48" y="158" width="160" height="38.6"/><use href="#emp" x="48" y="204" width="160" height="10"/></symbol>
<symbol id="zap" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm-3.2 5.2c.3 0 .5 0 .7.5l.9 2.1c.1.2 0 .4-.1.6l-.6.7c-.1.2-.2.3 0 .6.6 1 1.4 1.8 2.4 2.4.3.2.4.1.6 0l.8-.9c.2-.2.4-.2.6-.1l2 .9c.3.1.4.3.4.5 0 .9-.6 1.9-1.7 2.1-1 .2-2.3 0-4.3-1.3-2.2-1.5-3.5-3.6-3.7-4.6-.3-1.3.4-2.5 1.2-3 .2-.1.4-.5.8-.5z"/></symbol>
</defs></svg>'''
def hero(word='#FFFFFF',subc='#C4C8E2',n='#FFFFFF',roof='#F07F1A',cls='hm'):
    parts=re.findall(r'<path[^>]*/>',wm(word)); groups=[parts[0:3],parts[3:5],parts[5:7],parts[7:8],parts[8:9]]
    wmg=''.join(f'<g class="hl" style="--i:{i}">{"".join(g)}</g>' for i,g in enumerate(groups))
    return f'''<svg class="{cls}" viewBox="0 0 414 440" role="img" aria-label="Nardo Empreiteiro"><g transform="translate(79 0)"><rect class="h-dust" x="20" y="242" width="216" height="5" fill="{roof}" opacity=".35"/><path class="h-nl" fill="{n}" d="{NL}"/><path class="h-nd" fill="{n}" d="{ND}"/><path class="h-chim" fill="{roof}" d="{CHIM}"/><path class="h-roof" fill="{roof}" d="{ROOF}"/></g><g transform="translate(0 286)">{wmg}</g><g class="h-emp" transform="translate(0 410)">{sub("EMPREITEIRO",subc,414)}</g></svg>'''
def favicon():
    import urllib.parse
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><rect width="256" height="256" rx="48" fill="#141C47"/><g transform="translate(28 28) scale(.78)">{sym("#F07F1A","#FFFFFF",True)}</g></svg>'
    return urllib.parse.quote(s)
def qr(fill='#141C47'):
    import qrcode,qrcode.image.svg
    img=qrcode.make('https://wa.me/5522997277332?text=Ol%C3%A1%20Nardo%2C%20quero%20um%20or%C3%A7amento',image_factory=qrcode.image.svg.SvgPathImage,border=0,box_size=10)
    s=img.to_string(encoding='unicode'); n=re.search(r'viewBox="0 0 (\d+) ',s).group(1); d=re.search(r' d="([^"]+)"',s).group(1)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path fill="{fill}" d="{d}"/></svg>'
