# Publicar no GitHub

## Opção 1: pela interface do GitHub

1. crie um repositório novo no GitHub
2. chame de `ratazana-carrossel`
3. não precisa adicionar README
4. envie o conteúdo desta pasta

## Opção 2: pelo terminal

Dentro da pasta `Ratazana Carrossel`:

```powershell
git init
git add .
git commit -m "feat: pacote inicial do ratazana carrossel"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/ratazana-carrossel.git
git push -u origin main
```

## O que compartilhar com outras pessoas

O ideal é mandar:

- link do repositório
- `README.md`
- `INSTALACAO.md`
- `COMO-USAR.md`

Assim a pessoa entende:

- como instalar
- como configurar a marca
- onde colocar as `3` referências visuais
- onde colocar avatar
- como preencher o carrossel
- como renderizar
