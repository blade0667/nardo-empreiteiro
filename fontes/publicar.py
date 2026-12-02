"""Monta as pastas de entrega (fase-1, fase-2) e o index.html do GitHub Pages.

    python fontes/publicar.py            # só organiza
    python fontes/publicar.py --tudo     # regera site e impressos antes
"""
import os, re, shutil, subprocess, sys, glob
F = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(F)
def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
def txt(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8').write(s.strip() + '\n')
if '--tudo' in sys.argv:
    subprocess.run([sys.executable, os.path.join(F, 'impressos', 'build.py')], check=True)
subprocess.run([sys.executable, os.path.join(F, 'site', 'build.py')], check=True)
for d in ('fase-1', 'fase-2'):
    shutil.rmtree(os.path.join(P, d), ignore_errors=True)
OUT = os.path.join(F, 'impressos', 'saida')
f1 = os.path.join(P, 'fase-1')
# 01 logo
L = os.path.join(f1, '01-logo-e-identidade')
shutil.copytree(os.path.join(F, 'logo', 'final'), L)
cp(os.path.join(F, 'logo', 'conceitos', 'concepts.png'), os.path.join(L, 'conceitos-apresentados.png'))
for n in ('guia-da-marca.pdf', 'previa-guia-da-marca.png'): cp(os.path.join(OUT, n), os.path.join(L, n))
txt(os.path.join(L, 'LEIA-ME.txt'), '''
LOGO NARDO EMPREITEIRO (Casa-N)

simbolo-*      só o símbolo (perfil do WhatsApp/Instagram, bordado, carimbo)
horizontal-*   logo principal (cartão, site, orçamento, fachada)
empilhado-*    logo em pé (camiseta, adesivo quadrado)
selo-*         selo em forma de casa (uniforme, carro, carimbo)
simbolo-pequeno*  versão engrossada para tamanhos abaixo de 24 px

Sufixos: -cor (fundo claro), -marinho (fundo azul), -laranja (fundo laranja), -preto e -branco (uma cor).
png/      versões em alta resolução
icones/   favicon e ícones de app
guia-da-marca.pdf  cores, fontes, área de proteção, tamanho mínimo e o que não fazer
''')
# 02 cartão
C = os.path.join(f1, '02-cartao-de-visita')
for p in glob.glob(os.path.join(OUT, 'cartao-*.pdf')) + glob.glob(os.path.join(OUT, 'previa-cartao-*.png')):
    cp(p, os.path.join(C, os.path.basename(p)))
txt(os.path.join(C, 'LEIA-ME-GRAFICA.txt'), '''
CARTÃO DE VISITA · NARDO EMPREITEIRO

Formato final: 90 x 50 mm · arquivos com 3 mm de sangria (96 x 56 mm) · sem marcas de corte
Papel sugerido: couché 300 g ou Supremo 350 g, 4x4 cores, laminação fosca nos dois lados
Quantidade sugerida: 250 ou 500

Arquivos:
  cartao-frente.pdf                        frente SEM o nome NARDO (ele vai em hot stamping)
  cartao-faca-hot-stamping-dourado.pdf     faca do dourado: 100% preto = área do hot stamping
  cartao-faca-resina.pdf                   faca da resina / verniz 3D: 100% preto = símbolo da casa
  cartao-verso.pdf                         verso
  cartao-frente-sem-hot-stamping.pdf       use SE a gráfica não fizer hot stamping (NARDO impresso em dourado chapado)

Cores em RGB: converter para CMYK (perfil Coated FOGRA39 ou o da gráfica) e enviar prova.
Laranja #F07F1A ≈ CMYK 0 60 95 0 · Marinho #141C47 ≈ CMYK 100 90 30 40
Textos e QR code a pelo menos 5 mm da linha de corte. QR code com 16 mm (testado, abre o WhatsApp).
''')
# 03 flyer
Y = os.path.join(f1, '03-flyer-10x15')
for p in glob.glob(os.path.join(OUT, 'flyer-*.pdf')) + glob.glob(os.path.join(OUT, 'previa-flyer-*.png')):
    cp(p, os.path.join(Y, os.path.basename(p)))
txt(os.path.join(Y, 'LEIA-ME-GRAFICA.txt'), '''
FLYER 10x15 · NARDO EMPREITEIRO

Formato final: 100 x 150 mm · arquivo com 3 mm de sangria (106 x 156 mm) · 2 páginas (frente e verso)
Papel sugerido: couché 150 g brilho ou fosco, 4x4 cores
Quantidade sugerida: 1.000

Cores em RGB: converter para CMYK e enviar prova (o laranja pode escurecer um pouco).
Textos e QR code a pelo menos 5 mm da linha de corte.
''')
# 04 stories
V = os.path.join(f1, '04-stories-video')
for p in glob.glob(os.path.join(F, 'stories', 'out', '*')): cp(p, os.path.join(V, os.path.basename(p)))
txt(os.path.join(V, 'LEIA-ME.txt'), '''
STORIES ANIMADOS · 1080 x 1920 · 13 s · MP4 (H.264) · sem som

StoryReforma.mp4   anúncio padrão: "Vai reformar?" + serviços + WhatsApp e QR
StoryFimDeAno.mp4  fim de ano: obrigado + boas festas + agenda de janeiro aberta

WhatsApp: Status > Adicionar > escolher o vídeo.
Instagram: Stories > escolher o vídeo (dá para pôr música do próprio Instagram).
Para editar: fontes/stories (Remotion) -> npm install -> npx remotion studio
''')
# 05 facebook
B = os.path.join(f1, '05-facebook')
for n in ('facebook-post-1080.png', 'facebook-anuncio-grupos-1080.png'): cp(os.path.join(OUT, n), os.path.join(B, n))
k = open(os.path.join(F, 'kit', 'media-kit.html'), encoding='utf-8').read()
fb1 = re.search(r'<pre id="fb1">(.*?)</pre>', k, re.S).group(1); fb2 = re.search(r'<pre id="fb2">(.*?)</pre>', k, re.S).group(1)
txt(os.path.join(B, 'textos-para-postar.txt'), f'POST DA PÁGINA (facebook-post-1080.png)\n\n{fb1}\n\n\nANÚNCIO NOS GRUPOS (facebook-anuncio-grupos-1080.png)\n\n{fb2}\n\nDica: nos grupos, poste no máximo 1x por semana em cada grupo e responda os comentários rápido.')
# fase 2: site
cp(os.path.join(F, 'site', 'index.html'), os.path.join(P, 'fase-2', 'site', 'index.html'))
txt(os.path.join(P, 'fase-2', 'LEIA-ME.txt'), '''
FASE 2 (próxima etapa)

site/                 site de uma página (pronto em rascunho, aguarda fotos reais)
../index.html         media kit completo (status, posts de Instagram, calendário, adesivo do carro)
Pendente: fotos das obras, medidas do vidro do Palio, confirmar serviços e cidades.
''')
# index.html (media kit, versão cliente)
h = k
h, n = re.subn(r'<section>\s*<div class="sec-head">\s*<span class="eyebrow">01 · Diagnóstico</span>.*?</section>\s*', '', h, count=1, flags=re.S)
h, n2 = re.subn(r'\s*<div><span class="chip">Áudio 1</span>.*?</div>', '', h, count=1, flags=re.S)
h = re.sub(r'<span class="mono">Áudio (\d)</span>', r'<span class="mono">Pedido \1</span>', h)
h = h.replace('Proposta para dar ao Nardo uma marca mais limpa e um kit pronto para o fim de ano:', 'Nova marca do Nardo e um kit pronto para o fim de ano:')
i = [0]
def ren(m):
    i[0] += 1; return f'<span class="eyebrow">{i[0]:02d} · '
h = re.sub(r'<span class="eyebrow">\d\d · ', ren, h)
head = '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<link rel="icon" href="fase-1/01-logo-e-identidade/icones/favicon.svg" type="image/svg+xml">\n'
open(os.path.join(P, 'index.html'), 'w', encoding='utf-8').write(head + h + '\n</html>\n')
open(os.path.join(P, '.nojekyll'), 'w').close()
print('ok', n, n2, i[0], 'seções')
