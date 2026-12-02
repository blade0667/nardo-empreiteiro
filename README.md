# Nardo Empreiteiro — marca e media kit

Nova identidade e material de divulgação do **Nardo Empreiteiro** (reformas e construção, Região dos Lagos – RJ).
*Mãos pra toda obra.*

- **Media kit:** https://blade0667.github.io/nardo-empreiteiro/
- **Site:** https://blade0667.github.io/nardo-empreiteiro/site/

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `index.html` | Media kit: marca, cartão, adesivo do carro, status, posts, calendário, textos prontos, site, impressos e vídeos |
| `site/` | Site de uma página (HTML único, sem build). Formulário abre o WhatsApp com a mensagem pronta |
| `logo/` | Logo Casa-N em SVG: símbolo, horizontal, empilhado e selo, cada um em cor, marinho, laranja, preto e branco. `icones/` tem favicon e ícones de app; `png/` tem versões em alta |
| `impressos/` | PDFs para a gráfica: flyer 10×15 (frente e verso) e cartão 9×5 (frente, verso, faca do dourado e faca da resina). 3 mm de sangria |
| `pecas/` | Imagens de prévia dos impressos |
| `videos/` | Dois stories animados, 1080×1920, 13 s: “Vai reformar?” e “Fim de ano” |
| `fontes/` | Código que gera tudo: geometria da logo (Python), site, impressos e o projeto Remotion dos vídeos |

## Contato

- WhatsApp: (22) 99727-7332
- Instagram: [@nardo_empreiteiro](https://instagram.com/nardo_empreiteiro)
- Facebook: Edinardo Pereira

## Cores

| Nome | HEX |
|---|---|
| Laranja obra | `#F07F1A` |
| Marinho | `#141C47` |
| Cal | `#F6F3EE` |

Fontes: Barlow Condensed e Barlow (Google Fonts). As letras NARDO e EMPREITEIRO da logo são desenhadas como formas, sem depender de fonte.

## Regerar os arquivos

```bash
python fontes/site/build.py          # site/index.html (a partir de site/src.html)
python fontes/print/build.py         # PDFs e prévias dos impressos (usa o Edge/Chrome em modo headless)
cd fontes/stories && npm install && npx remotion studio   # editar os vídeos
npx remotion render StoryReforma out/StoryReforma.mp4
```

Os PDFs estão em RGB: peça à gráfica a conversão para CMYK e uma prova antes de imprimir.

## Antes de usar

- Fotos de obras: os espaços marcados no site e nos posts aguardam fotos reais.
- Confirmar a lista de serviços e as cidades atendidas.
- A logo não passou por busca de registro de marca (INPI).
