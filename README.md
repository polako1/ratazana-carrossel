# Ratazana Carrossel

Sistema compartilhável para criar carrosséis com:

- roteiro em markdown
- prompts de imagem
- identidade visual configurável
- render final em HTML + PNG

## O que vem pronto

- fluxo de 7 slides
- imagens nos slides `1, 2, 4 e 6`
- slides `3, 5 e 7` mais tipográficos
- render editorial com `Inter + Bebas Neue`
- onboarding simples para qualquer pessoa adaptar a própria marca

## Estrutura

```text
Ratazana Carrossel/
  AGENTS.md
  INSTALACAO.md
  COMO-USAR.md
  brand/
    brand-config.json
    avatar/
    reference-images/
  carousels/
    exemplo-ansiedade/
      carousel-text.md
      image-prompts.md
      assets/
  scripts/
    render_carousel.py
  skills/
    carrossel-ratazana/
      SKILL.md
```

## Começo rápido

1. Leia [INSTALACAO.md](C:\Users\gameradm\Desktop\projetos\ratos\ccos-ratos-main\Ratazana Carrossel\INSTALACAO.md:1)
2. Ajuste [brand-config.json](C:\Users\gameradm\Desktop\projetos\ratos\ccos-ratos-main\Ratazana Carrossel\brand\brand-config.json:1)
3. Coloque avatar e `3` referências visuais nas pastas de `brand/`
4. Crie ou edite um carrossel em `carousels/`
5. Coloque as imagens finais em `assets/`
6. Rode:

```powershell
python "C:\Users\gameradm\Desktop\projetos\ratos\ccos-ratos-main\Ratazana Carrossel\scripts\render_carousel.py" --slug exemplo-ansiedade
```

## Ideia do fluxo

- a IA escreve o carrossel
- a IA entrega os prompts das imagens
- o usuário gera as imagens fora da ferramenta que preferir
- o render monta tudo em HTML e PNG

## Para quem serve

- social media
- gestores de conteúdo
- designers
- estrategistas
- criadores que querem um sistema visual mais consistente
