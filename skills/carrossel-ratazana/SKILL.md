---
name: carrossel-ratazana
description: Cria carrosséis editoriais de 7 slides com prompts de imagem, identidade visual configurável e render final em HTML + PNG.
---

# Skill: carrossel-ratazana

## Objetivo

Transformar uma pauta em:

- roteiro de 7 slides
- prompts para imagens dos slides `1, 2, 4 e 6`
- carrossel consistente visualmente

## Setup inicial

Antes de qualquer carrossel, pedir:

1. nome da marca
2. handle
3. cor principal de destaque
4. 3 imagens de referência da identidade visual
5. objetivo do post
6. CTA

## Regra de consistência

Se o carrossel usar amarelo como destaque:

- use amarelo em todos os slides
- não misture com roxo em outros slides

Se usar roxo:

- mantenha roxo em tudo

## Estrutura padrão

- slide 1: capa com imagem
- slide 2: desenvolvimento com imagem
- slide 3: texto limpo
- slide 4: desenvolvimento com imagem
- slide 5: texto limpo
- slide 6: virada com imagem
- slide 7: fechamento e CTA

## Saídas obrigatórias

- `carousel-text.md`
- `image-prompts.md`
- `assets/`
- `output/`
