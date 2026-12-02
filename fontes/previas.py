"""Prévias com marca d'água para mostrar ao cliente antes da entrega final.

    python fontes/previas.py   ->  entrega-cliente/Previas com marca d'agua/
"""
import os, math, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
F = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(F)
F1 = os.path.join(P, 'fase-1'); LOGOS = os.path.join(F, 'impressos', 'saida', 'logos')
OUT = os.path.join(P, 'entrega-cliente', "Previas com marca d'agua")
FONT = 'C:/Windows/Fonts/bahnschrift.ttf'
TXT = 'PRÉVIA  ·  NARDO EMPREITEIRO  ·  '
RODAPE = 'PRÉVIA PARA APROVAÇÃO · ARQUIVO FINAL APÓS CONFIRMAÇÃO'
CAL, MAR = (246, 243, 238), (20, 28, 71)
MAX = 1200

def marca(w, h):
    """Camada RGBA: texto diagonal repetido + faixa de rodapé."""
    s = max(w, h); fs = max(18, s // 26)
    f = ImageFont.truetype(FONT, fs)
    big = int(math.hypot(w, h)) + fs * 4
    t = Image.new('RGBA', (big, big), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    line = TXT * 12; step = int(fs * 3.2)
    for i, y in enumerate(range(0, big, step)):
        x = -(i % 2) * fs * 6
        d.text((x, y), line, font=f, fill=(255, 255, 255, 70), stroke_width=max(1, fs // 14), stroke_fill=(20, 28, 71, 70))
    t = t.rotate(30, resample=Image.BICUBIC)
    l = (big - w) // 2; t = t.crop((l, (big - h) // 2, l + w, (big - h) // 2 + h))
    # rodapé
    fr = ImageFont.truetype(FONT, max(12, s // 55)); d = ImageDraw.Draw(t)
    bw = d.textlength(RODAPE, font=fr); bh = int(fr.size * 1.9)
    d.rectangle([0, h - bh, w, h], fill=(20, 28, 71, 200))
    d.text(((w - bw) / 2, h - bh + (bh - fr.size) / 2 - fr.size * 0.1), RODAPE, font=fr, fill=(255, 255, 255, 235))
    return t

def salva(img, nome):
    img = img.convert('RGB'); img.thumbnail((MAX, MAX), Image.LANCZOS)
    img = Image.alpha_composite(img.convert('RGBA'), marca(*img.size)).convert('RGB')
    img.save(os.path.join(OUT, nome + '.jpg'), quality=82, optimize=True)

def logo_em(png, fundo, pad=0.18):
    lg = Image.open(os.path.join(LOGOS, png)).convert('RGBA')
    W = int(lg.width * (1 + 2 * pad)); H = max(int(lg.height + lg.width * 2 * pad), int(W * 0.62))
    c = Image.new('RGBA', (W, H), fundo + (255,)); c.alpha_composite(lg, ((W - lg.width) // 2, (H - lg.height) // 2))
    return c

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
im = lambda *p: Image.open(os.path.join(F1, *p))
salva(logo_em('logo-horizontal-fundo-claro.png', CAL), '01 logo')
salva(logo_em('logo-horizontal-branca.png', MAR), '02 logo em fundo azul')
salva(logo_em('logo-empilhada-fundo-claro.png', CAL, .3), '03 logo empilhada')
salva(logo_em('selo.png', CAL, .3), '04 selo')
salva(Image.open(os.path.join(LOGOS, 'foto-de-perfil-whatsapp-instagram.png')), '05 foto de perfil')
salva(im('01-logo-e-identidade', 'previa-guia-da-marca.png'), '06 guia da marca')
salva(im('02-cartao-de-visita', 'previa-cartao-frente.png'), '07 cartao frente')
salva(im('02-cartao-de-visita', 'previa-cartao-verso.png'), '08 cartao verso')
salva(im('03-flyer-10x15', 'previa-flyer-frente.png'), '09 flyer frente')
salva(im('03-flyer-10x15', 'previa-flyer-verso.png'), '10 flyer verso')
salva(im('05-facebook', 'facebook-post-1080.png'), '11 facebook post')
salva(im('05-facebook', 'facebook-anuncio-grupos-1080.png'), '12 facebook anuncio grupos')

# vídeos: 540x960, marca d'água por cima
ov = os.path.join(OUT, '_marca.png'); marca(540, 960).save(ov)
for src, nome in [('StoryReforma.mp4', '13 story vai reformar'), ('StoryFimDeAno.mp4', '14 story fim de ano')]:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(F1, '04-stories-video', src), '-i', ov,
                    '-filter_complex', '[0:v]scale=540:960[v];[v][1:v]overlay=0:0',
                    '-c:v', 'libx264', '-crf', '28', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k',
                    '-movflags', '+faststart', os.path.join(OUT, nome + '.mp4')], check=True)
os.remove(ov)
for n in sorted(os.listdir(OUT)):
    print(f'{os.path.getsize(os.path.join(OUT, n)) / 1e3:7.0f} KB  {n}')
