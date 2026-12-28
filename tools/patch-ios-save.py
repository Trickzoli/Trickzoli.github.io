#!/usr/bin/env python3
"""Reduz o pico de memória ao criar/salvar carreira no iOS (Safari jetsam). v2.

O v1 (evict + pausa de 300 ms + liberar chunks ao codificar) não bastou no
iPhone do Patrick: continua recarregando em "Salvando nova carreira...".
O v2 ataca o pico de forma estrutural, só no mobile (bT()), sem mudar o
formato do save:

1. main-*.js (v1): libera cada chunk de texto enquanto codifica o save
   para o ArrayBuffer transferível.
2. main-*.js (v2): adia o primeiro save completo da carreira nova.
   Em vez de saveGame()+await flushSave() dentro de startNewCareer
   (serialização do book inteiro com a tela de criação ainda montada,
   previews e transientes do buildSeason residentes), usa o mecanismo
   que o próprio jogo já tem para segurar saves, holdSavesForMoment(!0):
   segura o autosave por 45 s (mra) e depois libera, o que agenda
   saveWhenResting. Nesse meio-tempo a tela de criação desmonta, o
   dashboard monta e o GC recolhe os transientes. Um evictTransientCaches
   aos 40 s limpa previews/caches logo antes da escrita.
   - saveGame() continua sendo chamado: marca saveDirty.
   - pagehide/beforeunload/visibilitychange continuam forçando
     flushSave() (installLifecycleFlush ignora o hold), então fechar o
     app antes dos 45 s ainda tenta gravar.
   - loadFromSlot/startNewCareer/saveToSlot chamam flushSave() antes,
     então trocar de carreira dentro da janela também grava.
   - Se o estado mudar durante a escrita fatiada, writeSliced aborta e
     tenta de novo (até 5x) e depois reagenda: sem corrupção.
3. main-*.js (v2): savesSinceBackup=0 na criação. O contador nasce em
   TL=15, então logo após o primeiro save o writeActiveInner disparava
   writeBackup() — uma segunda serialização completa colada na primeira.
   Zerando, o backup volta à cadência normal (a cada 15 saves).
4. main-*.js (v2): partes do book no mobile de 2 MB para 256 KB
   (c9n.chars). Mais partes, cada uma com drainBook esperando o worker
   gravar no IndexedDB; pico por parte cai ~8x (strings + buffer).
   O formato não muda: o cabeçalho do book registra a contagem de
   registros por parte (partCounts) e a leitura usa isso.
5. entrada.js: diagnóstico que registra a última etapa da criação em
   localStorage['wlf.debug.lastStage'] (não altera o jogo).

Uso: patch-ios-save.py <main.js> <entrada.js>
Idempotente; também atualiza arquivos já patchados com o v1.
"""
import sys

# Cada item: (padrões antigos aceitos, padrão novo). Se o novo já estiver
# no arquivo, pula. Senão exige exatamente 1 ocorrência de um dos antigos.
MAIN_PATCHES = [
    (
        ['let r=0;for(const i of e){const s=n.encodeInto(i,o.subarray(r));'],
        'let r=0;for(let k=0;k<e.length;k++){const i=e[k];e[k]=null;'
        'const s=n.encodeInto(i,o.subarray(r));',
    ),
    (
        ['c9n={chars:(bT()?2:16)*1024*1024}'],
        'c9n={chars:(bT()?.25:16)*1024*1024}',
    ),
    (
        [
            # original
            'this.markInPlay(),await i?.onStage?.("saving"),'
            'this.saveGame(),await this.flushSave(),!0',
            # já patchado com o v1
            'this.markInPlay(),bT()&&(this.evictTransientCaches(!0),'
            'await new Promise(r=>setTimeout(r,300))),'
            'await i?.onStage?.("saving"),this.saveGame(),'
            'await this.flushSave(),!0',
        ],
        'this.markInPlay(),bT()&&(this.evictTransientCaches(!0),'
        'this.savesSinceBackup=0,'
        'await new Promise(r=>setTimeout(r,600))),'
        'await i?.onStage?.("saving"),'
        'bT()&&this.holdSavesForMoment(!0),this.saveGame(),'
        'bT()?setTimeout(()=>this.evictTransientCaches(!0),40000)'
        ':await this.flushSave(),!0',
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
    for olds, new in MAIN_PATCHES:
        if new in text:
            print(f"{path}: patch já aplicado, pulando")
            continue
        found = [old for old in olds if text.count(old) == 1]
        if len(found) != 1:
            counts = [text.count(old) for old in olds]
            raise SystemExit(
                f"{path}: padrão esperado 1 vez, achou {counts}: "
                f"{olds[0][:60]}..."
            )
        text = text.replace(found[0], new)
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
