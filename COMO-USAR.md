# Como usar

## Fluxo recomendado

1. defina o tema
2. defina público e objetivo
3. peça para a IA escrever o carrossel
4. peça os prompts das imagens dos slides `1, 2, 4 e 6`
5. gere as imagens fora
6. salve tudo em `assets/`
7. rode o render

## O que pedir para a IA

### Brief mínimo

- nicho
- tema
- objetivo do carrossel
- CTA
- 3 referências visuais
- cores principais

### Exemplo de pedido

```text
Crie um carrossel de 7 slides.
Tema: 3 erros que deixam seu cliente mais ansioso.
Objetivo: salvar e compartilhar.
Tom: direto, elegante e editorial.
Slides com imagem: 1, 2, 4 e 6.
Use Inter e Bebas Neue.
Depois me entregue também um arquivo com prompts de imagem para esses 4 slides.
Considere essas 3 imagens de referência e estas cores: preto, off-white e amarelo vivo.
```

## Padrão visual deste sistema

- slides com imagem em modo pôster/editorial
- slides limpos com destaque em cor única
- uma família visual só para o carrossel inteiro
- sem misturar dois acentos diferentes na mesma peça

## Regra importante

Se o carrossel estiver usando amarelo como destaque:

- use amarelo em todos os slides
- não misture com roxo em outros slides

Se estiver usando roxo:

- siga roxo em tudo

## Onde entram as 3 imagens de referência

As `3` imagens de referência entram em:

`brand/reference-images/`

Elas servem para:

- orientar a escrita da IA
- orientar composição
- orientar textura, tipografia e clima visual
