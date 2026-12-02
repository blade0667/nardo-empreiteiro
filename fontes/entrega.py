"""Monta a pasta de entrega ao cliente (Fase 1) e o ZIP para mandar pelo WhatsApp.

    python fontes/publicar.py --tudo && python fontes/entrega.py
"""
import os, shutil, glob
F = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(F)
F1 = os.path.join(P, 'fase-1'); LOGOS = os.path.join(F, 'impressos', 'saida', 'logos')
NOME = 'Nardo Empreiteiro - Fase 1'
E = os.path.join(P, 'entrega-cliente', NOME)
shutil.rmtree(os.path.join(P, 'entrega-cliente'), ignore_errors=True)
def cp(src, *dst):
    d = os.path.join(E, *dst); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(src, d)
def txt(s, *dst):
    d = os.path.join(E, *dst); os.makedirs(os.path.dirname(d), exist_ok=True); open(d, 'w', encoding='utf-8').write(s.strip() + '\n')

# 1 Logo
L = '1 - Logo'
for n in ['logo-horizontal-fundo-claro', 'logo-horizontal-fundo-azul', 'logo-horizontal-branca', 'logo-empilhada-fundo-claro',
          'logo-empilhada-branca', 'simbolo', 'selo', 'selo-fundo-azul', 'foto-de-perfil-whatsapp-instagram']:
    cp(os.path.join(LOGOS, n + '.png'), L, n + '.png')
cp(os.path.join(F1, '01-logo-e-identidade', 'guia-da-marca.pdf'), L, 'guia-da-marca.pdf')
for p in glob.glob(os.path.join(F1, '01-logo-e-identidade', '*.svg')):
    cp(p, L, 'vetores (para grafica e bordado)', os.path.basename(p))
# 2 Cartão
C = '2 - Cartao de visita (enviar para a grafica)'
for p in glob.glob(os.path.join(F1, '02-cartao-de-visita', '*.pdf')) + [os.path.join(F1, '02-cartao-de-visita', 'LEIA-ME-GRAFICA.txt')]:
    cp(p, C, os.path.basename(p))
cp(os.path.join(F1, '02-cartao-de-visita', 'previa-cartao-frente.png'), C, 'como vai ficar - frente.png')
cp(os.path.join(F1, '02-cartao-de-visita', 'previa-cartao-verso.png'), C, 'como vai ficar - verso.png')
# 3 Flyer
Y = '3 - Flyer 10x15 (enviar para a grafica)'
cp(os.path.join(F1, '03-flyer-10x15', 'flyer-10x15-frente-e-verso.pdf'), Y, 'flyer-10x15-frente-e-verso.pdf')
cp(os.path.join(F1, '03-flyer-10x15', 'LEIA-ME-GRAFICA.txt'), Y, 'LEIA-ME-GRAFICA.txt')
cp(os.path.join(F1, '03-flyer-10x15', 'previa-flyer-frente.png'), Y, 'como vai ficar - frente.png')
cp(os.path.join(F1, '03-flyer-10x15', 'previa-flyer-verso.png'), Y, 'como vai ficar - verso.png')
# 4 Stories
V = '4 - Stories em video'
cp(os.path.join(F1, '04-stories-video', 'StoryReforma.mp4'), V, 'story-anuncio-vai-reformar.mp4')
cp(os.path.join(F1, '04-stories-video', 'StoryFimDeAno.mp4'), V, 'story-fim-de-ano.mp4')
# 5 Facebook
B = '5 - Facebook'
cp(os.path.join(F1, '05-facebook', 'facebook-post-1080.png'), B, 'post-da-pagina.png')
cp(os.path.join(F1, '05-facebook', 'facebook-anuncio-grupos-1080.png'), B, 'anuncio-para-grupos.png')
cp(os.path.join(F1, '05-facebook', 'textos-para-postar.txt'), B, 'textos-para-postar.txt')

txt('''
NARDO EMPREITEIRO · FASE 1
Mãos pra toda obra

1 - LOGO
  logo-horizontal-fundo-claro.png ... logo principal (orçamento, papel, fundo branco)
  logo-horizontal-fundo-azul.png .... logo pronta em fundo azul
  logo-horizontal-branca.png ........ para usar em cima de fotos escuras
  logo-empilhada-*.png .............. versão em pé (camiseta, adesivo)
  simbolo.png ....................... só a casinha com o N
  selo.png / selo-fundo-azul.png .... selo para uniforme, carro e carimbo
  foto-de-perfil-whatsapp-instagram.png  coloque como foto do WhatsApp Business, Instagram e Facebook
  guia-da-marca.pdf ................. cores, fontes e como usar a logo
  vetores/ .......................... arquivos SVG para gráfica, bordado e adesivo

2 - CARTÃO DE VISITA
  Mande a pasta inteira para a gráfica. O LEIA-ME-GRAFICA.txt explica cada arquivo.
  Acabamento: laminação fosca + símbolo com resina + NARDO em dourado (hot stamping).
  Se a gráfica não fizer hot stamping, ela usa o cartao-frente-sem-hot-stamping.pdf.

3 - FLYER 10x15
  Mande o PDF e o LEIA-ME-GRAFICA.txt para a gráfica. Sugestão: couché 150 g, 1.000 unidades.

4 - STORIES EM VÍDEO
  story-anuncio-vai-reformar.mp4 .... para postar sempre que quiser
  story-fim-de-ano.mp4 .............. postar de 20/12 a 31/12
  WhatsApp: Status > lápis/câmera > escolher o vídeo. Instagram: Stories > escolher o vídeo.

5 - FACEBOOK
  post-da-pagina.png ................ apresentação na página/perfil
  anuncio-para-grupos.png ........... para grupos da Região dos Lagos (1x por semana em cada grupo)
  textos-para-postar.txt ............ texto pronto para colar junto com cada imagem

Contato na arte: WhatsApp (22) 99727-7332 · @nardo_empreiteiro · Facebook Edinardo Pereira
''', 'LEIA-ME.txt')
z = shutil.make_archive(os.path.join(P, 'entrega-cliente', NOME), 'zip', os.path.join(P, 'entrega-cliente'), NOME)
print(z, round(os.path.getsize(z) / 1e6, 1), 'MB')
