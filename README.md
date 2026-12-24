# WLF Mobile Web

O site publica o motor web e o pacote de dados do jogo. Os arquivos do jogo ficam disponíveis publicamente neste repositório para permitir a instalação automática no navegador.

## No iPhone

Abra o site em orientação horizontal. Na primeira visita, ele baixa o pacote em partes e o instala no OPFS do Safari. Essa instalação baixa aproximadamente 673 MB e ocupa cerca de 1,1 GB no aparelho. Nas visitas seguintes, o site verifica a versão e reutiliza a cópia local.

## Atualizações

Commits em `main` executam o GitHub Actions e publicam o site. Para uma nova versão dos dados, atualize `game-package/manifest.json` e suas partes junto da compilação em `pages-package.zip`.
