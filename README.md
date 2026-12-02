# Nardo Empreiteiro — marca e divulgação

Nova identidade e material de divulgação do **Nardo Empreiteiro** (reformas e construção, Região dos Lagos – RJ). *Mãos pra toda obra.*

- **Media kit:** https://blade0667.github.io/nardo-empreiteiro/
- **Site (fase 2, rascunho):** https://blade0667.github.io/nardo-empreiteiro/fase-2/site/

## Fase 1 — pronto para usar (`fase-1/`)

| Pasta | O que tem |
|---|---|
| `01-logo-e-identidade/` | Logo Casa-N (símbolo, horizontal, empilhado, selo) em SVG e PNG, em cor, marinho, laranja, preto e branco; ícones; **guia da marca** em PDF |
| `02-cartao-de-visita/` | PDFs para a gráfica (frente, verso, faca do hot stamping dourado, faca da resina e frente alternativa sem hot stamping) + `LEIA-ME-GRAFICA.txt` |
| `03-flyer-10x15/` | PDF frente e verso com sangria + `LEIA-ME-GRAFICA.txt` |
| `04-stories-video/` | Dois stories MP4 1080×1920: anúncio padrão e fim de ano |
| `05-facebook/` | Card de post da página e card de anúncio para grupos (1080×1080) + textos prontos |

## Fase 2 — próxima etapa (`fase-2/` e `index.html`)

Site de uma página, adesivo do carro, posts de Instagram, status, calendário. Aguarda fotos das obras e confirmações.

## Contato

WhatsApp (22) 99727-7332 · Instagram [@nardo_empreiteiro](https://instagram.com/nardo_empreiteiro) · Facebook Edinardo Pereira

## Cores e fontes

Laranja obra `#F07F1A` · Marinho `#141C47` · Cal `#F6F3EE` · Barlow Condensed + Barlow (Google Fonts). NARDO e EMPREITEIRO da logo são desenho próprio (formas, sem fonte).

## Regerar

```bash
python fontes/publicar.py --tudo      # impressos, cards, guia, site e pastas de entrega
cd fontes/stories && npm install && npx remotion studio   # editar os vídeos
npx remotion render StoryReforma out/StoryReforma.mp4
```

Os PDFs estão em RGB: peça à gráfica a conversão para CMYK e uma prova antes de imprimir. A logo não passou por busca de registro no INPI.
