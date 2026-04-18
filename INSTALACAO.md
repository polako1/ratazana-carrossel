# Instalação

## Requisitos

- Windows
- Python 3.11 ou superior
- Microsoft Edge instalado

## Passo a passo

### 1. Baixe ou clone a pasta

Você pode:

- baixar essa pasta como `.zip`
- ou clonar o repositório onde ela estiver publicada

### 2. Abra a pasta

Abra:

`Ratazana Carrossel`

### 3. Configure a marca

Edite:

[brand-config.json](C:\Users\gameradm\Desktop\projetos\ratos\ccos-ratos-main\Ratazana Carrossel\brand\brand-config.json:1)

Preencha:

- nome da marca
- handle
- etiqueta curta do topo
- cor de destaque
- papel/fundo
- cor principal do texto

### 4. Coloque os arquivos visuais

- avatar da marca em `brand/avatar/`
- `3` imagens de referência em `brand/reference-images/`

Essas imagens ajudam a alinhar o estilo visual com a IA que vai escrever ou com o designer que vai refinar.

### 5. Crie um carrossel

Use a pasta de exemplo:

`carousels/exemplo-ansiedade/`

Arquivos principais:

- `carousel-text.md`
- `image-prompts.md`
- `assets/`

### 6. Coloque as imagens prontas

Os nomes devem ser:

- `slide-01.png`
- `slide-02.png`
- `slide-04.png`
- `slide-06.png`

Dentro de:

`carousels/[slug]/assets/`

### 7. Renderize

```powershell
python "C:\Users\gameradm\Desktop\projetos\ratos\ccos-ratos-main\Ratazana Carrossel\scripts\render_carousel.py" --slug exemplo-ansiedade
```

Saída:

- `carousels/[slug]/output/slide-01.html`
- `carousels/[slug]/output/slide-01.png`
- e assim por diante

## Se algo der errado

- confirme se o Edge está instalado
- confirme se o Python está no PATH
- confirme se as imagens estão em `assets/`
- confirme se o `carousel-text.md` tem os slides no formato `### Slide`
