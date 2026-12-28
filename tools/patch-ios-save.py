#!/usr/bin/env python3
"""Reduz o pico de memória ao salvar nova carreira no iOS (Safari jetsam).

Aplica patches cirúrgicos e idempotentes no build:
1. main-*.js: libera cada chunk de texto enquanto codifica o save.
2. main-*.js: no mobile, limpa caches transitórios e pausa 300 ms antes
   da etapa "saving", para o GC respirar depois de montar a temporada.
3. entrada.js: diagnóstico que registra a última etapa da criação em
   localStorage['wlf.debug.lastStage'] (não altera o jogo).

Uso: patch-ios-save.py <main.js> <entrada.js>
"""
import sys

MAIN_PATCHES = [
    (
        'let r=0;for(const i of e){const s=n.encodeInto(i,o.subarray(r));',
        'let r=0;for(let k=0;k<e.length;k++){const i=e[k];e[k]=null;'
        'const s=n.encodeInto(i,o.subarray(r));',
    ),
    (
        'this.markInPlay(),await i?.onStage?.("saving"),this.saveGame()',
        'this.markInPlay(),bT()&&(this.evictTransientCaches(!0),'
        'await new Promise(r=>setTimeout(r,300))),'
        'await i?.onStage?.("saving"),this.saveGame()',
    ),
]

ENTRADA_DIAGNOSTIC = """

// Diagnóstico de crash (iOS): registra a última etapa da criação de carreira.
// Se a página recarregar sozinha (jetsam de memória), na próxima abertura o
// console mostra em que etapa morreu. Não altera o jogo.
try {
  const KEY = 'wlf.debug.lastStage';
  const prev = localStorage.getItem(KEY);
  if (prev) console.warn('[wlf-debug] sessão anterior terminou em:', prev);
  let last = '';
  new MutationObserver(() => {
    const t = document.body.innerText || '';
    const stage = t.includes('Salvando nova carreira') ? 'saving'
      : t.includes('Preparando carreira') ? 'preparing'
      : t.includes('Nova carreira') ? 'setup' : '';
    if (stage && stage !== last) {
      last = stage;
      localStorage.setItem(KEY, stage + ' @ ' + new Date().toISOString());
    }
  }).observe(document.body, {childList: true, subtree: true, characterData: true});
} catch (e) {}
"""


def patch_main(path):
    text = open(path, encoding="utf-8").read()
    for old, new in MAIN_PATCHES:
        if new in text:
            print(f"{path}: patch já aplicado, pulando")
            continue
        count = text.count(old)
        if count != 1:
            raise SystemExit(
                f"{path}: padrão esperado 1 vez, achou {count}: {old[:60]}..."
            )
        text = text.replace(old, new)
        print(f"{path}: patch aplicado")
    open(path, "w", encoding="utf-8").write(text)


def patch_entrada(path):
    text = open(path, encoding="utf-8").read()
    if "wlf.debug.lastStage" in text:
        print(f"{path}: diagnóstico já presente, pulando")
        return
    open(path, "a", encoding="utf-8").write(ENTRADA_DIAGNOSTIC)
    print(f"{path}: diagnóstico adicionado")


if __name__ == "__main__":
    patch_main(sys.argv[1])
    patch_entrada(sys.argv[2])
