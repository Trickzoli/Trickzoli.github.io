# WLF Mobile Web

Versão web para celular. Este repositório contém apenas o motor web, o carregador e a interface. Os dados, mapas, texturas e sons do jogo não são publicados aqui.

## Jogar no celular

1. Abra o site pelo iPhone em orientação horizontal.
2. Na primeira visita, selecione o ZIP completo do projeto WLF no app Arquivos.
3. Aguarde a importação. Os dados são gravados no armazenamento privado do navegador (OPFS) e usados nas visitas seguintes.

O ZIP precisa incluir `packs.json` e as pastas/arquivos do projeto. Arquivos ZIP com senha ou formato Zip64 não são aceitos.

## Publicação

Commits em `main` executam o workflow de GitHub Actions e publicam o conteúdo no GitHub Pages. Para manter os dados privados, não adicione o ZIP do jogo ou as pastas de mídia a este repositório.
